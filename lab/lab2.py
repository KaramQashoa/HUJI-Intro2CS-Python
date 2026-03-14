
def geom_prob(x1, y1, x2, y2, a, b):
    flag = False
    y_max = max(y1, y2)
    x_max = max(x1, x2)
    y_min = min(y1, y2)
    x_min = min(x1, x2)

    if a >= 0 :
        if ((x_min * a) + b) <= y_max and ((x_max * a) + b) >= y_min:
            flag = True
    elif a <= 0 :
        if ((x_max * a) + b) <= y_max and ((x_min * a) + b) >= y_min:
            flag = True

    return flag

#print(geom_prob(-2, -4, 2, 4, -1, -6))

def get_largest(num1, num2, num3, num4):
    num_max = num1

    if num_max < num2:
        num_max = num2
    if num_max < num3:
        num_max = num3
    if num_max < num4:
        num_max = num4
    return num_max

#print(get_largest(-2, -4, -3, -15))


def area_rectsngle():
    side1 = 2
    side2 = 1.5
    print("The area of a rectangle with sides of " + str(side1) + " km and " + str(side2) + " km is " + str(side1 * side2) + " km^2.")

#area_rectsngle()

def convert_spoon_to_cup(spoons_num):
    return spoons_num / 16

#print(convert_spoon_to_cup(24))

def mandrake_elixir(days_num, decibel_level):

    if days_num % 2 == 0 and decibel_level >= 200 :
        return True

    return False

#print(mandrake_elixir(56, 212))


def cal_time_duration(kmh, monday ,num_lest):

    return (len(num_lest))




    return metr / kmh


def count_evens(num_list):
    i = 1
    if len(num_list) % 2 == 0:
        while i < len(num_list):
            if num_list[i] % 2 == 0:
                return False
            i = i + 2

        while i <= len(num_list):
            if num_list[i] % 2 != 0:
                return False
            i = i + 2


    else:
        while i <= len(num_list):
            if num_list[i] % 2 == 0:
                return False
            i = i + 2

        while i < len(num_list):
            if num_list[i] % 2 != 0:
                return False
            i = i + 2

    return True


#print(count_evens([1,2,3,4,5]))


def factorial_list(n):
    result = []

    for m in range(1, n + 1):

        result.append(list(range(1, m + 1)))

    return result


print(factorial_list(4))






