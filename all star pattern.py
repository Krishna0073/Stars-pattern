def python_logo(n):
    c = "*"

    print("\n----- PYTHON LOGO -----")

    for i in range(n):
        print((c * i).rjust(n - 1) + c + (c * i).ljust(n - 1))

    for i in range(n + 1):
        print((c * n).rjust(n * 2) + (c * n).ljust(n * 6))

    for i in range((n + 1) // 2):
        print((c * n * 5).center(n * 6))

    for i in range(n + 1):
        print((c * n).rjust(n * 2) + (c * n).ljust(n * 6))

    for i in range(n):
        print(
            (
                (c * (n - i - 1)).rjust(n)
                + c
                + (c * (n - i - 1)).ljust(n)
            ).rjust(n * 6)
        )


def right_triangle(n):
    print("\n----- RIGHT TRIANGLE -----")

    for i in range(1, n + 1):
        for j in range(i):
            print("*", end=" ")
        print()


def inverted_triangle(n):
    print("\n----- INVERTED TRIANGLE -----")

    for i in range(n, 0, -1):
        for j in range(i):
            print("*", end=" ")
        print()


def number_triangle(n):
    print("\n----- NUMBER TRIANGLE -----")

    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


def repeated_number_triangle(n):
    print("\n----- REPEATED NUMBER TRIANGLE -----")

    for i in range(1, n + 1):
        for j in range(i):
            print(i, end=" ")
        print()


def floyd_triangle(n):
    print("\n----- FLOYD'S TRIANGLE -----")

    num = 1

    for i in range(1, n + 1):
        for j in range(i):
            print(num, end=" ")
            num += 1
        print()


def alphabet_triangle(n):
    print("\n----- ALPHABET TRIANGLE -----")

    for i in range(n):
        for j in range(i + 1):
            print(chr(65 + j), end=" ")
        print()


def hollow_square(n):
    print("\n----- HOLLOW SQUARE -----")

    for i in range(n):
        for j in range(n):
            if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()


def multiplication_table(n):
    print("\n----- MULTIPLICATION TABLE -----")

    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print(f"{i * j:4}", end="")
        print()


def prime_numbers(n):
    print("\n----- PRIME NUMBERS -----")

    for num in range(2, n + 1):
        prime = True

        for i in range(2, num):
            if num % i == 0:
                prime = False
                break

        if prime:
            print(num, end=" ")

    print()


def matrix_demo(n):
    print("\n----- MATRIX -----")

    matrix = []

    value = 1

    for i in range(n):
        row = []

        for j in range(n):
            row.append(value)
            value += 1

        matrix.append(row)

    for i in range(n):
        for j in range(n):
            print(f"{matrix[i][j]:3}", end=" ")
        print()

    print("\nMain Diagonal:")

    for i in range(n):
        for j in range(n):
            if i == j:
                print(matrix[i][j], end=" ")

    print()

    print("\nSecondary Diagonal:")

    for i in range(n):
        for j in range(n):
            if i + j == n - 1:
                print(matrix[i][j], end=" ")

    print()


def search_matrix(n):
    matrix = []

    print("\nEnter matrix values:")

    for i in range(n):
        row = list(map(int, input().split()))
        matrix.append(row)

    key = int(input("Enter element to search: "))

    found = False

    for i in range(n):
        for j in range(n):
            if matrix[i][j] == key:
                print(f"Found at Row {i + 1}, Column {j + 1}")
                found = True

    if not found:
        print("Element not found")


n = int(input("Enter size: "))

python_logo(n)
right_triangle(n)
inverted_triangle(n)
number_triangle(n)
repeated_number_triangle(n)
floyd_triangle(n)
alphabet_triangle(n)
hollow_square(n)
multiplication_table(n)
prime_numbers(n)
matrix_demo(n)
search_matrix(n)
