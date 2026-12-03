"""Phase 3 - graph processing: Dijkstra + Nearest-Neighbour TSP approximation."""
import heapq


class Graph:
    def __init__(self, n_nodes, edges):
        self.n = n_nodes
        self.adj = {i: [] for i in range(n_nodes)}
        for u, v, w in edges:
            self.adj[u].append((v, w))
            self.adj[v].append((u, w))

    def dijkstra(self, src):
        """Binary-heap Dijkstra, O((V+E) log V). Returns (dist, parent)."""
        dist = {i: float("inf") for i in range(self.n)}
        parent = {src: None}
        dist[src] = 0
        pq = [(0, src)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > dist[u]:
                continue
            for v, w in self.adj[u]:
                if d + w < dist[v]:
                    dist[v] = d + w
                    parent[v] = u
                    heapq.heappush(pq, (dist[v], v))
        return dist, parent

    def dijkstra_naive(self, src):
        """Array-scan Dijkstra, O(V^2) - used only to compare with the heap version."""
        dist = {i: float("inf") for i in range(self.n)}
        dist[src] = 0
        done = set()
        for _ in range(self.n):
            u = min((x for x in dist if x not in done), key=dist.get, default=None)
            if u is None or dist[u] == float("inf"):
                break
            done.add(u)
            for v, w in self.adj[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
        return dist

    def path(self, parent, target):
        out = []
        while target is not None:
            out.append(target)
            target = parent[target]
        return out[::-1]


def nearest_neighbour_route(graph, depot, stops):
    """Greedy TSP approximation over shortest-path distances.
    Returns (ordered stops starting/ending at depot, total km, full node path)."""
    stops = set(stops) - {depot}
    cache = {}

    def sp(u):
        if u not in cache:
            cache[u] = graph.dijkstra(u)
        return cache[u]

    route, total, full, cur = [depot], 0, [depot], depot
    while stops:
        dist, _ = sp(cur)
        nxt = min(stops, key=lambda s: dist[s])
        total += dist[nxt]
        full += graph.path(sp(cur)[1], nxt)[1:]
        route.append(nxt)
        stops.remove(nxt)
        cur = nxt
    dist, parent = sp(cur)
    total += dist[depot]
    full += graph.path(parent, depot)[1:]
    route.append(depot)
    return route, total, full
