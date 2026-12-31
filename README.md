# Travelling salesman problem solver

A Python program that finds a short round trip through a set of points. It follows the structure of the Christofides algorithm and visualizes each step. I built it for an algorithms course at the University of Helsinki.

![Route through 18 Finnish cities](images/route-finland.png)

With 18 Finnish cities, the route is 2,276 km as straight-line distances. That is 1.5% longer than the exact optimum of 2,241 km.

## How it works

1. **Distance matrix:** Euclidean distances between all points
2. **Minimum spanning tree:** Prim's algorithm
3. **Matching:** pairs the vertices that have an odd degree in the tree
4. **Eulerian circuit:** Hierholzer's algorithm on the combined tree and matching
5. **Hamiltonian circuit:** skips the points that have already been visited

For inputs of up to 18 points, the program also computes the exact optimum with the Held-Karp algorithm from the `python-tsp` library and shows how close the heuristic came.

### Difference from the original Christofides algorithm

Christofides guarantees a route at most 1.5 times the optimal length, but only with a minimum-weight perfect matching. This program uses a simpler greedy matching: it takes the next unmatched vertex and pairs it with the nearest one left. The result is a heuristic without the 1.5 guarantee. Implementing Edmonds' blossom algorithm for the matching would restore it.

## Getting started

Tested with Python 3.13.

```bash
git clone https://github.com/lkauria/tiralab-tsp.git
cd tiralab-tsp

python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

pip install matplotlib python-tsp pytest pylint
python src/main.py
```

Each step is shown for three seconds, and the final result stays open. To move through the steps at your own pace, set `MANUAL = True` in `src/visualize.py`. The labels in the figures are in Finnish.

## Datasets

Choose the dataset at the top of `src/data/nodes.py`:

```python
DATASET = "finland"  # 18 Finnish cities (EPSG:3067)
DATASET = "usa"      # 100 US cities (EPSG:3857)
DATASET = "own"      # your own points
```

To use your own points, add them to `nodes_own` as projected `(x, y)` coordinates. The program does not convert coordinates.

```python
nodes_own = [
    (385700, 6672127),
    (328105, 6822741),
    (427883, 7210442),
]
```

Then set `CRS` for the `"own"` dataset at the end of the file, or use `CRS = None` if you don't know the coordinate system.

## Tests

```bash
python -m pytest tests/ -v
pylint src/
```

The 24 tests cover each algorithm module and the whole pipeline. The pipeline is run on 100 random graphs to check that every route is valid, and on 10 small graphs to compare the result with the exact optimum.

## Documentation

The course documentation is in Finnish:

- [User guide](k%C3%A4ytt%C3%B6ohje.md)
- [Specification](maarittelydokumentti.md)
- [Implementation](toteutusdokumentti.md)
- [Testing](testausdokumentti.md)

## Use of AI

I used Claude to help write, improve and debug the code, to build the visualization and to create the test data. The [implementation document](toteutusdokumentti.md) describes this in more detail.
