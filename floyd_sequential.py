import multiprocessing

def floyd_warshall_sequential(W, n):
    D = multiprocessing.Array('d', W, lock=False)

    for i in range(n):
        D[i * n + i] = 0

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i * n + k] + D[k * n + j] < D[i * n + j]:
                    D[i * n + j] = D[i * n + k] + D[k * n + j]

    return D




