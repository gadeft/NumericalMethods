"""
Module purpose is to find an interval where the function changes the sign of its value
"""


__all__ = [
    "interval"
]


def find_sign_change(f, start, step):
    result = [start, start + step]

    for _ in range(10000):
        if f(result[0]) * f(result[1]) <= 0:
            return result
        result[0] += step
        result[1] += step

    raise ValueError("The step is too small or too large")

def interval(f, start, step, accuracy) -> list | None:
    if step <= 0:
        raise ValueError("Step must be positive and higher than zero")
    if accuracy <= 0:
        raise ValueError("Accuracy must be positive and higher than zero")

    result = [start, start + step]
    while step >= accuracy:
        result = find_sign_change(f, result[0], step)

        if step == accuracy:
            return result

        if step / 100 <= accuracy:
            step = accuracy
        else:
            step /= 100

    return None