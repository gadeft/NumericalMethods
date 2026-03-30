import numpy as np


def step_by_step(f, x0, x1, e) -> float | None:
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
    for dx in np.arange(x0, x1, e):
        print(f"{i}. Step_by_step: {dx}")
        i += 1
        if fx0 * f(dx) <= 0:
            return float(dx)

    return None

