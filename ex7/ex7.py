##############################################################################
# FILE: ex7.py
#WRITER : karam.qashoa , karam.qashoa@bava.cs.huji.ac.il , 326608569
# EXERCISE: Intro2cs ex7 2025
# WRITER: Intro2CS staff
# DESCRIPTION:...
##############################################################################

import ex7_helper as helper

def mult(x, y):
    if y == 0:
        return 0

    return helper.add(x, mult(x, helper.subtract_1(y)))

def is_even(n):
    if n == 0:
        return True

    return not is_even(helper.subtract_1(n))

def log_mult(x, y):
    if y == 0 or x == 0:
        return 0
    if y == 1:
        return x
    if x == 1:
        return y

    half = helper.divide_by_2(y)
    half_result = log_mult(x, half)
    result = helper.add(half_result, half_result)

    if helper.is_odd(y):
        result = helper.add(result, x)

    return result

def ayalacci_helper(n, prev2, prev1):
    if n == 2:
        return prev1

    val = 0
    if helper.is_odd(prev1):
        half_prev = helper.divide_by_2(prev1)
        part1 = helper.add(half_prev, 1)
        val = helper.add(part1, prev2)
    else:
        sum_prevs = helper.add(prev1, prev2)
        val = helper.add(sum_prevs, 1)

    return ayalacci_helper(helper.subtract_1(n), prev1, val)

def ayalacci(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    if n <= 0:
        return 0

    return ayalacci_helper(n, 1, 2)

def reverse(s):
    if s == "":
        return ""

    return helper.append_to_end(reverse(s[1:]), s[0])

def move_tow_hanoi(hanoi, n, src, dest, temp):
    hanoi.move(src, dest)
    hanoi.move(src, temp)
    hanoi.move(dest, temp)

def play_hanoi(hanoi, n, src, dest, temp):
    if n == 0:
        return

    play_hanoi(hanoi, n - 1, src, temp, dest)

    hanoi.move(src, dest)

    play_hanoi(hanoi, n - 1, temp, dest, src)

def count_ones_in_number(x):
    if x == 0:
        return 0
    if x % 10 == 1:
        return 1 + count_ones_in_number(x // 10)
    else:
        return count_ones_in_number(x // 10)

def number_of_ones(n):
    if n <= 0:
        return 0

    return count_ones_in_number(n) + number_of_ones(n - 1)

def compare_1d_lists_indexed(l11, l22, x = 0):
    if x == len(l11):
        return True

    if l11[x] != l22[x]:
        return False

    return compare_1d_lists_indexed(l11, l22, x + 1)

def compare_2d_lists_indexed(l1, l2, i = 0):
    if i < 0 or len(l1) != len(l2):
        return False

    if i >= len(l1):
        return True

    if compare_1d_lists_indexed(l1[i], l2[i]) == False:
        return False

    return compare_2d_lists_indexed(l1, l2, i + 1)

def compare_2d_lists(l1, l2):
    return compare_2d_lists_indexed(l1, l2)


def cloning_helper(source, dest, i=0):
    if i == len(source):
        return dest

    current = source[i]
    if isinstance(current, list):
        element_copy = cloning_helper(current, [], 0)
        dest.append(element_copy)
    else:
        dest.append(current)

    return cloning_helper(source, dest, i + 1)


def magic_list(n):
    if n == 0:
        return []

    prev_list = magic_list(n - 1)

    new_element = cloning_helper(prev_list, [], 0)

    prev_list.append(new_element)

    return prev_list



if __name__ == '__main__':
    ...

print(magic_list(3))