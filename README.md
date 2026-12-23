# Network upgrades under a fixed budget

![Network upgrades under a fixed budget](cover.png)

With one budget, should the busiest sites be upgraded first?

## Why it matters

Upgrading the busiest sites first is simple, but a busy site that is not growing may never become congested. With one budget, the order of upgrades should reflect future congestion, delivery time and cost.

## Result

Ranking by expected congestion per unit of cost prevented 83.3% of future congestion, against 80.6% for upgrading the busiest sites. The gain is small but steady: it won in 38 of 40 simulated networks.

| Future congestion prevented | |
|---|---|
| Expected congestion per cost | 83.3% |
| Busiest sites first | 80.6% |

## Run it

```bash
pip install -e ".[test]"
pytest
python run.py
```

`run.py` repeats the experiment with a fixed seed and writes `results.json`.

## How it works

1. Simulate 40 networks of 120 sites with different growth, capacity and upgrade costs.
2. Forecast each site's load using only the data available on the planning date.
3. Estimate expected congestion after equipment is delivered, and divide it by cost.
4. Spend the same budget with both rankings, then compare the congestion each one prevented.

## Where it could be used

- Ranking network, power or transport upgrades
- Testing a planning rule against past dates
- Showing the value of forecasts under a fixed budget

## What is in the repository

| File | Purpose |
|---|---|
| `src/capacity/core.py` | The method and the experiment |
| `tests/` | Small cases worked out by hand, and cases that should fail |
| `run.py` | Repeats the experiment with a fixed seed |
| `results.json` | The figures reported above |
| `CITATION.cff` | How to cite this work |

## Limits

Sites are treated separately, so traffic moving to a neighbour after an upgrade is not modelled.

All data is simulated. This repository contains no employer or customer data.

## Author

Dr. Patrick Kuria, data scientist and researcher. [Portfolio](https://dr-patrickkuria.github.io)
