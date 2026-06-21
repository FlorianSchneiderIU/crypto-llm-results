from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd


PAPER_ROOT = Path(__file__).resolve().parents[1]
SCRIPT_DIR = Path(__file__).resolve().parent
DATA_DIR = PAPER_ROOT / "data" / "derived"
TABLE_DIR = PAPER_ROOT / "tables"


def add_import_paths() -> None:
    path_str = str(SCRIPT_DIR)
    if path_str not in sys.path:
        sys.path.insert(0, path_str)


def git_value(repo: Path, args: list[str]) -> str:
    try:
        result = subprocess.run(
            ["git", "-C", str(repo), *args],
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        return result.stdout.strip()
    except Exception:
        return ""


def git_dirty_count(repo: Path) -> int:
    status = git_value(repo, ["status", "--short"])
    if not status:
        return 0
    return len([line for line in status.splitlines() if line.strip()])


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def file_kind(path: Path) -> str:
    name = path.name.lower()
    if name in {
        "metrics.json",
        "metrics_fee.json",
        "signal.txt",
        "response.md",
        "no_signal.txt",
        "error.json",
        "feedback_history.json",
        "metadata.json",
        "description.txt",
        "events.json",
        "events_fee.txt",
    }:
        return name
    suffix = path.suffix.lower()
    return suffix[1:] if suffix else "no_extension"


def repair_mojibake(text: str) -> str:
    mojibake_markers = (chr(0x00C3), chr(0x00C2))
    if not any(marker in text for marker in mojibake_markers):
        return text
    try:
        return text.encode("latin1").decode("utf-8")
    except UnicodeError:
        return text


def sanitize_display_path(text: str) -> str:
    add_import_paths()
    import generate_experiment_artifacts as gen

    cleaned = repair_mojibake(text)
    cleaned = cleaned.replace(gen.RAW_PROVIDER_PREFIX, "")
    cleaned = gen.display_text(cleaned)
    replacements = {
        "ä": "ae",
        "ö": "oe",
        "ü": "ue",
        "Ä": "Ae",
        "Ö": "Oe",
        "Ü": "Ue",
        "ß": "ss",
    }
    return "".join(replacements.get(char, char) for char in cleaned)


def write_table(
    filename: str,
    caption: str,
    label: str,
    columns: list[tuple[str, str, int]],
    rows: list[dict],
    resize: bool = True,
) -> None:
    add_import_paths()
    import generate_experiment_artifacts as gen

    gen.write_table(filename, caption, label, columns, rows, resize=resize)


def build_manifest() -> pd.DataFrame:
    add_import_paths()
    import generate_experiment_artifacts as gen

    rows = []
    scan_roots = [Path(root) for root in gen.SCAN_ROOTS]
    experiment_base = Path(gen.EXPERIMENT_ROOT)
    for root in scan_roots:
        if not root.exists():
            rows.append(
                {
                    "scan_root": sanitize_display_path(str(root)),
                    "relative_path": "",
                    "raw_relative_path_sha256": "",
                    "file_name": "",
                    "file_kind": "missing_scan_root",
                    "size_bytes": 0,
                    "mtime_utc": "",
                    "sha256": "",
                    "exists": False,
                }
            )
            continue
        for path in sorted(p for p in root.rglob("*") if p.is_file()):
            stat = path.stat()
            try:
                raw_relative_path = str(path.relative_to(experiment_base))
            except ValueError:
                raw_relative_path = str(path)
            raw_scan_root = str(root.relative_to(experiment_base)) if root.is_relative_to(experiment_base) else str(root)
            rows.append(
                {
                    "scan_root": sanitize_display_path(raw_scan_root),
                    "relative_path": sanitize_display_path(raw_relative_path),
                    "raw_relative_path_sha256": hashlib.sha256(raw_relative_path.encode("utf-8")).hexdigest(),
                    "file_name": path.name,
                    "file_kind": file_kind(path),
                    "size_bytes": stat.st_size,
                    "mtime_utc": datetime.fromtimestamp(stat.st_mtime, timezone.utc).isoformat(),
                    "sha256": sha256_file(path),
                    "exists": True,
                }
            )
    return pd.DataFrame(rows)


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    TABLE_DIR.mkdir(parents=True, exist_ok=True)

    add_import_paths()
    import generate_experiment_artifacts as gen

    manifest = build_manifest()
    manifest_path = DATA_DIR / "raw_result_file_manifest.csv"
    manifest.to_csv(manifest_path, index=False)

    existing = manifest[manifest["exists"] == True].copy()
    manifest_digest = hashlib.sha256(manifest_path.read_bytes()).hexdigest()
    snapshot = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "paper_repository": str(PAPER_ROOT),
        "paper_git_head": git_value(PAPER_ROOT, ["rev-parse", "HEAD"]),
        "paper_git_dirty_count": git_dirty_count(PAPER_ROOT),
        "experiment_repository": str(Path(gen.EXPERIMENT_ROOT).parents[0]),
        "experiment_git_head": git_value(Path(gen.EXPERIMENT_ROOT).parents[0], ["rev-parse", "HEAD"]),
        "experiment_git_dirty_count": git_dirty_count(Path(gen.EXPERIMENT_ROOT).parents[0]),
        "scan_roots": [str(root) for root in gen.SCAN_ROOTS],
        "manifest_file": str(manifest_path.relative_to(PAPER_ROOT)),
        "manifest_sha256": manifest_digest,
        "manifest_rows": int(len(manifest)),
        "manifest_existing_files": int(len(existing)),
        "manifest_total_size_bytes": int(existing["size_bytes"].sum()) if not existing.empty else 0,
    }
    (DATA_DIR / "reproducibility_snapshot.json").write_text(json.dumps(snapshot, indent=2), encoding="utf-8")

    root_rows = []
    if not existing.empty:
        for scan_root, group in existing.groupby("scan_root"):
            root_rows.append(
                {
                    "scan_root": scan_root,
                    "files": int(len(group)),
                    "size_mb": group["size_bytes"].sum() / (1024 * 1024),
                    "metrics_json": int((group["file_kind"] == "metrics.json").sum()),
                    "fee_metrics_json": int((group["file_kind"] == "metrics_fee.json").sum()),
                    "signals": int((group["file_kind"] == "signal.txt").sum()),
                    "responses": int((group["file_kind"] == "response.md").sum()),
                    "no_signal": int((group["file_kind"] == "no_signal.txt").sum()),
                    "errors": int((group["file_kind"] == "error.json").sum()),
                }
            )
    pd.DataFrame(root_rows).to_csv(DATA_DIR / "raw_result_manifest_by_root.csv", index=False)
    write_table(
        "generated_raw_result_manifest_by_root.tex",
        r"Raw-result file manifest summary by scanned experiment root. The full SHA-256 file manifest is stored in \texttt{Data/generated/raw\_result\_file\_manifest.csv}.",
        "tab:generated_raw_result_manifest_by_root",
        [
            ("scan_root", "Scan root", 0),
            ("files", "Files", 0),
            ("size_mb", "Size (MB)", 2),
            ("metrics_json", "metrics", 0),
            ("fee_metrics_json", "fee metrics", 0),
            ("signals", "signal", 0),
            ("responses", "response", 0),
            ("no_signal", "no signal", 0),
            ("errors", "error", 0),
        ],
        sorted(root_rows, key=lambda row: row["scan_root"]),
    )

    # Note: per-repo uncommitted-file ("dirty") counts are intentionally excluded
    # from the published table -- they vary by working tree and read as if the
    # build came from an uncommitted state. They remain in reproducibility_snapshot.json.
    results_repo_head = os.environ.get("RESULTS_REPO_HEAD", "")
    snapshot_rows = [
        {"item": "Manuscript git HEAD", "value": snapshot["paper_git_head"][:12]},
        {"item": "Results repository HEAD", "value": results_repo_head[:12] or "(set at release)"},
        {"item": "Artifact manifest SHA-256", "value": snapshot["manifest_sha256"][:16]},
    ]
    write_table(
        "generated_reproducibility_snapshot.tex",
        "Reproducibility snapshot for the manuscript build: the manuscript commit hash, the public results-repository commit hash, and the SHA-256 over the released artifact manifest used to generate the tables and figures.",
        "tab:generated_reproducibility_snapshot",
        [("item", "Item", 0), ("value", "Value", 0)],
        snapshot_rows,
        resize=False,
    )
    print(f"Generated raw-result manifest with {len(existing)} existing files")


if __name__ == "__main__":
    main()
