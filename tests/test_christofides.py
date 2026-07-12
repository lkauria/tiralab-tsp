"""End-to-end test: run the full Christofides pipeline on random networks."""
import sys
import os
import random
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../src"))
from algorithm.graph import build_distance_matrix
from algorithm.mst import prim_mst
from algorithm.matching import odd_degree_vertices, greedy_matching
from algorithm.multigraph import build_multigraph
from algorithm.euler import eulerian_circuit
from algorithm.hamilton import hamiltonian_circuit
from algorithm.exact import exact_tsp_cost


def _run_christofides(dist):
    """Run the full Christofides pipeline and return the resulting tour."""
    mst = prim_mst(dist)
    odd = odd_degree_vertices(mst)
    matching = greedy_matching(odd, dist)
    multigraph = build_multigraph(mst, matching, dist)
    circuit = eulerian_circuit(multigraph)
    return hamiltonian_circuit(circuit, dist)


class TestChristofidesEndToEnd(unittest.TestCase):
    def test_valid_tour_on_100_random_networks(self):
        random.seed(42)  # fixed seed so the test is reproducible, not flaky

        for i in range(100):
            n = random.randint(3, 50)
            nodes = [(random.uniform(0, 1000), random.uniform(0, 1000)) for _ in range(n)]
            dist = build_distance_matrix(nodes)
            tour = _run_christofides(dist)

            with self.subTest(network=i, n=n):
                # every node visited exactly once, then back to the start
                self.assertEqual(len(tour), n + 1)
                self.assertEqual(tour[0], tour[-1])
                self.assertEqual(sorted(tour[:-1]), list(range(n)))

                cost = sum(dist[tour[j]][tour[j + 1]] for j in range(len(tour) - 1))
                self.assertGreater(cost, 0)

    def test_exact_comparison_on_10_random_networks(self):
        # Held-Karp is O(n^2 * 2^n), so keep the node count small and the sample size low
        random.seed(7)
        RATIO_UPPER_BOUND = 1.5  # Christofides' theoretical approximation bound.
        # Not formally guaranteed here since greedy (not minimum-weight) matching
        # is used, but expected to hold in practice on these random instances.

        for i in range(10):
            n = random.randint(4, 15)
            nodes = [(random.uniform(0, 1000), random.uniform(0, 1000)) for _ in range(n)]
            dist = build_distance_matrix(nodes)

            tour = _run_christofides(dist)
            christofides_cost = sum(dist[tour[j]][tour[j + 1]] for j in range(len(tour) - 1))
            exact_cost = exact_tsp_cost(dist)

            with self.subTest(network=i, n=n):
                self.assertGreater(exact_cost, 0)
                ratio = christofides_cost / exact_cost
                # Christofides can't beat the optimum (allow tiny float slack)
                self.assertGreaterEqual(ratio, 1.0 - 1e-9)
                self.assertLessEqual(ratio, RATIO_UPPER_BOUND)


if __name__ == "__main__":
    unittest.main()