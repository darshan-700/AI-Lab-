
import itertools
import ast

# Knowledge Base
KB = [
    "implies(P, Q)",
    "P"
]

# Query
query = "Q"


# Evaluate logical expression safely
def evaluate(expression, model):

    tree = ast.parse(expression, mode="eval")

    def check(node):

        if isinstance(node, ast.Expression):
            return check(node.body)

        elif isinstance(node, ast.Name):
            return model[node.id]

        elif isinstance(node, ast.Constant):
            return node.value

        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Not):
                return not check(node.operand)

        elif isinstance(node, ast.BoolOp):
            values = [check(x) for x in node.values]

            if isinstance(node.op, ast.And):
                return all(values)

            if isinstance(node.op, ast.Or):
                return any(values)

        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id == "implies":
                    a = check(node.args[0])
                    b = check(node.args[1])
                    return (not a) or b

        raise ValueError("Invalid logical expression")

    return check(tree)


# Truth Table Enumeration
def truth_table_entails(KB, query):

    symbols = set()

    for expression in KB + [query]:
        tree = ast.parse(expression, mode="eval")

        for node in ast.walk(tree):
            if isinstance(node, ast.Name):
                if node.id != "implies":
                    symbols.add(node.id)

    symbols = sorted(symbols)

    print("\nPropositions:", symbols)

    print("\nTRUTH TABLE")
    print("-" * 60)

    print(*symbols, "KB", "Query", sep="\t")
    print("-" * 60)

    entails = True

    for values in itertools.product([True, False],
                                    repeat=len(symbols)):

        model = dict(zip(symbols, values))

        kb_true = all(evaluate(expr, model) for expr in KB)
        query_true = evaluate(query, model)

        for symbol in symbols:
            print(model[symbol], end="\t")

        print(kb_true, "\t", query_true)

        if kb_true and not query_true:
            entails = False

    print("-" * 60)

    if entails:
        print("KB ENTAILS THE QUERY")
    else:
        print("KB DOES NOT ENTAIL THE QUERY")


# Main Program
print("PROPOSITIONAL LOGIC - TRUTH TABLE ENUMERATION")

truth_table_entails(KB, query)
