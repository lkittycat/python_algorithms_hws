import copy
import random
import unittest

from algo import connected_components


class TestConnectedComponents(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(connected_components({}), [])

    def test_one_vertex(self):
        self.assertEqual(connected_components({1: []}), [[1]])

    def test_isolated_vertices(self):
        self.assertEqual(connected_components({1: [], 2: [], 3: []}), [[1], [2], [3]])

    def test_visualization_example(self):
        graph = {1: [2, 3], 2: [1, 4], 3: [1], 4: [2], 5: [6], 6: [5], 7: []}
        self.assertEqual(connected_components(graph), [[1, 2, 3, 4], [5, 6], [7]])

    def test_cycle(self):
        self.assertEqual(connected_components({1: [2, 3], 2: [1, 3], 3: [1, 2]}), [[1, 2, 3]])

    def test_self_loops_and_parallel_edges(self):
        graph = {1: [1, 1, 2, 2], 2: [1, 1, 2], 3: [3]}
        self.assertEqual(connected_components(graph), [[1, 2], [3]])

    def test_neighbor_without_key(self):
        self.assertEqual(connected_components({1: [2]}), [[1, 2]])

    def test_edge_listed_in_one_direction(self):
        self.assertEqual(connected_components({1: [], 2: [1]}), [[1, 2]])

    def test_mixed_vertex_types(self):
        graph = {None: [1, "A"], 1: [None], "A": [(2, 3)], "alone": []}
        self.assertEqual(connected_components(graph), [[None, 1, "A", (2, 3)], ["alone"]])

    def test_long_chain(self):
        graph = {i: [i + 1] for i in range(5000)}
        self.assertEqual(connected_components(graph), [list(range(5001))])

    def test_input_is_not_changed(self):
        graph = {1: [], 2: [1, 3, 3], 4: [4]}
        original = copy.deepcopy(graph)
        first = connected_components(graph)
        first[0].append(99)
        self.assertEqual(graph, original)
        self.assertEqual(connected_components(graph), [[1, 2, 3], [4]])

    def test_random_graphs_against_reachability(self):
        rng = random.Random(42)
        for size in range(1, 11):
            for _ in range(10):
                graph = {i: [] for i in range(size)}
                reachable = [[i == j for j in range(size)] for i in range(size)]
                for i in range(size):
                    for j in range(size):
                        if rng.random() < 0.15:
                            graph[i].append(j)
                            reachable[i][j] = reachable[j][i] = True
                for k in range(size):
                    for i in range(size):
                        for j in range(size):
                            reachable[i][j] |= reachable[i][k] and reachable[k][j]
                result = connected_components(graph)
                flat = [vertex for component in result for vertex in component]
                self.assertCountEqual(flat, range(size))
                component_id = {v: i for i, component in enumerate(result) for v in component}
                for i in range(size):
                    for j in range(size):
                        self.assertEqual(component_id[i] == component_id[j], reachable[i][j])


if __name__ == "__main__":
    unittest.main()
