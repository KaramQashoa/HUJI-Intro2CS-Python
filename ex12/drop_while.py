class DropWhile:
    def __init__(self, f, it):
        self.f = f
        self.it = iter(it)
        self.started = False

    def __iter__(self):
        return self

    def __next__(self):
        if self.started:
            return next(self.it)

        while True:
            val = next(self.it)

            if not self.f(val):
                self.started = True
                return val