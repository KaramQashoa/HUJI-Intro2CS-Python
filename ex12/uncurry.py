def uncurry(n):
    def decorator(f):
        def wrapper(*args):
            if len(args) != n:
                raise TypeError(f"Expected {n} arguments, got {len(args)}")
            result = f

            for arg in args:
                result = result(arg)

            return result

        return wrapper

    return decorator