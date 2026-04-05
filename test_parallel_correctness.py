import multiprocessing
from graph_utils import generate_graph, verify, INF
from floyd_sequential import floyd_warshall_sequential
from floyd_parallel import floyd_warshall_parallel

test_cases = [
    (4,   1.0),  
    (10,  0.5),  
    (50,  0.3),  
    (75, 0.7),  
    (100, 0.5),  
    (200,   1.0),  
    (300,  0.5),  
    (500,  0.3),  
    (750, 0.7),   
]

if __name__ == '__main__':
    for n, density in test_cases:
        W = generate_graph(n, density=density, seed=42)
        result_seq = floyd_warshall_sequential(W, n)
        result_par = floyd_warshall_parallel(W, n)
        ok, si, sj = verify(result_seq, result_par, n)
        status = "OK" if ok else f"FAIL at ({si},{sj})"
        print(f"n={n:>4}, density={density:.1f} → {status}")