import copy
import random
import unittest
from math import inf

from algo import dijkstra


class TestDijkstra(unittest.TestCase):
    def test_one_vertex(self):
        self.assertEqual(dijkstra({"A": []}, "A"), {"A": 0})

    def test_visualization_example(self):
        graph = {
            "A": [("B", 4), ("C", 1)], "B": [("D", 1)],
            "C": [("B", 2), ("D", 5)], "D": [], "E": [],
        }
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "B": 3, "C": 1, "D": 4, "E": inf})

    def test_unreachable_vertices(self):
        graph = {0: [], 1: [(2, 3)], 2: []}
        self.assertEqual(dijkstra(graph, 0), {0: 0, 1: inf, 2: inf})

    def test_neighbor_without_key_and_edge_direction(self):
        graph = {"A": [("B", 2)]}
        self.assertEqual(dijkstra(graph, "A"), {"A": 0, "B": 2})
        self.assertEqual(dijkstra(graph, "B"), {"A": inf, "B": 0})

    def test_undirected_graph(self):
        graph = {0: [(1, 2), (2, 8)], 1: [(0, 2), (2, 3)], 2: [(0, 8), (1, 3)]}
        self.assertEqual(dijkstra(graph, 2), {0: 5, 1: 3, 2: 0})

    def test_zero_weight_cycle_and_self_loops(self):
        graph = {0: [(0, 0), (1, 0)], 1: [(0, 0), (1, 3), (2, 2)], 2: []}
        self.assertEqual(dijkstra(graph, 0), {0: 0, 1: 0, 2: 2})

    def test_parallel_edges(self):
        self.assertEqual(dijkstra({0: [(1, 10), (1, 2), (1, 2)]}, 0), {0: 0, 1: 2})

    def test_outdated_heap_entry(self):
        graph = {0: [(1, 10), (2, 1)], 2: [(1, 1)], 1: [(3, 1)]}
        self.assertEqual(dijkstra(graph, 0), {0: 0, 1: 2, 2: 1, 3: 3})

    def test_equal_distances_and_mixed_vertex_types(self):
        graph = {None: [(1, 1), ("A", 1), ((2, 3), 1)], 1: [], "A": []}
        self.assertEqual(dijkstra(graph, None), {None: 0, 1: 1, "A": 1, (2, 3): 1})

    def test_fractional_weights(self):
        graph = {0: [(1, 0.5), (2, 2.0)], 1: [(2, 0.25)]}
        self.assertEqual(dijkstra(graph, 0), {0: 0, 1: 0.5, 2: 0.75})

    def test_large_integer_weights(self):
        weight = 10 ** 400
        self.assertEqual(dijkstra({0: [(1, weight)], 1: [(2, weight)]}, 0),
                         {0: 0, 1: weight, 2: 2 * weight})

    def test_missing_start_and_empty_graph(self):
        for graph in ({}, {0: []}):
            with self.subTest(graph=graph):
                with self.assertRaises(ValueError):
                    dijkstra(graph, "missing")

    def test_invalid_weights_including_unreachable_edges(self):
        for weight in (-1, -0.5, inf, -inf, float("nan")):
            with self.subTest(weight=weight):
                with self.assertRaises(ValueError):
                    dijkstra({0: [], 1: [(2, weight)]}, 0)

    def test_input_is_not_changed(self):
        graph = {0: [(1, 2), (1, 1)], 2: []}
        original = copy.deepcopy(graph)
        self.assertEqual(dijkstra(graph, 0), {0: 0, 1: 1, 2: inf})
        self.assertEqual(graph, original)

    def test_long_chain(self):
        graph = {i: [(i + 1, 1)] for i in range(5000)}
        self.assertEqual(dijkstra(graph, 0), {i: i for i in range(5001)})

    def test_random_graphs_against_bellman_ford(self):
        rng = random.Random(42)
        for size in range(1, 11):
            for _ in range(10):
                graph = {i: [] for i in range(size)}
                for i in range(size):
                    for j in range(size):
                        if rng.random() < 0.2:
                            graph[i].append((j, rng.randrange(10)))
                start = rng.randrange(size)
                expected = {i: inf for i in range(size)}
                expected[start] = 0
                for _ in range(size - 1):
                    for vertex, edges in graph.items():
                        for neighbor, weight in edges:
                            expected[neighbor] = min(expected[neighbor], expected[vertex] + weight)
                with self.subTest(size=size, start=start):
                    self.assertEqual(dijkstra(graph, start), expected)


if __name__ == "__main__":
    unittest.main()
