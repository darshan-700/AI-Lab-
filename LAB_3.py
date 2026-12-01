
import heapq

# Initial state and goal state
initial = (1, 2, 3,
           4, 0, 6,
           7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Heuristic 1: Misplaced Tiles
def misplaced_tiles(state):
    count = 0

    for i in range(9):
        if state[i] != 0 and state[i] != goal[i]:
            count += 1

    return count


# Heuristic 2: Manhattan Distance
def manhattan_distance(state):
    distance = 0

    for i in range(9):
        tile = state[i]

        if tile != 0:
            current_row = i // 3
            current_col = i % 3

            goal_pos = goal.index(tile)
            goal_row = goal_pos // 3
            goal_col = goal_pos % 3

            distance += abs(current_row - goal_row)
            distance += abs(current_col - goal_col)

    return distance


# Generate neighboring states
def get_neighbors(state):
    neighbors = []

    zero = state.index(0)
    row = zero // 3
    col = zero % 3

    moves = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    for dr, dc in moves:
        new_row = row + dr
        new_col = col + dc

        if 0 <= new_row < 3 and 0 <= new_col < 3:
            new_pos = new_row * 3 + new_col

            new_state = list(state)

            new_state[zero], new_state[new_pos] = (
                new_state[new_pos], new_state[zero]
            )

            neighbors.append(tuple(new_state))

    return neighbors


# A* Search Algorithm
def astar(start, heuristic):
    pq = []

    heapq.heappush(pq, (heuristic(start), 0, start))

    parent = {}
    g_score = {start: 0}

    while pq:
        f, g, current = heapq.heappop(pq)

        if g != g_score.get(current):
            continue

        if current == goal:
            path = []

            while current in parent:
                path.append(current)
                current = parent[current]

            path.append(start)
            path.reverse()

            return path

        for neighbor in get_neighbors(current):
            new_g = g + 1

            if new_g < g_score.get(neighbor, float('inf')):
                g_score[neighbor] = new_g
                parent[neighbor] = current

                h = heuristic(neighbor)
                new_f = new_g + h

                heapq.heappush(
                    pq, (new_f, new_g, neighbor)
                )

    return None


# Display puzzle
def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


# Run both A* algorithms
def run_astar(name, heuristic):

    print("\nA* SEARCH USING", name)
    print("--------------------------------")

    print("Initial State:")
    display(initial)

    print("Goal State:")
    display(goal)

    solution = astar(initial, heuristic)

    if solution:
        print("Solution Found!")
        print("Total Moves:", len(solution) - 1)

        for step, state in enumerate(solution):
            print("Step", step)
            display(state)

    else:
        print("No solution found.")


# Main program
run_astar("MISPLACED TILES", misplaced_tiles)

run_astar("MANHATTAN DISTANCE", manhattan_distance)
