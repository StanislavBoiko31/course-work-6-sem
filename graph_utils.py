import random
import time
import multiprocessing

INF = 1e18


def generate_graph(n, density=0.5, max_weight=100, seed=None):
    """
    n          – кількість вершин
    density    – ймовірність існування ребра між двома вершинами
    max_weight – максимальна вага ребра
    Повертає multiprocessing.Array('d') розміром n*n (row-major)
    """
    if seed is not None:
        random.seed(seed)

    D = multiprocessing.Array('d', [INF] * (n * n))

    for i in range(n):
        D[i * n + i] = 0
        for j in range(i + 1, n):
            if random.random() < density:
                weight = random.randint(1, max_weight)
                D[i * n + j] = weight
                D[j * n + i] = weight

    return D


def verify(original, result, n):
    def dijkstra(D, source):
        dist = [INF] * n
        dist[source] = 0
        visited = [False] * n
        for _ in range(n):
            u = min((dist[v], v) for v in range(n) if not visited[v])[1]
            visited[u] = True
            for v in range(n):
                w = D[u * n + v]
                if not visited[v] and w < INF and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
        return dist

    for source in range(n):
        expected = dijkstra(original, source)
        for j in range(n):
            fw = result[source * n + j]
            dj = expected[j]
            if abs(fw - dj) > 1e-9:
                return False, source, j
    return True, -1, -1


def measure_time(func, n, runs=20, density=0.5, seed=42):

    W = generate_graph(n, density=density, seed=seed)
    times = []

    for _ in range(runs):
        start = time.perf_counter()
        func(W, n)
        end = time.perf_counter()
        times.append(end - start)

    return sum(times) / len(times)