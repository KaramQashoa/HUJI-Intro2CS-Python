import numpy
import math

def ndarray_equal(a: numpy.ndarray, b: numpy.ndarray, eps=1e-6) -> bool:
    return numpy.allclose(a, b, atol=eps)


def sum_matrix_vec(a: numpy.ndarray, axis: int) -> numpy.ndarray:
    return numpy.sum(a, axis=axis)


def mul_mat_vec(a: numpy.ndarray, b: numpy.ndarray) -> numpy.ndarray:
    if a.shape[1] != b.shape[0]:
        raise ValueError("Matrix dimensions are incompatible")
    return numpy.dot(a, b)


def is_inverse_vec(a: numpy.ndarray, b: numpy.ndarray, eps=1e-6) -> bool:
    try:
        product = numpy.dot(a, b)
    except ValueError:
        return False

    identity = numpy.eye(a.shape[0])
    return numpy.allclose(product, identity, atol=eps)


def derivative_pol_vec(pol: numpy.ndarray) -> numpy.ndarray:
    if len(pol) == 0:
        return numpy.array([])
    n = len(pol)
    powers = numpy.arange(n - 1, -1, -1)
    deriv = pol * powers
    return deriv[:-1]


def is_symmetric(mat: numpy.ndarray) -> bool:
    if mat.shape[0] != mat.shape[1]:
        raise ValueError("The matrix is not square!")
    return numpy.array_equal(mat, mat.T)


def find_percentile(arr: numpy.ndarray, p: float) -> float:
    sorted_arr = numpy.sort(arr)
    n = len(sorted_arr)
    index = (n - 1) * (p / 100)

    if index.is_integer():
        return float(sorted_arr[int(index)])
    else:
        lower_idx = int(math.floor(index))
        upper_idx = int(math.ceil(index))
        val_lower = sorted_arr[lower_idx]
        val_upper = sorted_arr[upper_idx]
        return float((val_lower + val_upper) / 2)