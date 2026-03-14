############################################################################################
#FILE : largest_and_smallest.py
#WRITER : karam.qashoa , karam.qashoa@bava.cs.huji.ac.il , 326608569
#EXERCISE : intro2cs ex2 2025
#STUDENTS I DISCUSSED THE EXERCISE WITH: bugs bunny, b_bunny.
#
#WEB PAGE I USED: www.looneytunes.com/lola_bunny
#NOTES: .....
##############################################################################################

def largest_and_smallest(num1, num2, num3):
    max_num = num1
    min_num = num1
    if num2 > max_num:
        max_num = num2
    if num2 < min_num:
        min_num = num2
    if num3 > max_num:
        max_num = num3
    if num3 < min_num:
        min_num = num3
    return max_num, min_num

def check_largest_and_smallest():
    flag = True
    num1, num2 = 0, 0

    if flag != False:
        num1 = largest_and_smallest(17, 1, 6)[0]
        num2 = largest_and_smallest(17, 1, 6)[1]
        if num1 != 17 or num2 != 1:
            flag = False
    if flag != False:
        num1 = largest_and_smallest(1, 17, 6)[0]
        num2 = largest_and_smallest(1, 17, 6)[1]
        if num1 != 17 or num2 != 1:
            flag = False
    if flag != False:
        num1 = largest_and_smallest(1, 1, 2)[0]
        num2 = largest_and_smallest(1, 1, 2)[1]
        if num1 != 2 or num2 != 1:
            flag = False
    if flag != False:
        num1 = largest_and_smallest(1, 1, 1)[0]
        num2 = largest_and_smallest(1, 1, 1)[1]
        if num1 != 1 or num2 != 1:
            flag = False
    if flag != False:
        num1 = largest_and_smallest(1, 2, 2)[0]
        num2 = largest_and_smallest(1, 2, 2)[1]
        if num1 != 2 or num2 != 1:
            flag = False

    return flag

