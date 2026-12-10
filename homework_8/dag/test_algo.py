import copy
import unittest
from collections import deque

from algo import analyze_graph


class TestDirectedGraph(unittest.TestCase):
    def check(self, graph, has_cycle):
        cycle, order = analyze_graph(graph)
        vertices = set(graph)
        vertices.update(v for neighbors in graph.values() for v in neighbors)
        if has_cycle:
            self.assertEqual(order, [])
            self.assertGreaterEqual(len(cycle), 2)
            self.assertEqual(cycle[0], cycle[-1])
            self.assertEqual(len(set(cycle[:-1])), len(cycle) - 1)
            for a, b in zip(cycle, cycle[1:]):
                self.assertIn(b, graph.get(a, []))
        else:
            self.assertEqual(cycle, [])
            self.assertEqual(set(order), vertices)
            self.assertEqual(len(order), len(vertices))
            position = {v: i for i, v in enumerate(order)}
            for vertex, neighbors in graph.items():
                for neighbor in neighbors:
                    self.assertLess(position[vertex], position[neighbor])
        return cycle, order

    def test_empty(self):
        self.assertEqual(self.check({}, False), ([], []))

    def test_one_vertex(self):
        self.assertEqual(self.check({1: []}, False), ([], [1]))

    def test_isolated_vertices(self):
        self.check({1: [], 2: [], 3: []}, False)

    def test_visualization_dag(self):
        graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
        self.assertEqual(self.check(graph, False), ([], ["A", "C", "B", "D"]))

    def test_self_loop(self):
        self.assertEqual(self.check({"A": ["A"]}, True), (["A", "A"], []))

    def test_two_vertex_cycle(self):
        self.assertEqual(self.check({1: [2], 2: [1]}, True), ([1, 2, 1], []))

    def test_cycle_inside_path(self):
        graph = {"A": ["B"], "B": ["C"], "C": ["D"], "D": ["B"]}
        self.assertEqual(self.check(graph, True), (["B", "C", "D", "B"], []))

    def test_cycle_in_another_component(self):
        self.check({0: [1], 1: [], 2: [3], 3: [2]}, True)

    def test_multiple_cycles(self):
        self.check({0: [1, 2], 1: [0], 2: [2]}, True)

    def test_parallel_edges_do_not_form_a_cycle(self):
        self.check({0: [1, 1, 1], 1: []}, False)

    def test_edge_to_finished_vertex(self):
        self.check({0: [1, 2], 1: [], 2: [1]}, False)

    def test_neighbor_without_key(self):
        self.assertEqual(self.check({"A": ["B"]}, False), ([], ["A", "B"]))

    def test_mixed_vertex_types_and_none_in_cycle(self):
        self.check({None: [1, "A"], 1: [], "A": [(2, 3)]}, False)
        self.assertEqual(self.check({None: ["A"], "A": [None]}, True), ([None, "A", None], []))

    def test_long_chain_and_long_cycle(self):
        graph = {i: [i + 1] for i in range(5000)}
        self.assertEqual(self.check(graph, False)[1], list(range(5001)))
        graph[5000] = [0]
        self.assertEqual(self.check(graph, True)[0], list(range(5001)) + [0])

    def test_input_is_not_changed(self):
        for graph in ({0: [1, 1], 2: []}, {0: [1], 1: [0]}):
            original = copy.deepcopy(graph)
            first = analyze_graph(graph)
            self.assertEqual(graph, original)
            self.assertEqual(analyze_graph(graph), first)

    def test_all_directed_graphs_on_three_vertices(self):
        edges = [(i, j) for i in range(3) for j in range(3)]
        for mask in range(1 << len(edges)):
            graph = {0: [], 1: [], 2: []}
            indegree = [0] * 3
            for bit, (a, b) in enumerate(edges):
                if mask & (1 << bit):
                    graph[a].append(b)
                    indegree[b] += 1
            queue = deque(i for i in range(3) if indegree[i] == 0)
            removed = 0
            while queue:
                vertex = queue.popleft()
                removed += 1
                for neighbor in graph[vertex]:
                    indegree[neighbor] -= 1
                    if indegree[neighbor] == 0:
                        queue.append(neighbor)
            with self.subTest(mask=mask):
                self.check(graph, removed != 3)


if __name__ == "__main__":
    unittest.main()
