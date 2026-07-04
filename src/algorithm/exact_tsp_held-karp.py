"""Exact TSP solution using Held-Karp dynamic programming."""
import numpy as np
from python_tsp.exact import solve_tsp_dynamic_programming


def exact_tsp_cost(dist):
    """Return the optimal TSP tour cost using Held-Karp (O(n^2 * 2^n))."""
    _, cost = solve_tsp_dynamic_programming(np.array(dist))
    return cost
