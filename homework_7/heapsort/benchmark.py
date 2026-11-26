from pathlib import Path
from random import Random
from statistics import median
from time import perf_counter
from algo import heapsort

import importlib.util
spec = importlib.util.spec_from_file_location("homework6_compare", Path(__file__).resolve().parents[2] / "homework_6" / "compare" / "algo.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
mergesort = module.mergesort


def main():
    rng = Random(42)
    n = 10000
    cases = {"случайный": [rng.randrange(n) for _ in range(n)],
             "возрастающий": list(range(n)),
             "убывающий": list(range(n, 0, -1)),
             "одинаковые": [7] * n}
    for name, original in cases.items():
        expected = sorted(original)
        results = []
        for sort in (heapsort, sorted, mergesort):
            times = []
            for _ in range(5):
                arr = original.copy()
                start = perf_counter()
                result = sort(arr)
                times.append(perf_counter() - start)
                assert (arr if sort is heapsort else result) == expected
            results.append(median(times))
        print(f"{name} | {results[0]:.6f} | {results[1]:.6f} | {results[2]:.6f}")


if __name__ == "__main__":
    main()
