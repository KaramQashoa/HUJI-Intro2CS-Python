import helper5

def symmetric(mtx):
    if len(mtx) != len(mtx[0]):
        return False

    for row in range(len(mtx)):
        for col in range(len(mtx[row])):
            if mtx[row][col] != mtx[col][row]:
                return False

    with open("sym.txt", "w") as f:
        f.write(helper5.str_matrix(mtx))
    return True

def transpose_matrix_2(mtx):
    return [[mtx[row][col] for row in range(len(mtx))] for col in range(len(mtx[0]))]

def magic_square(mtx):
    if len(mtx) != len(mtx[0]):
        return False

    expected = set(range(1, len(mtx) * len(mtx) + 1))
    actual = set(num for row in mtx for num in row)
    if expected != actual:
        return False

    lst = []
    sum = 0
    for row in range(len(mtx)):
        sum += mtx[row][row]
    lst.append(sum)

    sum = 0
    for row in range(len(mtx) - 1, -1, -1):
        sum += mtx[(len(mtx) - 1) - row][row]
    lst.append(sum)

    for row in range(len(mtx)):
        sum = 0
        for col in range(len(mtx[0])):
            sum += mtx[row][col]
        lst.append(sum)

    for col in range(len(mtx[0])):
        sum = 0
        for row in range(len(mtx)):
            sum += mtx[row][col]
        lst.append(sum)

    for i in range(len(lst) - 1):
        if lst[i] != lst[i + 1]:
            return False
    return True

def generate_magic_square(n):
    if n % 2 == 0:
        raise ValueError("Only odd numbers are allowed")

    magic = [[0] * n for _ in range(n)]

    num = 1
    row, col = 0, n // 2

    while num <= n * n:
        magic[row][col] = num
        num += 1

        next_row = (row - 1) % n
        next_col = (col + 1) % n

        if magic[next_row][next_col] != 0:
            row = (row + 1) % n
        else:
            row = next_row
            col = next_col

    for row in magic:
        print(" ".join(str(x).rjust(2) for x in row))