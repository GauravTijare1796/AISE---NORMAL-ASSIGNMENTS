#Greedy Best-First Search

import heapq

# Graph with edge costs
graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 1)],
    'C': [('D', 3)],
    'D': []
}

# Heuristic values
heuristic = {
    'A': 3,
    'B': 1,
    'C': 3,
    'D': 0
}


def greedy_best_first_search(graph, heuristic, start, goal):

    # Priority queue: (heuristic, node, path)
    queue = [(heuristic[start], start, [start])]

    visited = set()

    while queue:

        h, node, path = heapq.heappop(queue)

        if node in visited:
            continue

        visited.add(node)

        if node == goal:
            return path

        for neighbour, cost in graph[node]:
            if neighbour not in visited:
                heapq.heappush(
                    queue,
                    (heuristic[neighbour], neighbour, path + [neighbour])
                )

    return None


start = 'A'
goal = 'D'

path = greedy_best_first_search(
    graph, heuristic, start, goal
)

print("Greedy Best-First Search")
print("Start Node :", start)
print("Goal Node  :", goal)
print("Path       :", " -> ".join(path))