
import math

# Alpha-Beta Pruning Algorithm
def alpha_beta(depth, node, maximizing_player,
               values, alpha, beta):

    # Leaf node
    if depth == 3:
        value = values[node]
        print("Leaf Node:", value)
        return value

    if maximizing_player:
        best = -math.inf

        print("\nMAX Node:", node)

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                False,
                values,
                alpha,
                beta
            )

            best = max(best, value)
            alpha = max(alpha, best)

            print("MAX Node:", node,
                  "Alpha:", alpha,
                  "Beta:", beta)

            # Pruning condition
            if beta <= alpha:
                print("Pruned subtree at node:",
                      node * 2 + i + 1)
                break

        return best

    else:
        best = math.inf

        print("\nMIN Node:", node)

        for i in range(2):
            value = alpha_beta(
                depth + 1,
                node * 2 + i,
                True,
                values,
                alpha,
                beta
            )

            best = min(best, value)
            beta = min(beta, best)

            print("MIN Node:", node,
                  "Alpha:", alpha,
                  "Beta:", beta)

            # Pruning condition
            if beta <= alpha:
                print("Pruned subtree at node:",
                      node * 2 + i + 1)
                break

        return best


# Main Program
# Eight leaf node values
values = [3, 5, 6, 9, 1, 2, 0, -1]

print("Alpha-Beta Pruning Algorithm")
print("Leaf Values:", values)

result = alpha_beta(
    0, 0, True,
    values,
    -math.inf,
    math.inf
)

print("\nOptimal value of MAX node:", result)
