
import random
import math

N = 8


# Calculate cost (number of attacking queen pairs)
def calculate_cost(board):
    cost = 0

    for i in range(N):
        for j in range(i + 1, N):

            # Same row
            if board[i] == board[j]:
                cost += 1

            # Same diagonal
            elif abs(board[i] - board[j]) == abs(i - j):
                cost += 1

    return cost


# Generate a neighboring state
def get_neighbor(board):
    new_board = board.copy()

    col = random.randint(0, N - 1)
    new_row = random.randint(0, N - 1)

    while new_row == new_board[col]:
        new_row = random.randint(0, N - 1)

    new_board[col] = new_row

    return new_board


# Display chessboard
def display_board(board):
    for row in range(N):
        for col in range(N):
            if board[col] == row:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()


# Simulated Annealing Algorithm
def simulated_annealing():

    temperature = 100
    cooling_rate = 0.99
    minimum_temperature = 0.001

    # Random initial state
    current = [random.randint(0, N - 1) for _ in range(N)]

    current_cost = calculate_cost(current)

    iteration = 0

    while temperature > minimum_temperature:

        # Check goal state
        if current_cost == 0:
            return current, iteration

        # Generate neighboring state
        neighbor = get_neighbor(current)

        neighbor_cost = calculate_cost(neighbor)

        # Calculate cost difference
        delta = neighbor_cost - current_cost

        # Accept better state
        if delta < 0:
            current = neighbor
            current_cost = neighbor_cost

        # Accept worse state with probability
        else:
            probability = math.exp(-delta / temperature)

            if random.random() < probability:
                current = neighbor
                current_cost = neighbor_cost

        # Reduce temperature
        temperature *= cooling_rate

        iteration += 1

    if current_cost == 0:
        return current, iteration

    return None, iteration


# Main program
print("SIMULATED ANNEALING - 8 QUEENS PROBLEM")

solution = None
total_iterations = 0

# Restart if solution is not found
for restart in range(1000):

    solution, iterations = simulated_annealing()

    total_iterations += iterations

    if solution is not None:
        print("\nSolution Found!")
        print("Restart:", restart + 1)
        print("Total Iterations:", total_iterations)

        print("\nFinal Board:")
        display_board(solution)

        print("\nFinal Configuration:", solution)
        print("Final Cost:", calculate_cost(solution))
        break

if solution is None:
    print("\nSolution not found. Try running again.")
