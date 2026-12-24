#!/usr/bin/env python3
"""Print cost and conversion at each funnel stage from a campaign CSV.

Required columns: campaign, spend, leads, qualified_leads, sales
Optional column:  appointments
"""
import csv
import sys

REQUIRED = ("campaign", "spend", "leads", "qualified_leads", "sales")


def number(value, column, line):
    text = (value or "").replace(",", "").replace("\u20b9", "").replace("$", "").strip()
    try:
        result = float(text or 0)
    except ValueError:
        raise ValueError(f"line {line}: '{value}' in '{column}' is not a number") from None
    if not 0 <= result < float("inf"):
        raise ValueError(f"line {line}: '{column}' must be zero or more")
    return result


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            raise ValueError("missing columns: " + ", ".join(missing))
        columns = [c for c in reader.fieldnames if c in REQUIRED[1:] + ("appointments",)]
        rows = []
        for row in reader:
            item = {c: number(row[c], c, reader.line_num) for c in columns}
            item["campaign"] = row["campaign"]
            rows.append(item)
    if not rows:
        raise ValueError("no campaign rows found")
    return rows


def ratio(top, bottom):
    return top / bottom if bottom else None


def metrics(row):
    return {
        "cpl": ratio(row["spend"], row["leads"]),
        "cpql": ratio(row["spend"], row["qualified_leads"]),
        "cost_per_sale": ratio(row["spend"], row["sales"]),
        "qualified_rate": ratio(row["qualified_leads"], row["leads"]),
    }


def report(rows):
    total = {c: sum(r[c] for r in rows) for c in rows[0] if c != "campaign"}
    total["campaign"] = "TOTAL"
    # Cheapest qualified lead first; campaigns with none go last.
    ranked = sorted(rows, key=lambda r: (metrics(r)["cpql"] is None, metrics(r)["cpql"] or 0))
    money = lambda v: "n/a" if v is None else f"{v:,.0f}"
    lines = [
        "| Campaign | Spend | Leads | CPL | Qualified | Qualified % | Cost per qualified | Sales | Cost per sale |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in ranked + [total]:
        m = metrics(r)
        rate = "n/a" if m["qualified_rate"] is None else f"{m['qualified_rate']:.1%}"
        lines.append(
            f"| {r['campaign']} | {money(r['spend'])} | {money(r['leads'])} | {money(m['cpl'])} "
            f"| {money(r['qualified_leads'])} | {rate} | {money(m['cpql'])} "
            f"| {money(r['sales'])} | {money(m['cost_per_sale'])} |"
        )
    wasted = [r for r in rows if r["spend"] and not r["qualified_leads"]]
    if wasted:
        lines.append("")
        lines.append(
            f"Spend with no qualified leads: {money(sum(r['spend'] for r in wasted))} "
            f"({', '.join(r['campaign'] for r in wasted)})"
        )
    return "\n".join(lines)


def main(argv):
    if len(argv) != 2:
        print("usage: python3 tools/funnel_report.py campaigns.csv", file=sys.stderr)
        return 2
    try:
        print(report(load(argv[1])))
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
