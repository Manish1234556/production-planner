# Material-Constrained Production Planner

Which machines will miss dispatch, and which part is holding them up?

## Run
Needs Python 3.8+, no extra packages.

    python planner.py
    python -m unittest

## How it works
1. Machines are ranked by dispatch date.
2. Each part's stock goes to the earliest machine first, then the open order, then a new order placed on the planning date.
3. Finish date = latest part-ready date + build days, counting Monday to Friday only.

## Sample result
With the made-up data in `data/`, M1 is 13 days late because of the new motor.

## Limitations
Five-day week with no holidays, lead times in calendar days, no capacity limits, one open order per part, and a new order is assumed large enough.

## Next steps
Add holidays, a second vendor per part, add work-centre capacity.

## Credits
Code, including weekend scheduling, written with AI assistance (Claude).
