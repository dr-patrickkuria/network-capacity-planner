"""Choose which network sites to upgrade under one budget."""
import numpy as np


def simulate(rng, sites=120, weeks=156):
    """Load, capacity and upgrade cost. Growth differs by site."""
    t = np.arange(weeks)
    growth = rng.gamma(2, 0.0012, sites)
    noise = np.zeros((weeks, sites))
    for i in range(1, weeks):
        noise[i] = 0.5 * noise[i - 1] + rng.normal(0, 0.05, sites)
    load = rng.uniform(40, 80, sites) * np.exp(
        growth * t[:, None] + 0.06 * np.sin(2 * np.pi * t[:, None] / 52) + noise)
    return load, rng.uniform(85, 115, sites), rng.uniform(1, 3, sites)


def busiest_score(history, capacity, cost, **_):
    """Baseline: recent utilisation."""
    return history[-4:].mean(axis=0) / capacity


def expected_score(history, capacity, cost, rng, lead, horizon, draws=300, block=4):
    """Expected congestion after delivery, per unit of cost."""
    n = len(history)
    t = np.arange(n + horizon)
    a = 2 * np.pi * t / 52
    X = np.column_stack([np.ones(n + horizon), t, np.sin(a), np.cos(a)])
    beta, *_ = np.linalg.lstsq(X[:n], np.log(history), rcond=None)
    residuals = np.log(history) - X[:n] @ beta
    mean = X[n:] @ beta
    count = -(-horizon // block)
    idx = (rng.integers(0, n - block + 1, (draws, count))[:, :, None]
           + np.arange(block)).reshape(draws, -1)[:, :horizon]
    paths = np.exp(mean + residuals[idx])
    excess = np.maximum(paths - capacity, 0)[:, lead:]
    return excess.sum(axis=1).mean(axis=0) / cost


def select(score, cost, budget):
    """Take the best score that still fits until nothing does."""
    chosen, left = [], budget
    for s in np.argsort(-score):
        if score[s] > 0 and cost[s] <= left:
            chosen.append(int(s))
            left -= cost[s]
    return chosen


def prevented(future, capacity, chosen, lead):
    """Excess load avoided at chosen sites once equipment is delivered."""
    return float(np.maximum(future[lead:, chosen] - capacity[chosen], 0).sum())


def experiment(networks=40, budget=30, horizon=52, lead=8, seed=11):
    rng = np.random.default_rng(seed)
    total = {"busiest": 0.0, "expected": 0.0, "all_congestion": 0.0}
    wins = 0
    for _ in range(networks):
        load, capacity, cost = simulate(rng)
        history, future = load[:-horizon], load[-horizon:]
        a = prevented(future, capacity, select(busiest_score(history, capacity, cost), cost, budget), lead)
        score = expected_score(history, capacity, cost, rng, lead, horizon)
        b = prevented(future, capacity, select(score, cost, budget), lead)
        total["busiest"] += a
        total["expected"] += b
        total["all_congestion"] += prevented(future, capacity, list(range(len(cost))), lead)
        wins += b > a
    return {"busiest_share": round(total["busiest"] / total["all_congestion"], 3),
            "expected_share": round(total["expected"] / total["all_congestion"], 3),
            "improvement": round(total["expected"] / total["busiest"] - 1, 3),
            "wins": int(wins), "networks": networks}
