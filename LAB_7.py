
import re

# Check whether a term is a variable
def is_variable(term):
    return isinstance(term, str) and term[0].islower()


# Parse First Order Logic expression
def parse(expression):
    tokens = re.findall(r'[A-Za-z_]\w*|[(),]', expression)
    pos = 0

    def parse_term():
        nonlocal pos

        name = tokens[pos]
        pos += 1

        if pos < len(tokens) and tokens[pos] == '(':
            pos += 1
            args = []

            while True:
                args.append(parse_term())

                if tokens[pos] == ')':
                    pos += 1
                    break

                pos += 1

            return (name, tuple(args))

        return name

    return parse_term()


# Apply substitution to a term
def substitute(term, subs):
    if is_variable(term) and term in subs:
        return substitute(subs[term], subs)

    if isinstance(term, tuple):
        return (
            term[0],
            tuple(substitute(arg, subs) for arg in term[1])
        )

    return term


# Occurs check
def occurs(variable, term, subs):
    term = substitute(term, subs)

    if variable == term:
        return True

    if isinstance(term, tuple):
        return any(occurs(variable, arg, subs)
                   for arg in term[1])

    return False


# Unification algorithm
def unify(x, y, subs=None):

    if subs is None:
        subs = {}

    x = substitute(x, subs)
    y = substitute(y, subs)

    if x == y:
        return subs

    if is_variable(x):
        if occurs(x, y, subs):
            return None

        subs[x] = y
        return subs

    if is_variable(y):
        if occurs(y, x, subs):
            return None

        subs[y] = x
        return subs

    if isinstance(x, tuple) and isinstance(y, tuple):

        if x[0] != y[0] or len(x[1]) != len(y[1]):
            return None

        for a, b in zip(x[1], y[1]):
            subs = unify(a, b, subs)

            if subs is None:
                return None

        return subs

    return None


# Display term
def display(term):
    if isinstance(term, tuple):
        return term[0] + "(" + ", ".join(
            display(arg) for arg in term[1]
        ) + ")"

    return term


# Main program
print("FIRST ORDER LOGIC - UNIFICATION")

expr1 = input("Enter first expression: ")
expr2 = input("Enter second expression: ")

term1 = parse(expr1)
term2 = parse(expr2)

result = unify(term1, term2)

if result is not None:
    print("\nUnification Successful!")
    print("Most General Unifier (MGU):")

    for variable, value in result.items():
        print(variable, "=", display(substitute(value, result)))

else:
    print("\nUnification Failed!")
    print("No valid substitution exists.")
