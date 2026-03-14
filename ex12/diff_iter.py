def diff_iter(some_iter):
    iterator = iter(some_iter)

    try:
        prev = next(iterator)
    except StopIteration:
        return

    for curr in iterator:
        diff = curr - prev

        yield diff

        prev = curr