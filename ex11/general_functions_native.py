from typing import List

def list_equal(A: List[List[float]], B: List[List[float]], eps=1e-6) -> bool:
    if len(A) != len(B):
        return False
    for i in range(len(A)):
        if len(B[i]) != len(A[i]):
            return False
        for j in range(len(A[i])):
            if abs(A[i][j] - B[i][j]) > eps:
                return False
    return True

def sum_matrix_native(A: List[List[float]], axis: int) -> List[float]:
    fin_list = []

    if not A:
        return []

    if axis == 1:
        for i in range(len(A)):
            row_sum = 0
            for j in range(len(A[i])):
                row_sum += A[i][j]
            fin_list.append(row_sum)
    elif axis == 0:
        num_cols = len(A[0]) if A and A[0] else 0
        for i in range(num_cols):
            col_sum = 0
            for j in range(len(A)):
                col_sum += A[j][i]
            fin_list.append(col_sum)
    else:
        raise ValueError('axis must be 1 or 0')

    return fin_list

def mul_mat_native(A: List[List[float]], B: List[List[float]]) -> List[List[float]]:
    cols_A = len(A[0]) if A else 0
    rows_B = len(B)

    if cols_A != rows_B:
        raise ValueError("Matrix dimensions are incompatible")

    if not A:
        return []

    fin_list = []
    cols_B = len(B[0]) if B else 0

    for i in range(len(A)):
        row_list = []
        for j in range(cols_B):
            cell_sum = 0
            for k in range(len(B)):
                cell_sum += A[i][k] * B[k][j]
            row_list.append(cell_sum)
        fin_list.append(row_list)
    return fin_list

def is_inverse_native(A: List[List[float]], B: List[List[float]], eps=1e-6) -> bool:
    if not A or len(A) != len(A[0]):
        return False
    if not B or len(B) != len(B[0]):
        return False

    try:
        i = mul_mat_native(A, B)
    except ValueError:
        return False

    new_list = []
    for k in range(len(A)):
        row = []
        for j in range(len(A)):
            if k == j:
                row.append(1.0)
            else:
                row.append(0.0)
        new_list.append(row)

    return list_equal(i, new_list, eps)