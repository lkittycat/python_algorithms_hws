from collections import deque


def connected_components(graph):
    """Вернуть компоненты связности неориентированного графа."""
    adjacency = {vertex: [] for vertex in graph}
    for vertex, neighbors in graph.items():
        for neighbor in neighbors:
            adjacency.setdefault(neighbor, [])
            adjacency[vertex].append(neighbor)
            adjacency[neighbor].append(vertex)

    visited = set()
    components = []
    for start in adjacency:
        if start in visited:
            continue
        visited.add(start)
        queue = deque([start])
        component = []
        while queue:
            vertex = queue.popleft()
            component.append(vertex)
            for neighbor in adjacency[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        components.append(component)

    return components


if __name__ == "__main__":
    graph = {
        1: [2, 3], 2: [1, 4], 3: [1], 4: [2],
        5: [6], 6: [5], 7: [],
    }
    for component in connected_components(graph):
        print(component)
