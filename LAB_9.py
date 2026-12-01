
import re

# Parse predicates such as Parent(John, Mary)
def parse(literal):
    match = re.match(r'(~?)(\w+)\((.*)\)', literal.strip())

    if not match:
        raise ValueError("Invalid literal: " + literal)

    negation = match.group(1)
    predicate = match.group(2)
    args = [x.strip() for x in match.group(3).split(',')]

    return negation, predicate, args


# Check whether a term is a variable
def is_variable(term):
    return term.startswith('?') or term[0].islower()


# Apply substitutions
def substitute(term, theta):
    while term in theta:
        term = theta[term]
    return term


# Unification
def unify(x, y, theta):
    x = substitute(x, theta)
    y = substitute(y, theta)

    if x == y:
        return theta

    if is_variable(x):
        theta[x] = y
        return theta

    if is_variable(y):
        theta[y] = x
        return theta

    return None


# Unify two literals
def unify_literals(lit1, lit2, theta):
    neg1, pred1, args1 = parse(lit1)
    neg2, pred2, args2 = parse(lit2)

    if pred1 != pred2 or neg1 == neg2:
        return None

    if len(args1) != len(args2):
        return None

    for x, y in zip(args1, args2):
        theta = unify(x, y, theta)

        if theta is None:
            return None

    return theta


# Apply substitutions to a literal
def apply_substitution(literal, theta):
    neg, pred, args = parse(literal)

    args = [substitute(arg, theta) for arg in args]

    return neg + pred + "(" + ", ".join(args) + ")"


# Resolve two clauses
def resolve(c1, c2):
    resolvents = []

    for i, lit1 in enumerate(c1):
        for j, lit2 in enumerate(c2):

            theta = unify_literals(lit1, lit2, {})

            if theta is not None:
                new_clause = []

                for k, lit in enumerate(c1):
                    if k != i:
                        new_clause.append(
                            apply_substitution(lit, theta)
                        )

                for k, lit in enumerate(c2):
                    if k != j:
                        new_clause.append(
                            apply_substitution(lit, theta)
                        )

                new_clause = list(dict.fromkeys(new_clause))
                resolvents.append(new_clause)

    return resolvents


# Resolution algorithm
def resolution(KB):
    clauses = list(KB)

    print("\nInitial Clauses:")
    for clause in clauses:
        print(clause)

    while True:
        new_clauses = []

        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):

                resolvents = resolve(clauses[i], clauses[j])

                for clause in resolvents:

                    if len(clause) == 0:
                        print("\nDerived empty clause: {}")
                        return True

                    if clause not in clauses and clause not in new_clauses:
                        print("New Clause:", clause)
                        new_clauses.append(clause)

        if not new_clauses:
            return False

        clauses.extend(new_clauses)


# Main program
# Example:
# All humans are mortal.
# Socrates is a human.
# Prove Socrates is mortal.

KB = [
    ["~Human(x)", "Mortal(x)"],
    ["Human(Socrates)"]
]

# Negated query: ~Mortal(Socrates)
KB.append(["~Mortal(Socrates)"])

print("FOL Resolution")

if resolution(KB):
    print("\nResult: Query is PROVED.")
else:
    print("\nResult: Query could not be proved.")
