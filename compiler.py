print("\n=========== MINI COMPILER START ===========")

program = []

print("\nEnter program (type 'end' to finish):")

while True:
    line = input()
    if line.lower() == "end":
        break
    program.append(line)

# ---------------- DEAD CODE ELIMINATION ----------------

print("\n----- DEAD CODE ELIMINATION PHASE -----")

optimized_program = []
assignments = {}

for line in program:
    var = line.split("=")[0]

    if var in assignments:
        optimized_program.remove(assignments[var])

    optimized_program.append(line)
    assignments[var] = line

print("Optimized Program:")
for line in optimized_program:
    print(line)

symbol_table = {}

# ---------------- PROCESS EACH LINE ----------------

for code in optimized_program:

    print("\n=================================")
    print("SOURCE CODE :", code)

    # -------- LEXICAL ANALYSIS --------
    print("\n----- LEXICAL ANALYSIS -----")

    tokens = []
    current = ""

    for ch in code:
        if ch.isalnum():
            current += ch
        else:
            if current:
                tokens.append(current)
                current = ""
            if ch.strip():
                tokens.append(ch)

    if current:
        tokens.append(current)

    print("Tokens:", tokens)

    # -------- SYMBOL TABLE --------
    print("\n----- SYMBOL TABLE -----")

    for token in tokens:
        if token.isidentifier():
            symbol_table[token] = "Identifier"

    for k,v in symbol_table.items():
        print(k, ":", v)

    # -------- SYNTAX ANALYSIS --------
    print("\n----- SYNTAX ANALYSIS -----")

    valid = False

    if len(tokens) == 5 and tokens[1] == '=':
        valid = True
        print("Valid Expression")
    else:
        print("Invalid Expression")

    # -------- PARSE TREE --------
    if valid:
        print("\n----- PARSE TREE -----")

        print("        =",)
        print("       / \\")
        print("      ", tokens[0], "  ", tokens[3])
        print("         / \\")
        print("        ", tokens[2], " ", tokens[4])

    # -------- CONSTANT FOLDING --------
    if valid:
        print("\n----- CONSTANT FOLDING -----")

        if tokens[2].isdigit() and tokens[4].isdigit():

            a = int(tokens[2])
            b = int(tokens[4])
            op = tokens[3]

            if op == '+':
                result = a + b
            elif op == '-':
                result = a - b
            elif op == '*':
                result = a * b
            elif op == '/':
                result = a / b

            print("Optimized Expression:", tokens[0], "=", result)
            continue
        else:
            print("No constant folding possible")

    # -------- INTERMEDIATE CODE --------
    if valid:
        print("\n----- INTERMEDIATE CODE GENERATION -----")

        print("LOAD", tokens[2])

        if tokens[3] == '+':
            print("ADD", tokens[4])
        elif tokens[3] == '-':
            print("SUB", tokens[4])
        elif tokens[3] == '*':
            print("MUL", tokens[4])
        elif tokens[3] == '/':
            print("DIV", tokens[4])

        print("STORE", tokens[0])

print("\n=========== COMPILER END ===========")