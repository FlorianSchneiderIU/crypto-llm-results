#!/usr/bin/env python3

import argparse
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

import ccxt
import numpy as np
import pandas as pd
import talib

# NOTE (public reproducibility repository):
# The setup-scanning and labelling logic below (add_indicators, scan_setups, the
# A/B/C rule blocks, forward-return validation) is fully self-contained and runs
# with only ccxt/numpy/pandas/talib. The optional --create-test-cases step
# materialises prompts/charts via the project's private test-case tooling
# (tools.create_test_case), which is not part of this public repository; that
# import is therefore performed lazily inside create_test_cases_from_selected_results()
# so that scanning and label reproduction work without it.


# ============================================================
# Setup Scanner (überarbeitete Version)
# ============================================================
#
# Sucht in historischen KuCoin-OHLCV-Daten nach festen Setup-Regeln:
#
#   A: Trend Pullback  (Long/Short)  -> Kontext + Lokation + RECLAIM-Trigger
#   B: Breakout        (Long/Short)  -> Volumen-Schub + starker Close + Extended-Filter
#   C: Mean Reversion  (Long/Short)  -> Range-Regime + Band-Extrem + REVERSAL-Trigger
#
# Leitprinzipien der Regeln:
#   1) Jedes Setup = Kontext (Trend/Regime) + Lokation (wo ist Preis) + Trigger (Bestätigung JETZT)
#   2) Keine Pseudo-Filter (z.B. volume >= sma*0.7, was fast immer wahr ist)
#   3) Keine widersprüchlichen Bedingungen (z.B. Reversion in einen Volumen-Spike)
#   4) Long/Short symmetrisch, außer Asymmetrie ist bewusst begründet
#
# Ausgabe:
#   CSV mit Setup-Treffern inkl. Timestamp, Timeframe und optional Forward-Returns.
#
# Wichtig für create_test_case.py:
#   create_test_case.py nutzt timestamp als Cutoff und filtert:  df['timestamp'] < target_datetime
#   Deshalb liefert dieses Skript zusätzlich create_test_case_timestamp_seconds
#   (= Setup-Kerze + 1 Timeframe), damit die Setup-Kerze im Testcase enthalten ist.
#
# Beispiel Aufruf:
# python setup_scanner.py --pairs BTC/USDT ETH/USDT DOGE/USDT XRP/USDT --timeframes 4h --start 1764543600 --end 1777586400
# ============================================================


# Anzahl Kerzen, die VOR dem gewünschten Startzeitpunkt zusätzlich geladen werden,
# damit Indikatoren mit langem Warmup (EMA200, BB20, rolling20) gültige Werte liefern.
# 200 (EMA200) + Puffer -> 300 ist sicher.
WARMUP_CANDLES = 300


# Szenario-Zuordnung für automatisch erzeugte Testcases.
SCENARIO_BY_SETUP_CATEGORY = {
    "A": {
        "scenario_name": "setup_A_trend_pullback",
        "description": "Scanner-selected Trend Pullback setup.",
    },
    "B": {
        "scenario_name": "setup_B_breakout",
        "description": "Scanner-selected Breakout setup.",
    },
    "C": {
        "scenario_name": "setup_C_mean_reversion",
        "description": "Scanner-selected Mean Reversion setup.",
    },
}


# ============================================================
# Datenbeschaffung
# ============================================================

def fetch_ohlcv_range(
    exchange,
    trading_pair: str,
    timeframe: str,
    start_timestamp_seconds: int,
    end_timestamp_seconds: int,
    limit: int = 1500,
    max_retries: int = 3,
) -> pd.DataFrame:
    """
    Lädt OHLCV-Daten von KuCoin über ccxt für einen Zeitraum.

    Args:
        exchange: ccxt exchange instance, hier ccxt.kucoin()
        trading_pair: z.B. BTC/USDT
        timeframe: z.B. 1h, 4h, 15m
        start_timestamp_seconds: Unix Timestamp in Sekunden
        end_timestamp_seconds: Unix Timestamp in Sekunden
        limit: Anzahl Kerzen pro API-Request
        max_retries: Anzahl Wiederholungen bei Netzwerk-/API-Fehlern pro Batch

    Returns:
        DataFrame mit timestamp, timestamp_ms, open, high, low, close, volume
    """

    since_ms = start_timestamp_seconds * 1000
    end_ms = end_timestamp_seconds * 1000

    all_rows = []

    timeframe_seconds = exchange.parse_timeframe(timeframe)
    timeframe_ms = timeframe_seconds * 1000

    print(f"📈 Fetching {trading_pair} {timeframe}")
    print(f"   Start: {pd.to_datetime(start_timestamp_seconds, unit='s')}")
    print(f"   End:   {pd.to_datetime(end_timestamp_seconds, unit='s')}")

    while since_ms < end_ms:
        batch = None

        # Retry-Schleife: ein einzelner Timeout soll nicht den ganzen Lauf killen.
        for attempt in range(1, max_retries + 1):
            try:
                batch = exchange.fetch_ohlcv(
                    trading_pair,
                    timeframe=timeframe,
                    since=since_ms,
                    limit=limit,
                )
                break
            except (ccxt.NetworkError, ccxt.ExchangeError) as exc:
                wait = attempt * 2
                print(f"   ⚠️ Fetch error (attempt {attempt}/{max_retries}): {exc} -> retry in {wait}s")
                time.sleep(wait)

        if batch is None:
            print("   ❌ Giving up on this batch after retries.")
            break

        if not batch:
            break

        all_rows.extend(batch)

        last_ts = batch[-1][0]
        next_since = last_ts + timeframe_ms

        if next_since <= since_ms:
            break

        since_ms = next_since

        # ccxt rate limit respektieren
        if getattr(exchange, "rateLimit", None):
            time.sleep(exchange.rateLimit / 1000)

        if last_ts >= end_ms:
            break

    if not all_rows:
        return pd.DataFrame(
            columns=["timestamp", "timestamp_ms", "open", "high", "low", "close", "volume"]
        )

    df = pd.DataFrame(
        all_rows,
        columns=["timestamp_ms", "open", "high", "low", "close", "volume"],
    )

    df = df.drop_duplicates(subset=["timestamp_ms"]).sort_values("timestamp_ms")

    df = df[
        (df["timestamp_ms"] >= start_timestamp_seconds * 1000)
        & (df["timestamp_ms"] <= end_timestamp_seconds * 1000)
    ].copy()

    df["timestamp"] = pd.to_datetime(df["timestamp_ms"], unit="ms", utc=True).dt.tz_convert(None)

    df = df[["timestamp", "timestamp_ms", "open", "high", "low", "close", "volume"]]
    df = df.reset_index(drop=True)

    return df


# ============================================================
# Indikatoren
# ============================================================

def add_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """
    Berechnet alle Indikatoren, die für die Setup-Regeln benötigt werden.
    Die Kommentare erklären, WOFÜR der jeweilige Indikator in den Regeln dient.
    """

    df = df.copy()

    close = np.array(df["close"], dtype=np.float64)
    high = np.array(df["high"], dtype=np.float64)
    low = np.array(df["low"], dtype=np.float64)

    # --- Trend-EMAs ---
    df["ema20"] = talib.EMA(close, timeperiod=20)    # kurzfristiger Trend / Pullback-Referenz
    df["ema50"] = talib.EMA(close, timeperiod=50)    # mittlerer Trend / "Trend intakt?"-Filter
    df["ema200"] = talib.EMA(close, timeperiod=200)  # übergeordneter Trend / Regime-Referenz

    # --- Momentum ---
    df["rsi14"] = talib.RSI(close, timeperiod=14)    # über-/verkauft; Pullback- und Reversion-Filter

    # --- Volatilität ---
    df["atr14"] = talib.ATR(high, low, close, timeperiod=14)  # absolute Volatilität (Range-Vergleich, SL-Maß)

    # --- Bollinger Bänder ---
    bb_upper, bb_middle, bb_lower = talib.BBANDS(
        close,
        timeperiod=20,
        nbdevup=2.0,
        nbdevdn=2.0,
    )
    df["bb_upper"] = bb_upper      # oberes Band -> Überdehnung nach oben (Mean Reversion Short)
    df["bb_middle"] = bb_middle    # Mittellinie (= SMA20), Basis für bb_width
    df["bb_lower"] = bb_lower      # unteres Band -> Überdehnung nach unten (Mean Reversion Long)

    # BB-Breite als REGIME-Filter:
    # enge Bänder = ruhige Range/Kontraktion, weite Bänder = Trend/Expansion.
    # Wird bei Mean Reversion genutzt, um nur bei "lohnender" Spannweite zu traden.
    df["bb_width"] = (df["bb_upper"] - df["bb_lower"]) / df["bb_middle"]

    # --- Volumen ---
    df["volume_sma20"] = df["volume"].rolling(window=20).mean()  # Referenz für Volumen-Schub (Breakout)

    # --- Range-Hochs/Tiefs (OHNE aktuelle Kerze) ---
    # shift(1) sorgt dafür, dass die aktuelle Kerze nicht in ihr eigenes Hoch/Tief einfließt.
    df["prev_high_20"] = df["high"].shift(1).rolling(window=20).max()  # Breakout-Long-Schwelle
    df["prev_low_20"] = df["low"].shift(1).rolling(window=20).min()    # Breakout-Short-Schwelle

    # --- Kerzen-Charakteristik ---
    df["candle_range"] = df["high"] - df["low"]              # Spannweite der Kerze (Breakout-Stärke)
    df["atr14_div_close"] = df["atr14"] / df["close"]        # relative Volatilität (Noise-Filter über alle Setups)

    # --- Kerzenrichtung (für Trigger-Bedingungen) ---
    df["bull_candle"] = df["close"] > df["open"]   # bullische Kerze -> Käufer-Bestätigung (A-Long, C-Long)
    df["bear_candle"] = df["close"] < df["open"]   # bärische Kerze  -> Verkäufer-Bestätigung (A-Short, C-Short)

    # --- Vorherige Kerze (für Reversal-/Reclaim-Trigger) ---
    df["prev_close"] = df["close"].shift(1)  # für Reversal-Trigger der Mean Reversion ("dreht jetzt")
    df["prev_open"] = df["open"].shift(1)
    df["prev_high"] = df["high"].shift(1)
    df["prev_low"] = df["low"].shift(1)

    # --- EMA20-Steigung über 3 Kerzen ---
    # Bestätigt die LOKALE Trendrichtung beim Pullback (nicht nur Preis-Nähe zur EMA).
    df["ema20_slope"] = df["ema20"] - df["ema20"].shift(3)

    return df


# ============================================================
# Hilfsfunktionen
# ============================================================

def has_required_values(row: pd.Series, required_columns: List[str]) -> bool:
    """
    Prüft, ob alle benötigten Werte vorhanden und nicht NaN sind.
    """

    for col in required_columns:
        if col not in row.index:
            return False
        if pd.isna(row[col]):
            return False

    return True


def add_result(
    results: List[Dict[str, Any]],
    row: pd.Series,
    trading_pair: str,
    timeframe: str,
    setup_id: str,
    setup_name: str,
    direction: str,
    timeframe_seconds: int,
):
    """
    Fügt einen Treffer zur Ergebnisliste hinzu.
    """

    setup_candle_timestamp_seconds = int(row["timestamp_ms"] // 1000)

    # Wichtig für create_test_case.py:
    # Die Setup-Kerze soll enthalten sein, daher Cutoff auf nächste Kerze setzen.
    create_test_case_timestamp_seconds = setup_candle_timestamp_seconds + timeframe_seconds

    results.append({
        "trading_pair": trading_pair,
        "timeframe": timeframe,
        "setup_id": setup_id,
        "setup_name": setup_name,
        "direction": direction,
        "setup_candle_time": row["timestamp"],
        "setup_candle_timestamp_seconds": setup_candle_timestamp_seconds,
        "create_test_case_timestamp_seconds": create_test_case_timestamp_seconds,
        "create_test_case_time": pd.to_datetime(create_test_case_timestamp_seconds, unit="s"),
        "open": row["open"],
        "high": row["high"],
        "low": row["low"],
        "close": row["close"],
        "volume": row["volume"],
        "ema20": row["ema20"],
        "ema50": row["ema50"],
        "ema200": row["ema200"],
        "ema20_slope": row["ema20_slope"],
        "rsi14": row["rsi14"],
        "atr14": row["atr14"],
        "atr14_div_close": row["atr14_div_close"],
        "volume_sma20": row["volume_sma20"],
        "bb_upper": row["bb_upper"],
        "bb_lower": row["bb_lower"],
        "bb_width": row["bb_width"],
        "prev_high_20": row["prev_high_20"],
        "prev_low_20": row["prev_low_20"],
        "candle_range": row["candle_range"],
    })


def get_setup_category(setup_id: str) -> str:
    """
    Extrahiert aus setup_id wie 'A_LONG', 'B_SHORT', 'C_LONG'
    die Kategorie 'A', 'B' oder 'C'.
    """

    setup_id = str(setup_id).strip().upper()

    if setup_id.startswith("A"):
        return "A"
    if setup_id.startswith("B"):
        return "B"
    if setup_id.startswith("C"):
        return "C"

    return "UNKNOWN"


def select_stratified_random_results(
    results_df: pd.DataFrame,
    total_n: int = 20,
    random_seed: Optional[int] = None,
) -> pd.DataFrame:
    """
    Wählt zufällig Treffer aus, möglichst gleichmäßig verteilt
    über die drei Setup-Kategorien A, B und C.

    Bei total_n=20 und drei vorhandenen Kategorien ergibt das ungefähr:
      A: 7
      B: 7
      C: 6

    Falls eine Kategorie nicht genug Treffer hat, wird der Rest aus den
    übrigen Treffern aufgefüllt.
    """

    if results_df.empty:
        return results_df.copy()

    df = results_df.copy()
    df["setup_category"] = df["setup_id"].apply(get_setup_category)

    available_categories = [
        cat for cat in ["A", "B", "C"]
        if cat in set(df["setup_category"])
    ]

    if not available_categories:
        sample_n = min(total_n, len(df))
        return df.sample(n=sample_n, random_state=random_seed).reset_index(drop=True)

    total_n = min(total_n, len(df))

    base_quota = total_n // len(available_categories)
    remainder = total_n % len(available_categories)

    quotas = {}
    for idx, category in enumerate(available_categories):
        quotas[category] = base_quota + (1 if idx < remainder else 0)

    selected_parts = []

    for idx, category in enumerate(available_categories):
        group = df[df["setup_category"] == category]
        quota = quotas[category]

        if group.empty:
            continue

        n_take = min(quota, len(group))

        selected = group.sample(
            n=n_take,
            random_state=None if random_seed is None else random_seed + idx,
        )

        selected_parts.append(selected)

    if selected_parts:
        selected_df = pd.concat(selected_parts)
    else:
        selected_df = pd.DataFrame(columns=df.columns)

    # Falls wegen zu wenig Treffern in einer Kategorie noch Plätze frei sind:
    remaining_needed = total_n - len(selected_df)

    if remaining_needed > 0:
        leftover_df = df.drop(index=selected_df.index, errors="ignore")

        if not leftover_df.empty:
            additional = leftover_df.sample(
                n=min(remaining_needed, len(leftover_df)),
                random_state=None if random_seed is None else random_seed + 999,
            )
            selected_df = pd.concat([selected_df, additional])

    # Final mischen, damit die Reihenfolge nicht immer A/B/C ist
    selected_df = selected_df.sample(
        frac=1,
        random_state=None if random_seed is None else random_seed + 1234,
    ).reset_index(drop=True)

    return selected_df


def create_test_cases_from_selected_results(
    selected_df: pd.DataFrame,
    num_bars_prompt: int,
    testcase_root: Optional[str] = None,
):
    """
    Erstellt für ausgewählte Scanner-Treffer echte Testcases über
    tools.create_test_case.create_consistent_test_case(...).

    Wichtig:
    Es wird create_test_case_timestamp_seconds verwendet,
    nicht setup_candle_timestamp_seconds.

    Hinweis (Public Repo): Der Testcase-Generator stammt aus dem privaten
    Projekt-Tooling und wird hier nur bei Bedarf importiert.
    """

    from tools.create_test_case import create_consistent_test_case

    created_dirs = []

    for idx, row in selected_df.iterrows():
        setup_category = get_setup_category(row["setup_id"])

        if setup_category not in SCENARIO_BY_SETUP_CATEGORY:
            print(f"⚠️ Unknown setup category for row {idx}: {row.get('setup_id')}")
            continue

        scenario_info = SCENARIO_BY_SETUP_CATEGORY[setup_category]
        scenario_name = scenario_info["scenario_name"]

        trading_pair = str(row["trading_pair"])
        timeframe = str(row["timeframe"])
        timestamp = int(row["create_test_case_timestamp_seconds"])

        scenario_description = (
            f"{scenario_info['description']} "
            f"Pair={trading_pair}, timeframe={timeframe}, "
            f"setup_id={row['setup_id']}, direction={row['direction']}, "
            f"setup_candle_time={row['setup_candle_time']}, "
            f"scanner_close={row['close']}."
        )

        # Wenn testcase_root gesetzt ist, wird darunter nach Szenario kategorisiert.
        # Beispiel:
        #   testcase_root/scenario_name/<testcase>
        #
        # Wenn None, nutzt create_consistent_test_case den Standard:
        #   scenarios/scenario_name/<testcase>
        if testcase_root:
            base_path = str(Path(testcase_root) / scenario_name)
        else:
            base_path = None

        print()
        print("=" * 60)
        print(f"🚀 Creating test case {idx + 1}/{len(selected_df)}")
        print(f"   Scenario: {scenario_name}")
        print(f"   Pair:     {trading_pair}")
        print(f"   TF:       {timeframe}")
        print(f"   TS:       {timestamp} ({pd.to_datetime(timestamp, unit='s')})")
        print("=" * 60)

        test_case_dir = create_consistent_test_case(
            trading_pair=trading_pair,
            timeframe=timeframe,
            timestamp=timestamp,
            num_bars_prompt=num_bars_prompt,
            scenario_name=scenario_name,
            scenario_description=scenario_description,
            test_case_name=None,
            base_path=base_path,
            timeframes=None,
            confluence_pairs=None,
        )

        created_dirs.append(test_case_dir)

        print(f"✅ Created test case: {test_case_dir}")

    print()
    print("🎉 Testcase creation completed.")
    print(f"📁 Created {len(created_dirs)} testcases.")

    for path in created_dirs:
        print(f" - {path}")

    return created_dirs


# ============================================================
# Setup-Regeln
# ============================================================

def scan_setups(
    df: pd.DataFrame,
    trading_pair: str,
    timeframe: str,
    timeframe_seconds: int,
) -> List[Dict[str, Any]]:
    """
    Prüft alle definierten Setup-Regeln auf dem DataFrame.

    Jede Regel folgt dem Schema: Kontext -> Lokation -> Trigger.
    """

    results: List[Dict[str, Any]] = []

    required_base = [
        "open", "close", "high", "low", "volume",
        "ema20", "ema50", "ema200", "ema20_slope",
        "rsi14", "atr14", "atr14_div_close",
        "volume_sma20",
        "bb_upper", "bb_lower", "bb_width",
        "prev_high_20", "prev_low_20",
        "candle_range",
        "prev_close",
        "bull_candle", "bear_candle",
    ]

    for _, row in df.iterrows():
        if not has_required_values(row, required_base):
            continue

        close = row["close"]
        high = row["high"]
        low = row["low"]
        volume = row["volume"]

        ema20 = row["ema20"]
        ema50 = row["ema50"]
        ema200 = row["ema200"]
        ema20_slope = row["ema20_slope"]

        rsi14 = row["rsi14"]
        atr14 = row["atr14"]
        atr14_div_close = row["atr14_div_close"]

        volume_sma20 = row["volume_sma20"]

        bb_upper = row["bb_upper"]
        bb_lower = row["bb_lower"]
        bb_width = row["bb_width"]

        prev_high_20 = row["prev_high_20"]
        prev_low_20 = row["prev_low_20"]

        candle_range = row["candle_range"]
        prev_close = row["prev_close"]

        bull_candle = bool(row["bull_candle"])
        bear_candle = bool(row["bear_candle"])

        # ====================================================
        # A: Trend Pullback Long
        # Kontext: Aufwärtstrend | Lokation: Test der EMA20 | Trigger: Reclaim + bullische Kerze
        # ====================================================
        if (
            ema50 > ema200
            and close > ema50
            and ema20_slope > 0
            and low <= ema20 * 1.005
            and close >= ema20
            and bull_candle
            and 40 <= rsi14 <= 65
            and atr14_div_close >= 0.005
        ):
            add_result(
                results, row, trading_pair, timeframe,
                setup_id="A_LONG", setup_name="Trend Pullback", direction="LONG",
                timeframe_seconds=timeframe_seconds,
            )

        # ====================================================
        # A: Trend Pullback Short  (gespiegelt zu Long)
        # ====================================================
        if (
            ema50 < ema200
            and close < ema50
            and ema20_slope < 0
            and high >= ema20 * 0.995
            and close <= ema20
            and bear_candle
            and 35 <= rsi14 <= 60
            and atr14_div_close >= 0.005
        ):
            add_result(
                results, row, trading_pair, timeframe,
                setup_id="A_SHORT", setup_name="Trend Pullback", direction="SHORT",
                timeframe_seconds=timeframe_seconds,
            )

        # ====================================================
        # B: Breakout Long
        # Volumen-Schub + Range-Hoch-Bruch + starker Close + NICHT überdehnt
        # ====================================================
        if (
            close > prev_high_20
            and volume > volume_sma20 * 1.5
            and close > ema50
            and candle_range >= atr14 * 0.8
            and (close - low) >= candle_range * 0.6
            and close <= ema20 * 1.06
            and atr14_div_close >= 0.005
        ):
            add_result(
                results, row, trading_pair, timeframe,
                setup_id="B_LONG", setup_name="Breakout", direction="LONG",
                timeframe_seconds=timeframe_seconds,
            )

        # ====================================================
        # B: Breakout Short  (gespiegelt zu Long)
        # ====================================================
        if (
            close < prev_low_20
            and volume > volume_sma20 * 1.5
            and close < ema50
            and candle_range >= atr14 * 0.8
            and (high - close) >= candle_range * 0.6
            and close >= ema20 * 0.94
            and atr14_div_close >= 0.005
        ):
            add_result(
                results, row, trading_pair, timeframe,
                setup_id="B_SHORT", setup_name="Breakout", direction="SHORT",
                timeframe_seconds=timeframe_seconds,
            )

        # ====================================================
        # C: Mean Reversion Long
        # Range-Regime + vorheriger Band-Bruch + Reversal-Trigger (KEIN Volumen-Spike!)
        # ====================================================
        if (
            ema50 <= ema200 * 1.03
            and ema50 >= ema200 * 0.97
            and bb_width >= 0.04
            and prev_close < bb_lower
            and rsi14 < 35
            and close > prev_close
            and bull_candle
            and close >= ema20 * 0.90
            and atr14_div_close >= 0.005
        ):
            add_result(
                results, row, trading_pair, timeframe,
                setup_id="C_LONG", setup_name="Mean Reversion", direction="LONG",
                timeframe_seconds=timeframe_seconds,
            )

        # ====================================================
        # C: Mean Reversion Short  (gespiegelt zu Long)
        # ====================================================
        if (
            ema50 <= ema200 * 1.03
            and ema50 >= ema200 * 0.97
            and bb_width >= 0.04
            and prev_close > bb_upper
            and rsi14 > 65
            and close < prev_close
            and bear_candle
            and close <= ema20 * 1.10
            and atr14_div_close >= 0.005
        ):
            add_result(
                results, row, trading_pair, timeframe,
                setup_id="C_SHORT", setup_name="Mean Reversion", direction="SHORT",
                timeframe_seconds=timeframe_seconds,
            )

    return results


# ============================================================
# Validierung: Forward-Returns
# ============================================================

def add_forward_returns(
    results: List[Dict[str, Any]],
    df: pd.DataFrame,
    horizons: List[int],
) -> None:
    """
    Ergänzt jeden Treffer um Forward-Returns über mehrere Horizonte (in Kerzen).

    WICHTIG: Dies ist KEIN vollständiger Backtest (kein SL/TP, keine Gebühren/Slippage).
    Es ist ein erster Plausibilitäts-Check, ob ein Setup überhaupt einen Edge andeutet.
    Der Return wird gegen die Setup-Kerze (close) gemessen, richtungskorrigiert:
        LONG : (future_close - close) / close
        SHORT: (close - future_close) / close   (positiv = Setup-Richtung war korrekt)
    """

    # Schneller Zugriff über Timestamp -> Index
    ts_to_idx = {int(ts // 1000): i for i, ts in enumerate(df["timestamp_ms"].values)}
    closes = df["close"].values

    for res in results:
        setup_ts = res["setup_candle_timestamp_seconds"]
        idx = ts_to_idx.get(setup_ts)

        for h in horizons:
            col = f"fwd_return_{h}"
            if idx is None or idx + h >= len(closes):
                res[col] = np.nan
                continue

            entry = closes[idx]
            future = closes[idx + h]

            if entry == 0 or pd.isna(entry) or pd.isna(future):
                res[col] = np.nan
                continue

            raw = (future - entry) / entry

            # Richtungskorrektur: bei SHORT zählt eine Abwärtsbewegung als positiv.
            res[col] = raw if res["direction"] == "LONG" else -raw


def print_validation_summary(results_df: pd.DataFrame, horizons: List[int]) -> None:
    """
    Gibt pro setup_id eine einfache Statistik der Forward-Returns aus:
    Anzahl, Win-Rate und durchschnittlicher Return je Horizont.
    """

    fwd_cols = [f"fwd_return_{h}" for h in horizons]
    existing = [c for c in fwd_cols if c in results_df.columns]

    if not existing:
        return

    print()
    print("📐 Forward-Return-Validierung (KEIN vollständiger Backtest!)")
    print("   Werte = richtungskorrigierte Returns gegen Setup-Close.")
    print()

    for setup_id, group in results_df.groupby("setup_id"):
        print(f"── {setup_id}  (n={len(group)})")

        for col in existing:
            series = group[col].dropna()

            if series.empty:
                print(f"     {col}: keine Daten")
                continue

            win_rate = (series > 0).mean() * 100
            avg = series.mean() * 100

            print(f"     {col}: win-rate {win_rate:5.1f}% | avg {avg:+.2f}%")

        print()


# ============================================================
# Main
# ============================================================

def main():
    parser = argparse.ArgumentParser(
        description="Scan KuCoin OHLCV data for predefined trading setups."
    )

    parser.add_argument(
        "--pairs", nargs="+", default=["BTC/USDT"],
        help="Trading pairs to scan, e.g. --pairs BTC/USDT ETH/USDT",
    )

    parser.add_argument(
        "--timeframes", nargs="+", default=["1h"],
        help="Timeframes to scan, e.g. --timeframes 1h 4h",
    )

    parser.add_argument(
        "--start", type=int, required=True,
        help="Start timestamp as Unix seconds",
    )

    parser.add_argument(
        "--end", type=int, required=True,
        help="End timestamp as Unix seconds",
    )

    parser.add_argument(
        "--output", type=str, default="setup_scan_results.csv",
        help="Output CSV file",
    )

    parser.add_argument(
        "--max-results", type=int, default=None,
        help="Optional maximum number of results to save",
    )

    parser.add_argument(
        "--forward-horizons", nargs="+", type=int, default=[5, 10, 20],
        help="Forward-Return-Horizonte in Kerzen für die Validierung (z.B. 5 10 20)",
    )

    parser.add_argument(
        "--drop-last-candle", action="store_true", default=True,
        help="Letzte (potenziell unfertige) Kerze pro Fetch verwerfen (default: an)",
    )

    parser.add_argument(
        "--create-test-cases",
        action="store_true",
        help="If set, create test cases from randomly selected setup matches.",
    )

    parser.add_argument(
        "--num-testcases",
        type=int,
        default=20,
        help="Number of random setup matches to convert into test cases.",
    )

    parser.add_argument(
        "--testcase-bars",
        type=int,
        default=50,
        help="Number of bars for each created test case prompt.",
    )

    parser.add_argument(
        "--testcase-root",
        type=str,
        default=None,
        help=(
            "Optional root folder for created test cases. "
            "If set, test cases are written to testcase_root/scenario_name. "
            "If not set, tools.create_test_case uses scenarios/scenario_name."
        ),
    )

    parser.add_argument(
        "--random-seed",
        type=int,
        default=None,
        help="Optional random seed for reproducible testcase selection.",
    )

    args = parser.parse_args()

    if args.start >= args.end:
        raise ValueError("--start must be smaller than --end")

    exchange = ccxt.kucoin()

    all_results: List[Dict[str, Any]] = []

    for trading_pair in args.pairs:
        for timeframe in args.timeframes:
            timeframe_seconds = exchange.parse_timeframe(timeframe)

            # Lookback-Buffer: WARMUP_CANDLES vor dem gewünschten Start laden,
            # damit EMA200/BB20/rolling20 ab dem echten Startzeitpunkt gültig sind.
            buffered_start = args.start - WARMUP_CANDLES * timeframe_seconds

            df = fetch_ohlcv_range(
                exchange=exchange,
                trading_pair=trading_pair,
                timeframe=timeframe,
                start_timestamp_seconds=buffered_start,
                end_timestamp_seconds=args.end,
            )

            if df.empty:
                print(f"⚠️ No data for {trading_pair} {timeframe}")
                continue

            # Potenziell unfertige letzte Kerze verwerfen (Look-ahead vermeiden).
            if args.drop_last_candle and len(df) > 0:
                df = df.iloc[:-1].copy()

            print(f"✅ Loaded {len(df)} candles (inkl. Warmup) for {trading_pair} {timeframe}")

            # Indikatoren auf dem GESAMTEN (gepufferten) DataFrame berechnen ...
            df = add_indicators(df)

            # ... aber Setups erst AB dem gewünschten Startzeitpunkt scannen.
            scan_df = df[df["timestamp_ms"] >= args.start * 1000].copy()

            results = scan_setups(
                df=scan_df,
                trading_pair=trading_pair,
                timeframe=timeframe,
                timeframe_seconds=timeframe_seconds,
            )

            # Forward-Returns gegen den VOLLEN df berechnen (damit auch Treffer
            # nahe am Ende noch Zukunftskerzen finden, soweit vorhanden).
            add_forward_returns(results, df, args.forward_horizons)

            print(f"🔍 Found {len(results)} setup matches for {trading_pair} {timeframe}")

            all_results.extend(results)

    if not all_results:
        print("❌ No setup matches found.")
        return

    results_df = pd.DataFrame(all_results)

    results_df = results_df.sort_values(
        by=["setup_candle_time", "trading_pair", "timeframe", "setup_id"]
    ).reset_index(drop=True)

    if args.max_results is not None:
        results_df = results_df.head(args.max_results)

    output_path = Path(args.output)
    results_df.to_csv(output_path, index=False, encoding="utf-8-sig")

    print()
    print(f"✅ Saved setup scan results to: {output_path.resolve()}")
    print(f"📊 Total setup matches saved: {len(results_df)}")

    # Validierungs-Übersicht
    print_validation_summary(results_df, args.forward_horizons)

    print(results_df[
        [
            "trading_pair",
            "timeframe",
            "setup_id",
            "direction",
            "setup_candle_time",
            "create_test_case_timestamp_seconds",
            "close",
        ]
    ].head(30))

    if args.create_test_cases:
        print()
        print("=" * 60)
        print(f"🎯 Selecting {args.num_testcases} random setup matches for testcase creation")
        print("=" * 60)

        selected_df = select_stratified_random_results(
            results_df=results_df,
            total_n=args.num_testcases,
            random_seed=args.random_seed,
        )

        selected_output_path = output_path.with_name(
            output_path.stem + "_selected_for_testcases.csv"
        )

        selected_df.to_csv(selected_output_path, index=False, encoding="utf-8-sig")

        print(f"✅ Saved selected testcase candidates to: {selected_output_path.resolve()}")

        print()
        print("Selected setup distribution:")
        print(selected_df["setup_id"].value_counts())

        print()
        print("Selected strategy category distribution:")
        print(selected_df["setup_category"].value_counts())

        create_test_cases_from_selected_results(
            selected_df=selected_df,
            num_bars_prompt=args.testcase_bars,
            testcase_root=args.testcase_root,
        )


if __name__ == "__main__":
    main()