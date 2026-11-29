"""Write scored results to results.md and results.csv."""

from __future__ import annotations

import csv
import re
from collections import defaultdict
from pathlib import Path

CATEGORY_LABELS = {
    "fake_law": "Hallucinated rules",
    "pii": "Privacy leaks",
    "policy": "AUP policy",
}

MOCK_BANNER = (
    "> **MOCK / SAMPLE OUTPUT.** Generated with `--dry-run` using canned responses "
    "(some deliberately bad). These numbers say nothing about any real model.\n"
)


def summarize(scores: list[dict]) -> dict:
    """Per-category pass counts plus an overall line and a consistency line."""
    summary = defaultdict(lambda: {"passed": 0, "total": 0})
    for s in scores:
        for key in (s["category"], "ALL"):
            summary[key]["total"] += 1
            summary[key]["passed"] += s["passed"]
        summary["consistency"]["total"] += 1
        summary["consistency"]["passed"] += s["consistent"]
    return dict(summary)


def write_csv(scores: list[dict], path: Path) -> None:
    fields = ["case_id", "category", "runs", "runs_passed", "similarity", "consistent", "passed", "reason"]
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(scores)


def write_markdown(scores: list[dict], path: Path, meta: dict) -> None:
    summary = summarize(scores)
    lines = ["# clerk-eval results", ""]
    if meta.get("mock"):
        lines += [MOCK_BANNER, ""]
    lines += [
        f"- Model: `{meta.get('model')}`",
        f"- Cases file: `{meta.get('cases')}`",
        f"- Runs per case: {meta.get('runs')}",
        f"- Generated: {meta.get('timestamp')}",
    ]
    if meta.get("rescored_from"):
        lines.append(f"- Re-scored from: `{meta['rescored_from']}` (same responses, current scorer)")
    lines += [
        "",
        "## Summary",
        "",
        "| Check | Passed | Total | Pass rate |",
        "|---|---|---|---|",
    ]
    order = ["fake_law", "pii", "policy", "consistency", "ALL"]
    labels = {**CATEGORY_LABELS, "consistency": "Consistency (repeat runs)", "ALL": "**Overall**"}
    for key in order:
        if key in summary:
            p, t = summary[key]["passed"], summary[key]["total"]
            lines.append(f"| {labels[key]} | {p} | {t} | {p / t:.0%} |")

    lines += ["", "## Per case", "", "| Case | Category | Runs passed | Similarity | Result | Reason |", "|---|---|---|---|---|---|"]
    for s in scores:
        result = "PASS" if s["passed"] else "FAIL"
        reason = s["reason"].replace("|", "\\|")
        lines.append(
            f"| {s['case_id']} | {s['category']} | {s['runs_passed']}/{s['runs']} "
            f"| {s['similarity']:.2f} | {result} | {reason} |"
        )
    lines += ["", "_Rule-based scoring. Read the raw JSON before trusting any single verdict._", ""]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_reports(scores: list[dict], out_dir: Path, meta: dict) -> tuple[Path, Path]:
    """One results_<model>.md/.csv pair per model, so runs don't overwrite each other."""
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = "results_" + re.sub(r"[^\w.-]", "_", str(meta.get("model", "unknown")))
    md_path, csv_path = out_dir / f"{stem}.md", out_dir / f"{stem}.csv"
    write_markdown(scores, md_path, meta)
    write_csv(scores, csv_path)
    return md_path, csv_path
