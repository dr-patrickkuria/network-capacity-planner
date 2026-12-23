import numpy as np
from capacity.core import expected_score, prevented, select, simulate


def test_selection_respects_budget():
    cost = np.array([2.0, 2.0, 1.0])
    chosen = select(np.array([3.0, 2.0, 1.0]), cost, 3)
    assert chosen == [0, 2] and cost[chosen].sum() <= 3


def test_nothing_is_prevented_before_delivery():
    future = np.array([[20.0], [5.0]])
    assert prevented(future, np.array([10.0]), [0], lead=1) == 0
    assert prevented(future, np.array([10.0]), [0], lead=0) == 10


def test_score_is_zero_with_ample_capacity():
    load, _, cost = simulate(np.random.default_rng(0), sites=5)
    score = expected_score(load, np.full(5, 1e6), cost, np.random.default_rng(0), 4, 12)
    assert (score == 0).all()
