import random
import unittest
from algo import find_kth_largest, find_kth_largest_heapq


class TestKth(unittest.TestCase):
    def test_cases(self):
        rng = random.Random(42)
        cases = [[3, 2, 1, 5, 6, 4], [3, 2, 3, 1, 2, 4, 5, 5, 6],
                 [5], [5, 5, 3], [-3, 0, -3, 8], [7] * 20]
        cases += [[rng.randrange(-10, 11) for _ in range(n)] for n in range(1, 60)]
        for nums in cases:
            original = nums.copy()
            for k in range(1, len(nums) + 1):
                for find in (find_kth_largest, find_kth_largest_heapq):
                    with self.subTest(nums=nums, k=k, find=find.__name__):
                        self.assertEqual(find(nums, k), sorted(nums, reverse=True)[k - 1])
                        self.assertEqual(nums, original)

    def test_invalid_k(self):
        for find in (find_kth_largest, find_kth_largest_heapq):
            for nums, k in (([], 1), ([1], 0), ([1], 2), ([1], -1)):
                with self.subTest(find=find.__name__, nums=nums, k=k):
                    with self.assertRaises(ValueError):
                        find(nums, k)


if __name__ == '__main__':
    unittest.main()
