def sub_lsts():
    subsets = [[]]
    n = 1

    while True:
        yield list(subsets)

        new_additions = []
        for s in subsets:
            new_additions.append(s + [n])

        subsets = subsets + new_additions
        n += 1

