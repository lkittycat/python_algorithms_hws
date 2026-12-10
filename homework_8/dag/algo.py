def analyze_graph(graph):
    """Вернуть (цикл, порядок); при цикле порядок пуст, иначе пуст цикл."""
    adjacency = {vertex: list(neighbors) for vertex, neighbors in graph.items()}
    for neighbors in graph.values():
        for neighbor in neighbors:
            adjacency.setdefault(neighbor, [])

    color = {vertex: 0 for vertex in adjacency}
    order = []
    path = []
    position = {}

    for start in adjacency:
        if color[start] != 0:
            continue
        color[start] = 1
        position[start] = len(path)
        path.append(start)
        stack = [(start, iter(adjacency[start]))]

        while stack:
            vertex, neighbors = stack[-1]
            try:
                neighbor = next(neighbors)
            except StopIteration:
                stack.pop()
                path.pop()
                del position[vertex]
                color[vertex] = 2
                order.append(vertex)
                continue

            if color[neighbor] == 1:
                cycle = path[position[neighbor]:] + [neighbor]
                return cycle, []
            if color[neighbor] == 0:
                color[neighbor] = 1
                position[neighbor] = len(path)
                path.append(neighbor)
                stack.append((neighbor, iter(adjacency[neighbor])))

    order.reverse()
    return [], order


if __name__ == "__main__":
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
    cycle, order = analyze_graph(graph)
    if cycle:
        print("Цикл:", cycle)
    else:
        print("Топологический порядок:", order)
