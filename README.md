# Network upgrades under a fixed budget

![Network upgrades under a fixed budget](cover.png)

With one budget, should the busiest sites be upgraded first?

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

The method is in `src/capacity/core.py`, with a short note on each function. The tests in `tests/` check it against small cases worked out by hand and against cases that should fail.

## Limits

Sites are treated separately, so traffic moving to a neighbour after an upgrade is not modelled.

All data is simulated. This repository contains no employer or customer data.
