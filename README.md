# Material-Constrained Production Planner

Which machines will miss dispatch, and which part is holding them up?

## Run
Needs Python 3.8+, no extra packages.

    python planner.py
    python -m unittest

## How it works
1. Machines are ranked by dispatch date.
2. Each part's stock goes to the earliest machine first, then the open order, then a new order placed on the planning date.
3. Finish date = latest part arrival + build days.

## Sample result
With the made-up data in `data/`, M1 is 7 days late because of the new motor.

## Limitations
Calendar days only, no capacity limits, one open order per part, and a new order is assumed large enough.

## Next steps
Skip weekends, add a second vendor per part, add work-centre capacity.

## Credits
Starter version written with AI assistance (Claude).
