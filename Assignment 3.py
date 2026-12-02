import heapq

# Graph with edge costs
graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('D', 5), ('C', 1)],
    'C': [('D', 3)],
    'D': []
}


def uniform_cost_search(graph, start, goal):

    # Priority queue: (cost, node, path)
    priority_queue = [(0, start, [start])]

    visited = set()

    while priority_queue:

        # Get the node with the lowest cost
        cost, node, path = heapq.heappop(priority_queue)

        if node in visited:
            continue

        visited.add(node)

        # Check if goal is reached
        if node == goal:
            return path, cost

        # Add neighboring nodes
        for neighbour, edge_cost in graph[node]:
            if neighbour not in visited:
                total_cost = cost + edge_cost
                heapq.heappush(
                    priority_queue,
                    (total_cost, neighbour, path + [neighbour])
                )

    return None, float('inf')


# Starting and goal nodes
start = 'A'
goal = 'D'

path, cost = uniform_cost_search(graph, start, goal)

print("Uniform Cost Search")
print("Start Node :", start)
print("Goal Node  :", goal)
print("Least-Cost Path :", " -> ".join(path))
print("Total Cost :", cost)