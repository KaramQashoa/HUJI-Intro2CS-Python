############################################################################################
#FILE : quadratic_equation.py
#WRITER : karam.qashoa , karam.qashoa@bava.cs.huji.ac.il , 326608569
#EXERCISE : intro2cs ex2 2025
#STUDENTS I DISCUSSED THE EXERCISE WITH: bugs bunny, b_bunny.
#
#WEB PAGE I USED: www.looneytunes.com/lola_bunny
#NOTES: .....
##############################################################################################

def quadratic_equation(a, b, c):
    if(b**2 - 4*a*c) < 0:
        return None, None
    if(b**2 - 4*a*c) == 0:
        return (-b) / (2 * a), None
    return (-b - (b**2 - 4*a*c)**0.5) / (2 * a), (-b + (b**2 - 4*a*c)**0.5) / (2 * a)

def quadratic_equation_user_input():
    input_a = input("Insert coefficients a, b, and c: ")
    a, b, c = input_a.split()
    a, b, c = float(a), float(b), float(c)
    if a == 0:
        print("The parameter 'a' may not equal 0")
    else:
        fin_1, fin_2 = quadratic_equation(a, b, c)
        if fin_1 == None and fin_2 != None:
            print("The equation has 1 solution: " + str(fin_2))
        elif fin_2 == None and fin_1 != None:
            print("The equation has 1 solution: " + str(fin_1))
        elif fin_1 == None and fin_2 == None:
            print("The equation has no solutions")
        else:
            print("The equation has 2 solutions: " + str(fin_2) + " and " + str(fin_1))
    return





