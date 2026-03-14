############################################################################################
#FILE : temperature.py
#WRITER : karam.qashoa , karam.qashoa@bava.cs.huji.ac.il , 326608569
#EXERCISE : intro2cs ex2 2025
#STUDENTS I DISCUSSED THE EXERCISE WITH: bugs bunny, b_bunny.
#
#WEB PAGE I USED: www.looneytunes.com/lola_bunny
#NOTES: .....
##############################################################################################

def is_vormir_safe(min_temp, day_1, day_2, day_3):
    count = 0
    if min_temp < day_1:
        count += 1
    if min_temp < day_2:
        count += 1
    if min_temp < day_3:
        count += 1
    if count >= 2:
        return True
    return False

