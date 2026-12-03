"""Data models and dataset generation for the courier planner."""
import csv
import json
import random
from dataclasses import dataclass


@dataclass
class Parcel:
    pid: int
    weight: int      # kg
    priority: int    # 1 (low) .. 10 (urgent) -> used as knapsack value
    deadline: int    # hours from now
    dest: int        # delivery point (graph node id)

    def __str__(self):
        return (f"P{self.pid:<3} w={self.weight:<3}kg prio={self.priority:<2} "
                f"deadline={self.deadline:<2}h dest=N{self.dest}")


def generate_graph(n_nodes, extra_edges_factor=2, seed=42):
    """Random connected, undirected weighted graph. Node 0 is the depot.
    Returns an edge list [(u, v, km)]."""
    rnd = random.Random(seed)
    edges, seen = [], set()

    def add(u, v):
        key = (min(u, v), max(u, v))
        if u != v and key not in seen:
            seen.add(key)
            edges.append((u, v, rnd.randint(2, 30)))

    for v in range(1, n_nodes):            # random spanning tree => connected
        add(v, rnd.randrange(0, v))
    for _ in range(n_nodes * extra_edges_factor):   # extra roads
        add(rnd.randrange(n_nodes), rnd.randrange(n_nodes))
    return edges


def generate_parcels(n_parcels, n_nodes, seed=7):
    rnd = random.Random(seed)
    return [Parcel(i + 1, rnd.randint(1, 15), rnd.randint(1, 10),
                   rnd.randint(1, 24), rnd.randint(1, n_nodes - 1))
            for i in range(n_parcels)]


def save_dataset(name, parcels, edges):
    with open(f"data/{name}_parcels.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pid", "weight", "priority", "deadline", "dest"])
        for p in parcels:
            w.writerow([p.pid, p.weight, p.priority, p.deadline, p.dest])
    with open(f"data/{name}_graph.json", "w") as f:
        json.dump({"edges": edges}, f)


def load_dataset(name):
    with open(f"data/{name}_parcels.csv") as f:
        parcels = [Parcel(*map(int, r.values())) for r in csv.DictReader(f)]
    with open(f"data/{name}_graph.json") as f:
        edges = [tuple(e) for e in json.load(f)["edges"]]
    return parcels, edges
