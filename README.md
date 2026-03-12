# Mini Compiler in Python

A simple educational **Mini Compiler** implemented in Python that demonstrates the fundamental phases of compiler design.
The project processes simple assignment expressions and simulates how compilers translate high-level code into lower-level instructions.

This project is intended for learning **Compiler Design concepts**, including tokenization, syntax checking, optimization techniques, and intermediate code generation.

---

# Project Highlights

This mini compiler demonstrates the following core compiler phases:

* Lexical Analysis
* Symbol Table Construction
* Syntax Analysis
* Parse Tree Visualization
* Constant Folding Optimization
* Dead Code Elimination
* Intermediate Code Generation

The program processes multiple statements and optimizes the code before generating simplified machine-like instructions.

---

# Compiler Architecture

The compiler follows a simplified pipeline:

```
Source Code
     │
     ▼
Lexical Analysis
     │
     ▼
Symbol Table Generation
     │
     ▼
Syntax Analysis
     │
     ▼
Parse Tree Construction
     │
     ▼
Code Optimization
   ├── Constant Folding
   └── Dead Code Elimination
     │
     ▼
Intermediate Code Generation
```

---

# Features

## 1. Lexical Analysis

Breaks input statements into tokens such as identifiers, operators, and constants.

Example input:

a=b+5

Tokens produced:

['a', '=', 'b', '+', '5']

---

## 2. Symbol Table

Stores identifiers used in the program.

Example table:

| Identifier | Type       |
| ---------- | ---------- |
| a          | Identifier |
| b          | Identifier |

The symbol table helps the compiler track variables and identifiers.

---

## 3. Syntax Analysis

Validates whether the statement follows the expected grammar.

Supported format:

identifier = identifier operator constant

Example:

b=a+2

If the format is incorrect, the compiler reports a syntax error.

---

## 4. Parse Tree Visualization

Displays a tree representation of the expression structure.

Example:

```
    =
   / \
  b   +
     / \
    a   2
```

This helps visualize how the compiler interprets expressions.

---

## 5. Constant Folding (Optimization)

Evaluates constant expressions at compile time instead of runtime.

Example:

Input:

a=5+3

Optimized result:

a=8

This reduces runtime computations.

---

## 6. Dead Code Elimination

Removes redundant assignments when a variable is overwritten before being used.

Example:

Input program:

a=5+3
a=7

Optimized program:

a=7

This improves efficiency by eliminating unnecessary instructions.

---

## 7. Intermediate Code Generation

Produces simplified machine-like instructions representing program execution.

Example:

Source code:

b=a+2

Generated intermediate code:

LOAD a
ADD 2
STORE b

---

# Example Execution

Example input:

a=5+3
a=7
b=a+2
end

Simplified output:

DEAD CODE ELIMINATION PHASE
Optimized Program
a=7
b=a+2

LEXICAL ANALYSIS
Tokens: ['b', '=', 'a', '+', '2']

SYNTAX ANALYSIS
Valid Expression

PARSE TREE

```
    =
   / \
  b   +
     / \
    a   2
```

INTERMEDIATE CODE GENERATION

LOAD a
ADD 2
STORE b

---

# Technologies Used

Python 3
Visual Studio Code

---

# Project Structure

Mini_Compiler

compiler.py
README.md

---

# How to Run

1. Install Python 3
2. Clone the repository

git clone <repository-url>

3. Navigate to the project folder

cd Mini_Compiler

4. Run the program

python compiler.py

5. Enter program statements and type `end` when finished.

Example:

a=5+3
a=7
b=a+2
end

---

# Learning Outcomes

Through this project you can understand:

* How compilers break code into tokens
* How syntax rules are validated
* How parse trees represent program structure
* How compiler optimizations improve efficiency
* How intermediate instructions are generated

---

# Possible Future Improvements

* Abstract Syntax Tree (AST)
* Register allocation simulation
* Support for complex arithmetic expressions
* Graphical parse tree visualization
* Loop optimizations
* Code generation for assembly language

---

# Author

Harshitha P.M.
