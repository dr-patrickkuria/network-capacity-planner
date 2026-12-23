# Figshare entry

Copy these into the Figshare form.

**Title:** Network upgrades under a fixed budget: Python code and simulated experiment

**Item type:** Software

**Authors:** Patrick Kuria

**Categories (choose the closest):** Applied statistics; Statistical data science

**Keywords:** capacity planning, forecasting, decision making, simulation, telecom, python, simulated data

**Licence:** MIT

**Description:**

With one budget, should the busiest sites be upgraded first? This item contains a tested Python implementation and a repeatable experiment that answers the question on simulated data.

Ranking by expected congestion per unit of cost prevented 83.3% of future congestion, against 80.6% for upgrading the busiest sites. The gain is small but steady: it won in 38 of 40 simulated networks.

Limitation: Sites are treated separately, so traffic moving to a neighbour after an upgrade is not modelled.

Contents: source code in src, tests in tests, run.py to repeat the experiment with a fixed seed, results.json with the reported figures, and cover.png. Requires Python 3.10 or later; the packages needed are listed in pyproject.toml. All data is simulated, and no employer or customer data is included.

**Files:** upload cover.png and a zip of this repository.
