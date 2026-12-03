"""Phase 4 - runtime measurement of each major stage + charts."""
import time
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from models import generate_graph, generate_parcels
from sorting import prioritise
from knapsack import knapsack
from graph import Graph, nearest_neighbour_route

SIZES = [10, 50, 100, 250, 500, 1000]
CAPACITY = 100


def timed(fn, *a):
    t = time.perf_counter()
    r = fn(*a)
    return r, (time.perf_counter() - t) * 1000  # ms


def run_benchmarks(sizes=SIZES, verbose=True):
    rows = []
    for n in sizes:
        n_nodes = max(10, n // 2)
        parcels = generate_parcels(n, n_nodes)
        g = Graph(n_nodes, generate_graph(n_nodes))
        ordered, t_sort = timed(prioritise, parcels)
        (_, chosen, _), t_knap = timed(knapsack, ordered, CAPACITY)
        stops = {p.dest for p in chosen}
        (route, km, _), t_route = timed(nearest_neighbour_route, g, 0, stops)
        _, t_heap = timed(g.dijkstra, 0)
        _, t_naive = timed(g.dijkstra_naive, 0)
        rows.append(dict(n=n, sort=t_sort, knapsack=t_knap, route=t_route,
                         dij_heap=t_heap, dij_naive=t_naive, selected=len(chosen), km=km))
        if verbose:
            print(f"n={n:<5} sort={t_sort:8.3f}ms knap={t_knap:8.3f}ms "
                  f"route={t_route:8.3f}ms | dijkstra heap={t_heap:7.3f}ms naive={t_naive:7.3f}ms")
    return rows


def make_charts(rows):
    ns = [r["n"] for r in rows]
    plt.figure(figsize=(7, 4.2))
    for k, lbl in [("sort", "Merge sort"), ("knapsack", "Knapsack DP"), ("route", "NN-TSP routing")]:
        plt.plot(ns, [r[k] for r in rows], marker="o", label=lbl)
    plt.xlabel("Number of parcels"); plt.ylabel("Runtime (ms)")
    plt.title("Runtime of major steps vs input size"); plt.grid(alpha=.3); plt.legend()
    plt.tight_layout(); plt.savefig("charts/runtime_stages.png", dpi=150); plt.close()

    plt.figure(figsize=(7, 4.2))
    plt.plot(ns, [r["dij_heap"] for r in rows], marker="o", label="Heap Dijkstra")
    plt.plot(ns, [r["dij_naive"] for r in rows], marker="s", label="Naive Dijkstra O(V^2)")
    plt.xlabel("Number of parcels (graph has n/2 nodes)"); plt.ylabel("Runtime (ms)")
    plt.title("Dijkstra: heap vs naive"); plt.grid(alpha=.3); plt.legend()
    plt.tight_layout(); plt.savefig("charts/dijkstra_compare.png", dpi=150); plt.close()


if __name__ == "__main__":
    make_charts(run_benchmarks())
    print("Charts saved to charts/")
