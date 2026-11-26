import random
import unittest
from algo import makeheap, makeheap_n_log_n


class TestMakeHeap(unittest.TestCase):
    def test_cases(self):
        rng = random.Random(42)
        cases = [[], [1], [2, 1], [1, 2, 3, 4], [5, 4, 3, 2, 1],
                 [0, -1, 3, -1, 0], [7] * 50]
        cases += [[rng.randrange(-20, 21) for _ in range(n)] for n in range(100)]
        for original in cases:
            for build in (makeheap, makeheap_n_log_n):
                with self.subTest(build=build.__name__, original=original):
                    arr = original.copy()
                    self.assertIsNone(build(arr))
                    self.assertEqual(sorted(arr), sorted(original))
                    for i in range(1, len(arr)):
                        self.assertLessEqual(arr[(i - 1) // 2], arr[i])


if __name__ == '__main__':
    unittest.main()
