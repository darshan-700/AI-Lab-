
import re

# Parse an atomic sentence such as Parent(John, Mary)
def parse(sentence):
    match = re.match(r'(\w+)\((.*)\)', sentence.strip())

    if not match:
        raise ValueError("Invalid sentence: " + sentence)

    predicate = match.group(1)
    args = match.group(2).split(',')

    return predicate, [arg.strip() for arg in args]


# Check whether a term is a variable
def is_variable(term):
    return term.startswith('?') or term[0].islower()


# Apply substitutions to a term
def substitute(term, theta):
    while term in theta:
        term = theta[term]
    return term


# Unification algorithm
def unify_terms(x, y, theta):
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


def unify(sentence1, sentence2, theta=None):
    if theta is None:
        theta = {}

    pred1, args1 = parse(sentence1)
    pred2, args2 = parse(sentence2)

    if pred1 != pred2 or len(args1) != len(args2):
        return None

    for x, y in zip(args1, args2):
        theta = unify_terms(x, y, theta)

        if theta is None:
            return None

    return theta


# Apply substitutions to a complete sentence
def apply_substitution(sentence, theta):
    predicate, args = parse(sentence)

    new_args = [substitute(arg, theta) for arg in args]

    return predicate + "(" + ", ".join(new_args) + ")"


# Standardize variables in each rule
def standardize(rule, count):
    mapping = {}

    def rename(sentence):
        predicate, args = parse(sentence)
        new_args = []

        for arg in args:
            if is_variable(arg):
                if arg not in mapping:
                    mapping[arg] = arg + str(count)
                new_args.append(mapping[arg])
            else:
                new_args.append(arg)

        return predicate + "(" + ", ".join(new_args) + ")"

    premises, conclusion = rule

    return [rename(p) for p in premises], rename(conclusion)


# Forward Chaining algorithm
def forward_chaining(KB, rules, query):
    count = 0

    print("Initial Knowledge Base:")
    for fact in KB:
        print(" ", fact)

    while True:
        new_facts = []

        for rule in rules:
            count += 1

            premises, conclusion = standardize(rule, count)

            # Find substitutions satisfying all premises
            def find_matches(index, theta):
                if index == len(premises):
                    return [theta]

                results = []

                for fact in KB:
                    updated = unify(
                        apply_substitution(premises[index], theta),
                        fact,
                        theta.copy()
                    )

                    if updated is not None:
                        results.extend(
                            find_matches(index + 1, updated)
                        )

                return results

            substitutions = find_matches(0, {})

            for theta in substitutions:
                inferred = apply_substitution(conclusion, theta)

                if inferred not in KB and inferred not in new_facts:
                    print("Inferred:", inferred)
                    new_facts.append(inferred)

                    # Check whether the query is proved
                    result = unify(inferred, query)

                    if result is not None:
                        return result

        if not new_facts:
            break

        KB.extend(new_facts)

    return None


# Main Program
KB = [
    "Parent(John, Mary)",
    "Parent(Mary, Sam)",
    "Parent(Sam, David)"
]

# Rules are written as (premises, conclusion)
rules = [
    (
        ["Parent(x, y)"],
        "Ancestor(x, y)"
    ),
    (
        ["Parent(x, y)", "Ancestor(y, z)"],
        "Ancestor(x, z)"
    )
]

query = "Ancestor(John, David)"

print("\nQuery:", query)

result = forward_chaining(KB, rules, query)

if result is not None:
    print("\nQuery proved!")
    print("Substitution:", result)
else:
    print("\nQuery cannot be proved.")
