import multiprocessing
from graph_utils import generate_graph, measure_time, INF
from floyd_sequential import floyd_warshall_sequential
from floyd_parallel import floyd_warshall_parallel

SIZES = [100, 200, 300, 400, 500, 600, 700, 800]
PROCESS_COUNTS = [2, 4, 8, 12, 16, 20, 25]
RUNS = 20


def make_parallel(p):
    """Повертає функцію паралельного алгоритму з фіксованою кількістю процесів p."""
    def func(W, n):
        return floyd_warshall_parallel(W, n, p=p)
    return func


if __name__ == '__main__':
    floyd_warshall_sequential(generate_graph(50, seed=42), 50)
    floyd_warshall_parallel(generate_graph(50, seed=42), 50)

    for n in SIZES:
        print(f"\nn = {n}")
        print("-" * 45)

        par_times = {}
        for p in PROCESS_COUNTS:
            par_time = measure_time(make_parallel(p), n, runs=RUNS, seed=42)
            par_times[p] = par_time
            print(f"  Parallel: processes = {p:>2},  time = {par_time:.4f} s")

        seq_time = measure_time(floyd_warshall_sequential, n, runs=RUNS, seed=42)
        print(f"  Sequential:               time = {seq_time:.4f} s")

        print()
        for p in PROCESS_COUNTS:
            speedup = seq_time / par_times[p]
            print(f"  Speedup:  processes = {p:>2},  speedup = {speedup:.2f}x")