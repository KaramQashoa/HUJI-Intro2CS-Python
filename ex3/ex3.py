############################################################################################
#FILE : ex3.py
#WRITER : karam.qashoa , karam.qashoa@bava.cs.huji.ac.il , 326608569
#EXERCISE : intro2cs ex2 2025
#DESCISE :...
#
##############################################################################################

def strings_from_user():
    string_user_input = input("Please enter strings separated by space: ")
    print(string_user_input)

def input_list():
    fin_lst = []
    sum = 0
    input_user_input = input()
    if input_user_input == '':
        return fin_lst
    while input_user_input != '':
        fin_lst += [float(input_user_input)]
        sum += float(input_user_input)
        input_user_input = input()
    fin_lst += [sum]
    return fin_lst

def inner_product(vec_1, vec_2):
    if vec_1 == None and vec_2 == None:
        return 0
    if len(vec_1) != len(vec_2):
        return None
    lst = []

    for i in range(len(vec_1)):
        lst += [vec_1[i] * vec_2[i]]
    num = 0

    for j in range(len(lst)):
        num += lst[j]

    return num

def sequence_monotonicity(sequence):
    fin_lst = [True, True, True, True]

    for i in range(1, len(sequence)):
        if sequence[i - 1] > sequence[i]:
            fin_lst[0] = False
        if sequence[i - 1] >= sequence[i]:
            fin_lst[1] = False
        if sequence[i - 1] < sequence[i]:
            fin_lst[2] = False
        if sequence[i - 1] <= sequence[i]:
            fin_lst[3] = False

    return fin_lst

def is_True(num1, operator, num2):
    if operator == '=':
        return num1 == num2
    elif operator == '>':
        return num1 > num2
    elif operator == '<':
        return num1 < num2
    return False


def filter_list(num_list, operator, number):
    fin_lst = []
    if num_list == []:
        return []
    for num in num_list:
        if is_True(num, operator, number):
            fin_lst += [num]
    return fin_lst

def cycle_sublist(lst,start,step):
    fin_lst = []
    next_start = 1
    for i in range (start,len(lst),step):
        fin_lst += [lst[i]]
        if i + step == len(lst):
            next_start = 0

    for k in range(next_start , start, step):
        fin_lst += [lst[k]]

    return fin_lst

def convolve(mat):
    fin_mat = []

    for i in range(2 ,len(mat)):
        fin_row = []
        sum_qube = 0
        for j in range(2 ,len(mat[0])):
            sum_qube += mat[i][j]
            sum_qube += mat[i - 1][j]
            sum_qube += mat[i - 2][j]
            sum_qube += mat[i][j - 1]
            sum_qube += mat[i - 1][j - 1]
            sum_qube += mat[i - 2][j - 1]
            sum_qube += mat[i][j - 2]
            sum_qube += mat[i - 1][j - 2]
            sum_qube += mat[i - 2][j - 2]
            fin_row += [sum_qube]
            sum_qube = 0
        fin_mat += [fin_row]
    return fin_mat

def num_of_orthogonal(vectors):
    sum = 0
    for i in range(len(vectors)):
        for j in range(i + 1 , len(vectors)):
            if inner_product(vectors[i], vectors[j]) == 0:
                sum += 1
    return sum
