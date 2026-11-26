import random
import unittest
from algo import heapsort


class TestHeapSort(unittest.TestCase):
    def test_cases(self):
        rng = random.Random(42)
        cases = [[], [1], [2, 1], [1, 2, 3], [5, 4, 3, 2, 1],
                 [0, -1, 3, -1, 0], [7] * 100]
        cases += [[rng.randrange(-30, 31) for _ in range(n)] for n in range(150)]
        for original in cases:
            with self.subTest(original=original):
                arr = original.copy()
                reference = arr
                self.assertIsNone(heapsort(arr))
                self.assertIs(arr, reference)
                self.assertEqual(arr, sorted(original))


if __name__ == '__main__':
    unittest.main()
