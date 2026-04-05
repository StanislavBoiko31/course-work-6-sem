from graph_utils import generate_graph, verify
from floyd_sequential import floyd_warshall_sequential

test_cases = [
    (4,   1.0),  
    (10,  0.5),  
    (50,  0.3),  
    (100, 0.7),  
]

for n, density in test_cases:
    D = generate_graph(n, density=density, seed=0)
    result = floyd_warshall_sequential(D, n)
    ok, si, sj = verify(D, result, n)
    status = "OK" if ok else f"FAIL at ({si},{sj})"
    print(f"n={n:>4}, density={density:.1f} → {status}")



from graph_utils import generate_graph, measure_time
from floyd_sequential import floyd_warshall_sequential


floyd_warshall_sequential(generate_graph(50, seed=42), 50)

sizes = [50, 100, 200, 300, 400,500, 600, 700, 800, 900, 1000]

print(f"{'n':>6} | {'Середній час (с)':>18}")
print("-" * 28)
for n in sizes:
    avg = measure_time(floyd_warshall_sequential, n, runs=20, density=0.5, seed=42)
    print(f"{n:>6} | {avg:>18.4f}")


# test_manual.py
import multiprocessing
from graph_utils import verify, INF
from floyd_sequential import floyd_warshall_sequential

n = 4

W = multiprocessing.Array('d', [
    0,   3,   INF, 7,
    3,   0,   2,   INF,
    INF, 2,   0,   1,
    7,   INF, 1,   0,
])


def print_matrix(D, title):
    print(f"\n{title}")
    print("     " + "  ".join(f"v{j}" for j in range(n)))
    for i in range(n):
        row = []
        for j in range(n):
            val = D[i * n + j]
            row.append(" ∞ " if val >= INF else f"{val:>3.0f}")
        print(f"v{i} [ {' '.join(row)} ]")


print_matrix(W, "Початкова матриця суміжності (вхідний граф):")

result = floyd_warshall_sequential(W, n)

print_matrix(result, "Матриця найкоротших відстаней (результат алгоритму):")

ok, si, sj = verify(W, result, n)
print(f"\nРезультат перевірки: {'OK — результат коректний' if ok else f'FAIL at ({si},{sj})'}")