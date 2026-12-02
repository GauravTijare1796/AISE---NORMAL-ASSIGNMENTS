#A* Search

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


def a_star_search(graph, heuristic, start, goal):

    # Priority queue: (f, g, node, path)
    queue = [(heuristic[start], 0, start, [start])]

    best_cost = {start: 0}

    while queue:

        f, g, node, path = heapq.heappop(queue)

        if node == goal:
            return path, g

        for neighbour, edge_cost in graph[node]:

            new_cost = g + edge_cost

            if neighbour not in best_cost or new_cost < best_cost[neighbour]:

                best_cost[neighbour] = new_cost

                f_value = new_cost + heuristic[neighbour]

                heapq.heappush(
                    queue,
                    (
                        f_value,
                        new_cost,
                        neighbour,
                        path + [neighbour]
                    )
                )

    return None, float('inf')


start = 'A'
goal = 'D'

path, cost = a_star_search(
    graph, heuristic, start, goal
)

print("A* Search")
print("Start Node :", start)
print("Goal Node  :", goal)
print("Shortest Path :", " -> ".join(path))
print("Total Cost :", cost)