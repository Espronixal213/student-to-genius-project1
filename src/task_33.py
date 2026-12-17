import heapq

def dijkstra_shortest_path(graph, start, goal):
    queue = [(0, start, [start])]
    visited = set()
    while queue:
        steps, current, path = heapq.heappop(queue)
        if current == goal:
            return steps, path
        if current in visited:
            continue
        visited.add(current)
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                heapq.heappush(queue, (steps + 1, neighbor, path + [neighbor]))
    return float("inf"), []

min_steps, best_path = dijkstra_shortest_path(skill_graph, "Основы Python", "Стать Гением")
print(f"🧭 Кратчайший путь к цели ({min_steps} шага):")
print(" -> ".join(best_path))
