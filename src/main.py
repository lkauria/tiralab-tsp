"""Christofides approximation algorithm"""
import threading
from algorithm.exact import exact_tsp_cost
from algorithm.graph import build_distance_matrix
from algorithm.mst import prim_mst
from algorithm.matching import odd_degree_vertices, greedy_matching
from algorithm.multigraph import build_multigraph
from algorithm.euler import eulerian_circuit
from algorithm.hamilton import hamiltonian_circuit
from visualize import Visualizer
from data.nodes import nodes, CRS

EXACT_NODE_LIMIT = 18

dist = build_distance_matrix(nodes)

# start Held-Karp in background so it runs while the user views the steps
exact_result = {}
if len(nodes) <= EXACT_NODE_LIMIT:
    exact_thread = threading.Thread(
        target=lambda: exact_result.update({"cost": exact_tsp_cost(dist)})
    )
    exact_thread.start()

# Christofides algorithm    
mst = prim_mst(dist)
odd = odd_degree_vertices(mst)
matching = greedy_matching(odd, dist)
multigraph = build_multigraph(mst, matching, dist)

vis = Visualizer(nodes, crs=CRS)
vis.draw(1)                                                     # step 1: input nodes
vis.draw(2, edges=vis.mst_edges(mst))                           # step 2: MST
vis.draw(3, edges=vis.mst_edges(mst), highlight_edges=matching) # step 3: MST + matching

circuit = eulerian_circuit(multigraph)
vis.draw(4, edges=vis.circuit_edges(circuit))                   # step 4: Eulerian circuit

tour = hamiltonian_circuit(circuit, dist)
vis.draw(5, edges=vis.circuit_edges(tour))                      # step 5: Hamiltonian circuit

christofides_cost = sum(dist[tour[i]][tour[i + 1]] for i in range(len(tour) - 1))

# Compare Christofides cost to exact Held-Karp cost if available
if len(nodes) <= EXACT_NODE_LIMIT:
    exact_thread.join()
    exact_cost = exact_result["cost"]
    ratio = christofides_cost / exact_cost
    info = (
        f"Christofides: {christofides_cost:.2f}\n"
        f"Exact (Held-Karp): {exact_cost:.2f}\n"
        f"Ratio: {ratio:.3f}x"
    )
else:
    info = f"Christofides: {christofides_cost:.2f}"

vis.draw("done", edges=vis.circuit_edges(tour), info_text=info)  # done
