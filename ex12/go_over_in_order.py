def go_over_in_order(iterable):
    it = iter(iterable)

    try:
        min_val = next(it)
    except StopIteration:
        return

    for x in it:
        if x < min_val:
            min_val = x

    yield min_val
    last_yielded = min_val

    while True:
        it = iter(iterable)
        next_candidate = None

        for x in it:
            if x > last_yielded:
                if next_candidate is None or x < next_candidate:
                    next_candidate = x

        if next_candidate is None:
            break

        yield next_candidate
        last_yielded = next_candidate