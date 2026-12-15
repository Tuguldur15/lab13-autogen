import json
import sys

if len(sys.argv) < 2:
    print("Usage: python covpct.py <coverage.json>")
    sys.exit(1)

with open(sys.argv[1], "r", encoding="utf-8") as f:
    data = json.load(f)

totals = data.get("totals", {})
pct = totals.get("percent_covered")

if pct is None:
    num_statements = totals.get("num_statements", 0)
    missing_lines = totals.get("missing_lines", 0)
    pct = ((num_statements - missing_lines) / num_statements * 100.0) if num_statements else 0.0

print(f"{pct:.2f}%")
