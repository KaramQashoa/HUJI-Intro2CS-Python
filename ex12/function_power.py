def function_power(f, n):
    def inner(x):
        result = x
        for i in range(n):
            result = f(result)

        return result

    return inner