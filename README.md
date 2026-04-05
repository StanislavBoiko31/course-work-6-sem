# Floyd-Warshall: Sequential vs Parallel (Python)

Implementation and performance comparison of sequential and parallel 
Floyd-Warshall algorithm using Python `multiprocessing`.

## Files

- **floyd_sequential.py** — sequential implementation of Floyd-Warshall algorithm
- **floyd_parallel.py** — parallel implementation using `multiprocessing.Process`, 
  `multiprocessing.Array` and `multiprocessing.Barrier`
- **graph_utils.py** — shared utilities: random graph generation (`generate_graph`), 
  correctness verification (`verify`), execution time measurement (`measure_time`)
- **test_sequential.py** — correctness tests for the sequential algorithm, 
  including manual trace on a 4-vertex graph
- **test_parallel_correctness.py** — correctness tests for the parallel algorithm, 
  comparing results with Dijkstra's algorithm on graphs up to n=750
- **benchmark_comparison.py** — performance benchmark: measures execution time 
  for both algorithms across different graph sizes (n) and process counts (p)
- **plot_time.py** — generates execution time chart for all algorithm variants
