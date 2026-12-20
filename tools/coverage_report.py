"""Compute recording index coverage from a local single-channel interval CSV."""

import argparse
import csv
import json
from pathlib import Path


def coverage(intervals, start, end, tolerance=1):
    if end <= start or tolerance < 0:
        raise ValueError("Use a positive window and nonnegative tolerance")
    spans = []
    for left, right in sorted(intervals):
        if right < left:
            raise ValueError("An interval ends before it starts")
        left, right = max(start, left), min(end, right)
        if left >= right:
            continue
        if spans and left - spans[-1][1] <= tolerance:
            spans[-1][1] = max(right, spans[-1][1])
        else:
            spans.append([left, right])

    gaps = []
    cursor = start
    for left, right in spans:
        if left > cursor:
            gaps.append(left - cursor)
        cursor = right
    if cursor < end:
        gaps.append(end - cursor)
    length = end - start
    missing = sum(gaps)
    return {
        "window_seconds": length,
        "covered_seconds": length - missing,
        "uncovered_seconds": missing,
        "coverage_percent": round((length - missing) * 100 / length, 3),
        "spans": len(spans),
        "gaps": len(gaps),
        "gaps_at_least_60s": sum(duration >= 60 for duration in gaps),
        "largest_gap_seconds": max(gaps, default=0),
    }


def read_intervals(path):
    with path.open(encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        if next(rows, None) != ["start", "end"]:
            raise ValueError("Expected CSV header start,end")
        for row in rows:
            if not row:
                continue
            try:
                left, right = map(int, row)
            except ValueError:
                raise ValueError(f"Expected two integer times at line {rows.line_num}") from None
            yield left, right


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("start", type=int)
    parser.add_argument("end", type=int)
    parser.add_argument("--tolerance", type=int, default=1)
    args = parser.parse_args()
    try:
        report = coverage(read_intervals(args.file), args.start, args.end, args.tolerance)
    except (ValueError, OSError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
