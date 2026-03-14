def eq_vals(func, lzt):
    groups = {}
    order = []

    for x in lzt:
        res = func(x)

        if res not in groups:
            groups[res] = []
            order.append(res)

        groups[res].append(x)

    final_results = []

    for key in order:
        final_results.append(groups[key])

    return final_results
