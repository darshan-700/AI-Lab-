
import random

N = 4


# Calculate cost (number of attacking queen pairs)
def calculate_cost(board):
    cost = 0

    for i in range(N):
        for j in range(i + 1, N):
            if board[i] == board[j]:
                cost += 1

            elif abs(board[i] - board[j]) == abs(i - j):
                cost += 1

    return cost


# Generate all neighboring states
def get_neighbors(board):
    neighbors = []

    for col in range(N):
        for row in range(N):
            if row != board[col]:
                new_board = board.copy()
                new_board[col] = row
                neighbors.append(new_board)

    return neighbors


# Display chessboard
def display_board(board):
    for row in range(N):
        for col in range(N):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# Hill Climbing Algorithm
def hill_climbing():

    restart = 0

    while True:

        # Initial configuration
        if restart == 0:
            current = [0, 0, 0, 0]
        else:
            current = [random.randint(0, N - 1) for _ in range(N)]

        print("\nRestart:", restart)
        print("Initial State:", current)

        while True:

            current_cost = calculate_cost(current)

            print("\nCurrent State:", current)
            print("Current Cost:", current_cost)

            if current_cost == 0:
                print("\nGoal State Found!")
                display_board(current)
                print("Final Cost:", current_cost)
                return current

            neighbors = get_neighbors(current)

            best_cost = float('inf')
            best_neighbors = []

            print("\nNeighbor Costs:")

            for neighbor in neighbors:
                cost = calculate_cost(neighbor)

                print(neighbor, "-> Cost:", cost)

                if cost < best_cost:
                    best_cost = cost
                    best_neighbors = [neighbor]

                elif cost == best_cost:
                    best_neighbors.append(neighbor)

            # Select the best neighbor
            if best_cost >= current_cost:
                print("\nLocal Minimum Reached!")
                print("Restarting...")
                break

            current = random.choice(best_neighbors)

            print("\nSelected Neighbor:", current)
            print("Selected Cost:", best_cost)

        restart += 1


# Main program
print("HILL CLIMBING - 4 QUEENS PROBLEM")

solution = hill_climbing()

print("\nFinal Solution:", solution)
