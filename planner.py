"""Material-constrained production planner: flags machines that will miss dispatch."""
import argparse, csv
from datetime import date, timedelta
from pathlib import Path


def read(folder, name):
    with open(Path(folder) / name, newline="") as f:
        return list(csv.DictReader(f))


def add_workdays(start, days):
    """Return the date after the given number of Monday-Friday days."""
    while days > 0:
        start += timedelta(1)
        if start.weekday() < 5:
            days -= 1
    return start


def plan(machines, parts, bom, today):
    """Allocate shared parts to the earliest dispatch first and return one row per machine."""
    stock = {p["part"]: p for p in parts}
    needed = {}  # running demand per part
    results = []
    for m in sorted(machines, key=lambda x: (x["dispatch"], x["machine"])):
        ready, delaying = today, "-"
        for line in (b for b in bom if b["machine"] == m["machine"]):
            part = stock[line["part"]]
            needed[line["part"]] = total = needed.get(line["part"], 0) + int(line["qty"])
            have, on_order = int(part["in_stock"]), int(part["on_order"])
            if total <= have:
                available = today
            elif total <= have + on_order:
                available = date.fromisoformat(part["arrival"])
            else:  # place a new order today
                available = today + timedelta(int(part["lead_days"]))
            if available > ready:
                ready, delaying = available, line["part"]
        finish = add_workdays(ready, int(m["build_days"]))
        late = max(0, (finish - date.fromisoformat(m["dispatch"])).days)
        results.append({"machine": m["machine"], "dispatch": m["dispatch"],
                        "ready": ready.isoformat(), "finish": finish.isoformat(),
                        "days_late": late, "delaying_part": delaying if late else "-"})
    return results


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default=Path(__file__).parent / "data")
    ap.add_argument("--date", default="2027-01-01", type=date.fromisoformat, help="planning date")
    args = ap.parse_args()
    rows = plan(*(read(args.data, f) for f in ("machines.csv", "parts.csv", "bom.csv")), args.date)
    fmt = "{machine:<8}{dispatch:<12}{ready:<12}{finish:<12}{days_late:<10}{delaying_part}"
    print(fmt.format(machine="Machine", dispatch="Dispatch", ready="Parts ready",
                     finish="Finish", days_late="Days late", delaying_part="Delaying part"))
    for r in rows:
        print(fmt.format(**r))


if __name__ == "__main__":
    main()
