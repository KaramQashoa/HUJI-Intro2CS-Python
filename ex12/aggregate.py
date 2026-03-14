def aggregate(f):
    history = []

    def inner(x):
        result = f(x)

        history.append(result)

        return list(history)

    return inner



