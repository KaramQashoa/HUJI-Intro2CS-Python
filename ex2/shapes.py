############################################################################################
#FILE : sharpes.py
#WRITER : karam.qashoa , karam.qashoa@bava.cs.huji.ac.il , 326608569
#EXERCISE : intro2cs ex2 2025
#STUDENTS I DISCUSSED THE EXERCISE WITH: bugs bunny, b_bunny.
#
#WEB PAGE I USED: www.looneytunes.com/lola_bunny
#NOTES: .....
##############################################################################################
import math

def shape_area():
    print("Choose shape (1=circle, 2=rectangle, 3=triangle): ", end="")
    in_num = int(input())
    num_sum1 = 1
    num_sum2 = 1
    if in_num == 1:
        num_sum1 = float(input())
        num_sum1 = (num_sum1 ** 2) * math.pi
    elif in_num == 2:
        num_sum1 = float(input())
        num_sum2 = float(input())
        num_sum1 = num_sum1 * num_sum2
    elif in_num == 3:
        num_sum1 = float(input())
        num_sum1 = ((3 ** 0.5) / 4) * (num_sum1 ** 2)
    else:
        return None

    return num_sum1

if __name__ == '__main__':
    shape_area()