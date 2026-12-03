"""Intelligent Courier Planning System - integrated demo (Phases 1-4)."""
import sys
from models import generate_graph, generate_parcels, save_dataset, load_dataset
from sorting import prioritise
from knapsack import knapsack, print_dp_table
from graph import Graph, nearest_neighbour_route

CAPACITY = 40   # vehicle capacity in kg
DATASETS = {"small": (10, 8), "medium": (100, 30), "large": (500, 120)}  # parcels, nodes


def banner(t):
    print("\n" + "=" * 70 + f"\n{t}\n" + "=" * 70)


def plan(name, verbose=True):
    parcels, edges = load_dataset(name)
    n_nodes = max(max(u, v) for u, v, _ in edges) + 1
    graph = Graph(n_nodes, edges)

    banner(f"[{name.upper()}] Phase 2a - Parcels sorted by deadline/priority (merge sort)")
    ordered = prioritise(parcels)
    for p in ordered[:10]:
        print(" ", p)
    if len(ordered) > 10:
        print(f"  ... ({len(ordered) - 10} more)")

    banner(f"[{name.upper()}] Phase 2b - Knapsack DP (capacity {CAPACITY} kg)")
    best, chosen, dp = knapsack(ordered, CAPACITY)
    if verbose and len(parcels) <= 10:
        print_dp_table(ordered, dp, max_cols=17)
    print(f"\nBest total priority value : {best}")
    print(f"Parcels selected ({len(chosen)})   : {[f'P{p.pid}' for p in chosen]}")
    print(f"Load                      : {sum(p.weight for p in chosen)}/{CAPACITY} kg")

    banner(f"[{name.upper()}] Phase 3 - Route (Dijkstra + nearest-neighbour TSP)")
    stops = {p.dest for p in chosen}
    route, km, full = nearest_neighbour_route(graph, 0, stops)
    print("Delivery points to visit  :", sorted(stops))
    print("Visit order               :", " -> ".join(f"N{x}" for x in route))
    print("Full road path            :", " -> ".join(f"N{x}" for x in full))
    print(f"Total route length        : {km} km")
    return chosen, route, km


if __name__ == "__main__":
    for name, (np_, nn) in DATASETS.items():
        save_dataset(name, generate_parcels(np_, nn), generate_graph(nn))
    which = sys.argv[1] if len(sys.argv) > 1 else "small"
    plan(which)
    if "--bench" in sys.argv:
        from benchmark import run_benchmarks, make_charts
        banner("Phase 4 - Performance benchmark")
        make_charts(run_benchmarks())
