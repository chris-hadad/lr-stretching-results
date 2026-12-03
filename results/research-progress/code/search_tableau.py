"""Integral cumulative-row chart for the whole skew LR tableau. See SEARCH-EVIDENCE.md."""


def add(left, right, scale=1):
    c, a = left
    d, b = right
    return c + scale * d, tuple(x + scale * y for x, y in zip(a, b))


def chart(triple):
    outer, inner, top = triple
    n = len(top)
    assert n and len(outer) == len(inner) == n
    assert all(all(x >= y >= 0 for x, y in zip(partition, partition[1:] + [0]))
               for partition in triple)
    widths = [a - b for a, b in zip(outer, inner)]
    assert all(width >= 0 for width in widths) and sum(widths) == sum(top)

    free = {
        i: [j for j in range(1, i + 1) if top[j - 1] > top[j + n - i - 1]]
        for i in range(1, n)
    }
    coordinates = [(i, j) for i, slots in free.items() for j in slots[:-1]]
    dim = len(coordinates)
    strict_pairs = sum(map(len, free.values()))
    assert strict_pairs == sum(a > b for j, a in enumerate(top) for b in top[j + 1:])
    assert dim == (strict_pairs - (n - 1) if top[0] > top[-1] else 0)
    zero = (0,) * dim
    fixed = (0, zero)
    known = {(n, j): (part, zero) for j, part in enumerate(top, start=1)}
    for i, slots in free.items():
        forced_sum = 0
        for j in range(1, i + 1):
            if j not in slots:
                forced_sum += top[j - 1]
                known[i, j] = (top[j - 1], zero)
        if not slots:
            assert forced_sum == sum(widths[:i])
            continue
        for j in slots[:-1]:
            known[i, j] = (0, tuple(int(key == (i, j)) for key in coordinates))
        known[i, slots[-1]] = (
            sum(widths[:i]) - forced_sum, tuple(-int(row == i) for row, _ in coordinates)
        )

    def y(i, j):
        return known.get((i, j), fixed)

    def histogram(i, through):
        total = fixed
        for j in range(1, through + 1):
            total = add(total, add(y(i, j), y(i - 1, j), -1))
        return total

    inequalities = []

    def constrain(name, expression, upper):
        constant, coefficients = expression
        inequalities.append((name, coefficients, upper - constant))

    for i in range(1, n + 1):
        for j in range(1, i + 1):
            constrain(f"count({i},{j})", add(y(i - 1, j), y(i, j), -1), 0)
            if j > 1:
                constrain(f"ballot({i},{j})", add(y(i, j), y(i - 1, j - 1), -1), 0)
        if i > 1:
            for j in range(1, n + 1):
                constrain(f"column({i},{j})", add(histogram(i, j), histogram(i - 1, j - 1), -1),
                          inner[i - 2] - inner[i - 1])
    return coordinates, strict_pairs, inequalities
