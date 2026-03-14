def make_stack():
    stack = []

    def stack_func(*args):
        if len(args) > 0:
            for item in args:
                stack.append(item)
            return None

        else:
            if len(stack) == 0:
                raise IndexError("Stack is empty")
            return stack.pop()

    return stack_func