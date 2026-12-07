#!/usr/bin/env python3
"""Compare normalized browser-task usage records without mixing platforms."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

METRICS = ("input_tokens", "output_tokens", "credits", "browser_calls", "screenshots", "captured_chars")
IDENTITY = ("task_id", "agent", "model", "platform")


def load_record(path: Path) -> dict[str, Any]:
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"Cannot read {path}: {exc}") from exc
    if not isinstance(record, dict):
        raise ValueError(f"{path} must contain a JSON object")
    for key in (*IDENTITY, "skill_enabled", "success"):
        if key not in record:
            raise ValueError(f"{path} is missing required field: {key}")
    return record


def percent_change(baseline: float | int | None, efficient: float | int | None) -> str:
    if baseline is None or efficient is None:
        return "not recorded"
    if not isinstance(baseline, (int, float)) or not isinstance(efficient, (int, float)):
        return "invalid metric"
    if baseline == 0:
        return "n/a (baseline is zero)"
    saved = (baseline - efficient) / baseline * 100
    return f"{saved:+.1f}% lower" if saved >= 0 else f"{abs(saved):.1f}% higher"


def compare(baseline: dict[str, Any], efficient: dict[str, Any]) -> str:
    errors = [key for key in IDENTITY if baseline[key] != efficient[key]]
    if errors:
        raise ValueError("Records must match on: " + ", ".join(errors))
    if baseline["skill_enabled"] is not False or efficient["skill_enabled"] is not True:
        raise ValueError("Pass a baseline with skill_enabled=false and a comparison with skill_enabled=true")

    lines = [
        f"Task: {baseline['task_id']} | Agent: {baseline['agent']} | Model: {baseline['model']} | Platform: {baseline['platform']}",
        f"Succeeded: baseline={baseline['success']}, with_skill={efficient['success']}",
        "Savings are only meaningful when both runs succeeded and platform metrics are comparable.",
    ]
    for metric in METRICS:
        before, after = baseline.get(metric), efficient.get(metric)
        if before is None and after is None:
            continue
        lines.append(f"{metric}: baseline={before}, with_skill={after}, change={percent_change(before, after)}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path, help="JSON usage record with skill_enabled=false")
    parser.add_argument("with_skill", type=Path, help="JSON usage record with skill_enabled=true")
    args = parser.parse_args()
    try:
        print(compare(load_record(args.baseline), load_record(args.with_skill)))
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
