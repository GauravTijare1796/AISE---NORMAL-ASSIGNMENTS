# Hill Climbing Algorithm for 8-Queens Problem

import random


# Calculate number of conflicts
def calculate_conflicts(board):
    conflicts = 0
    n = len(board)

    for i in range(n):
        for j in range(i + 1, n):

            # Same row
            if board[i] == board[j]:
                conflicts += 1

            # Same diagonal
            if abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    return conflicts


# Generate neighboring states
def get_neighbors(board):
    neighbors = []
    n = len(board)

    for col in range(n):
        for row in range(n):

            if row != board[col]:
                new_board = board.copy()
                new_board[col] = row
                neighbors.append(new_board)

    return neighbors


# Hill Climbing
def hill_climbing():

    n = 8

    # Generate random initial state
    current = [random.randint(0, n - 1) for _ in range(n)]

    while True:

        current_conflicts = calculate_conflicts(current)

        # Goal state
        if current_conflicts == 0:
            return current

        neighbors = get_neighbors(current)

        # Find best neighbor
        best = min(neighbors, key=calculate_conflicts)
        best_conflicts = calculate_conflicts(best)

        # Local maximum
        if best_conflicts >= current_conflicts:
            return None

        current = best


# Random Restart Hill Climbing
def solve_8_queens():

    attempts = 0

    while True:

        attempts += 1
        solution = hill_climbing()

        if solution is not None:
            print("Solution Found!")
            print("Attempts:", attempts)
            return solution


# Run the program
solution = solve_8_queens()

print("Board Representation:", solution)
print("Number of Conflicts:", calculate_conflicts(solution))

print("\nChess Board:")

for row in range(8):

    for col in range(8):

        if solution[col] == row:
            print("Q", end=" ")
        else:
            print(".", end=" ")

    print()