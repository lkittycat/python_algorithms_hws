from random import Random
from statistics import median
from time import perf_counter
from algo import makeheap, makeheap_n_log_n


def main():
    rng = Random(42)
    for n in (1000, 10000, 50000):
        cases = {'случайный': [rng.randrange(n) for _ in range(n)],
                 'убывающий': list(range(n, 0, -1))}
        for name, original in cases.items():
            results = []
            for build in (makeheap_n_log_n, makeheap):
                times = []
                for _ in range(5):
                    arr = original.copy()
                    start = perf_counter()
                    build(arr)
                    times.append(perf_counter() - start)
                    assert all(arr[(i - 1) // 2] <= arr[i] for i in range(1, n))
                results.append(median(times))
            print(f'{n} | {name} | {results[0]:.6f} | {results[1]:.6f}')


if __name__ == '__main__':
    main()
