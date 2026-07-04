"""Christofides approximation algorithm"""
from algorithm.graph import build_distance_matrix
from algorithm.mst import prim_mst
from algorithm.matching import odd_degree_vertices, greedy_matching
from algorithm.multigraph import build_multigraph
from algorithm.euler import eulerian_circuit
from algorithm.hamilton import hamiltonian_circuit
from visualize import Visualizer
from data.nodes import nodes, CRS

dist = build_distance_matrix(nodes)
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
vis.draw("done", edges=vis.circuit_edges(tour))                 # done
