import unittest
from datetime import date
from planner import add_workdays, plan

TODAY = date(2027, 1, 1)
PART = {"part": "Motor", "in_stock": "1", "on_order": "0", "arrival": "", "lead_days": "56"}


def machine(name, dispatch):
    return {"machine": name, "dispatch": dispatch, "build_days": "10"}


class PlannerTest(unittest.TestCase):
    def test_earliest_dispatch_gets_stock(self):
        machines = [machine("B", "2027-03-01"), machine("A", "2027-02-01")]
        bom = [{"machine": n, "part": "Motor", "qty": "1"} for n in "AB"]
        first, second = plan(machines, [PART], bom, TODAY)
        self.assertEqual((first["machine"], first["days_late"]), ("A", 0))
        self.assertEqual((second["days_late"], second["delaying_part"]), (11, "Motor"))

    def test_weekends_are_skipped(self):
        self.assertEqual(add_workdays(date(2027, 1, 1), 1), date(2027, 1, 4))


if __name__ == "__main__":
    unittest.main()
