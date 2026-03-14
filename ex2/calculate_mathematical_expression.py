############################################################################################
#FILE : calculate_mathematical_expression.py
#WRITER : karam.qashoa , karam.qashoa@bava.cs.huji.ac.il , 326608569
#EXERCISE : intro2cs ex2 2025
#STUDENTS I DISCUSSED THE EXERCISE WITH: bugs bunny, b_bunny.
#
#WEB PAGE I USED: www.looneytunes.com/lola_bunny
#NOTES: .....
##############################################################################################

def calculate_mathematical_expression(num_1, num_2, oper):
    if oper == "+":
        return num_1 + num_2
    if oper == "-":
        return num_1 - num_2
    if oper == "*":
        return num_1 * num_2
    if oper == "/":
        if num_2 == 0:
            return None
        return num_1 / num_2

    return None

def calculate_from_string(expression):
    num_1, oper, num_2 = expression.split()
    num_1 = float(num_1)
    num_2 = float(num_2)

    return calculate_mathematical_expression(num_1, num_2, oper)

