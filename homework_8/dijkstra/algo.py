from heapq import heappop, heappush
from itertools import count
from math import inf


def dijkstra(graph, start):
    """Вернуть расстояния от start; ребро задается парой (сосед, вес)."""
    distances = {vertex: inf for vertex in graph}
    for neighbors in graph.values():
        for neighbor, weight in neighbors:
            if weight < 0 or weight != weight or weight == inf:
                raise ValueError("Вес ребра должен быть конечным и неотрицательным")
            distances.setdefault(neighbor, inf)
    if start not in distances:
        raise ValueError("Начальная вершина отсутствует в графе")

    distances[start] = 0
    counter = count()
    heap = [(0, next(counter), start)]
    while heap:
        distance, _, vertex = heappop(heap)
        if distance != distances[vertex]:
            continue
        for neighbor, weight in graph.get(vertex, []):
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heappush(heap, (candidate, next(counter), neighbor))

    return distances


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 1)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": [], "E": [],
    }
    print(dijkstra(graph, "A"))
