import multiprocessing


def worker(D, n, start, end, barrier):
    for k in range(n):
        for i in range(start, end):
            for j in range(n):
                if D[i * n + k] + D[k * n + j] < D[i * n + j]:
                    D[i * n + j] = D[i * n + k] + D[k * n + j]
        barrier.wait()


def floyd_warshall_parallel(W, n, p = multiprocessing.cpu_count()):
    D = multiprocessing.Array('d', W, lock=False)

    for i in range(n):
        D[i * n + i] = 0

    barrier = multiprocessing.Barrier(p)

    processes = []
    for t in range(p):
        start = t * (n // p) + min(t, n % p)
        end = start + (n // p) + (1 if t < n % p else 0)
        proc = multiprocessing.Process(target=worker, args=(D, n, start, end, barrier))
        processes.append(proc)

    for proc in processes:
        proc.start()

    for proc in processes:
        proc.join()

    return D
