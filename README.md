Python Nested Loops & Pattern Toolkit

A Python practice project designed to demonstrate strong understanding of nested loops, pattern generation, conditional logic, matrix traversal, and algorithmic problem-solving.

Instead of practicing only basic * patterns, this toolkit combines multiple problems that require different ways of thinking about outer and inner loops.

Features
Python logo pattern
Right-angled star triangle
Inverted triangle
Number triangle
Repeated number triangle
Floyd's triangle
Alphabet triangle
Hollow square
Multiplication table
Prime number generation
Matrix creation and traversal
Main diagonal traversal
Secondary diagonal traversal
Matrix element searching
Concepts Practiced
Nested for loops
Loop control
range()
Conditional statements
Pattern generation
String multiplication
rjust(), ljust(), and center()
Number and character manipulation
Matrix representation using 2D lists
Row and column traversal
Diagonal traversal
Searching
Basic algorithmic thinking
Pattern Examples
Right Triangle
*
* *
* * *
* * * *
* * * * *
Inverted Triangle
* * * * *
* * * *
* * *
* *
*
Number Triangle
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
Floyd's Triangle
1
2 3
4 5 6
7 8 9 10
Alphabet Triangle
A
A B
A B C
A B C D
A B C D E
Hollow Square
* * * * *
*       *
*       *
*       *
* * * * *
Matrix Operations

The project also applies nested loops to two-dimensional data.

Example:

1  2  3
4  5  6
7  8  9
Main Diagonal
1 5 9
Secondary Diagonal
3 5 7
Matrix Search

The program can traverse every row and column to locate a given element and report its position.

Why Nested Loops?

Nested loops are fundamental for problems involving rows and columns.

For example:

for i in range(rows):
    for j in range(columns):
        print(matrix[i][j])

The outer loop controls the rows, while the inner loop controls the columns.

This same idea appears in:

Matrices
2D arrays
Pattern printing
Game boards
Image processing
Tables
Grid-based algorithms
Many DSA problems

--Learning Outcomes
This project helps develop the ability to:

Understand how nested loops execute
Track the relationship between i and j
Convert visual patterns into algorithms
Work with rows and columns
Use conditions inside nested loops
Traverse 2D data structures
Solve problems using systematic iteration
Understand basic time complexity
Project Structure
Python-Nested-Loops-Pattern-Toolkit/
│
├── nested_loops.py
└── README.md
Author

Krishna Sharma

B.Tech Computer Science & Engineering (AI & ML)

Lovely Professional University

Focus: Python • DSA • AI/ML • Full-Stack Development
