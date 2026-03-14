from typing import List, Tuple, Set, Optional
import copy
black = 0
white = 1
dont_know = -1

# We define the types of a partial picture and a constraint (for type checking).
Picture = List[List[int]]
Constraint = Tuple[int, int, int]

def max_seen_cells(picture: Picture, row: int, col: int) -> int:
    if picture[row][col] == 0:
        return 0
    count = 1

    c = col + 1
    while c < len(picture[0]) and picture[row][c] != 0:
        count += 1
        c += 1

    c = col - 1
    while c >= 0 and picture[row][c] != 0:
        count += 1
        c -= 1

    r = row - 1
    while r >= 0 and picture[r][col] != 0:
        count += 1
        r -= 1

    r = row + 1
    while r < len(picture) and picture[r][col] != 0:
        count += 1
        r += 1

    return count

def min_seen_cells(picture: Picture, row: int, col: int) -> int:
    if picture[row][col] != 1:
        return 0

    count = 1

    c = col + 1
    while c < len(picture[0]) and picture[row][c] == 1:
        count += 1
        c += 1

    c = col - 1
    while c >= 0 and picture[row][c] == 1:
        count += 1
        c -= 1

    r = row - 1
    while r >= 0 and picture[r][col] == 1:
        count += 1
        r -= 1

    r = row + 1
    while r < len(picture) and picture[r][col] == 1:
        count += 1
        r += 1

    return count

def check_constraints(picture: Picture, constraints_set: Set[Constraint]) -> int:
    for row, col, target in constraints_set:
        min_seen = min_seen_cells(picture, row, col)
        max_seen = max_seen_cells(picture, row, col)

        if target < min_seen or target > max_seen:
            return 0

    for row, col, target in constraints_set:
        min_seen = min_seen_cells(picture, row, col)
        max_seen = max_seen_cells(picture, row, col)

        if min_seen != max_seen or min_seen != target:
            return 2

    return 1

def backtrack(r: int, c: int, m: int, constraints_set, picture) -> Optional[Picture]:
    if r == len(picture):
        if check_constraints(picture, constraints_set) == 1:
            return [row[:] for row in picture]
        return None

    next_r, next_c = (r, c + 1) if c + 1 < m else (r + 1, 0)

    for value in [0, 1]:
        picture[r][c] = value
        status = check_constraints(picture, constraints_set)
        if status != 0:
            result = backtrack(next_r, next_c, m, constraints_set, picture)
            if result is not None:
                return result
        picture[r][c] = -1

    return None

def solve_puzzle(constraints_set: Set[Constraint], n: int, m: int) -> Optional[Picture]:
    picture = [[-1 for _ in range(m)] for _ in range(n)]

    return backtrack(0, 0, m, constraints_set, picture)

def count_solutions(r: int, c: int, m: int, constraints_set, picture, solutions_set) -> int:
    if r == len(picture):
        if check_constraints(picture, constraints_set) == 1:
            solution_tuple = tuple(tuple(row) for row in copy.deepcopy(picture))
            if solution_tuple not in solutions_set:
                solutions_set.add(solution_tuple)
                return 1
        return 0

    next_r, next_c = (r, c + 1) if c + 1 < m else (r + 1, 0)
    total = 0

    for value in [0, 1]:
        picture[r][c] = value
        total += count_solutions(next_r, next_c, m, constraints_set, picture, solutions_set)
        picture[r][c] = -1
    return total

def how_many_solutions(constraints_set: Set[Constraint], n: int, m: int) -> int:
    picture = [[-1 for _ in range(m)] for _ in range(n)]
    solutions_set = set()
    return count_solutions(0, 0, m, constraints_set, picture, solutions_set)

def generate_puzzle(picture: Picture) -> Set[Constraint]:
    n = len(picture)
    m = len(picture[0])
    full_constraints = set()

    for i in range(n):
        for j in range(m):
            if picture[i][j] == 1:
                seen = max_seen_cells(picture, i, j)
                full_constraints.add((i, j, seen))

    minimal_constraints = set(full_constraints)

    for constraint in full_constraints:
        test_constraints = minimal_constraints - {constraint}
        num_solutions = how_many_solutions(test_constraints, n, m)

        if num_solutions != 1:

            minimal_constraints.add(constraint)
        else:
            
            minimal_constraints.remove(constraint)

    return minimal_constraints
