# Intelligent Courier Planning System

Integrated Python prototype (Capstone) that prioritises parcels, packs the best set for one
trip, plans the shortest delivery route and benchmarks every stage.

| Module | Algorithm | Complexity |
|---|---|---|
| `sorting.py` | Merge sort (deadline, then priority) | O(n log n) |
| `knapsack.py` | 0/1 Knapsack, dynamic programming | O(n·W) |
| `graph.py` | Dijkstra (binary heap) + Nearest-Neighbour TSP | O((V+E) log V) per source, O(k·(V+E) log V) for k stops |
| `benchmark.py` | Runtime measurement + matplotlib charts | - |
| `models.py` | Parcel dataclass, random dataset generator, CSV/JSON IO | - |

## Run
```bash
pip install matplotlib
python main.py small            # or medium / large
python main.py small --bench    # also runs the Phase 4 benchmark and saves charts/
python benchmark.py             # benchmark only
```
Datasets are (re)generated into `data/` on every run (fixed seeds, so results are reproducible).
Console traces are saved in `screenshots/`, charts in `charts/`.
