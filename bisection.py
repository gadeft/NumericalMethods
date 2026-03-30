def bisection(f, x0, x1, e):
    fx0 = f(x0)
    fx1 = f(x1)

    if fx0 * fx1 > 0:
        raise ValueError("No intersection or there is multiple")

    if fx0 * fx1 == 0:
        if fx0 == 0:
            return x0
        else:
            return x1

    i = 1
    de = (x1 - x0)/2
    while de > e:
        dx = (x1 + x0)/2

        print(f"{i}. Bisection: {dx}")
        i += 1

        if (fx0 * f(dx)) < 0:
            x1 = dx
        elif f(dx) == 0:
            return dx
        else:
            x0 = dx

        de = (x1 - x0)/2

    result = (x0 + x1)/2
    return result