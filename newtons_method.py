def func(x):
    return x**2 - 2

def func_prime(x):
    return 2*x

def func_prime_prime(x):
    return 2


def check(value, min_value, epsilon):
    expression = abs(value / min_value)
    if expression < epsilon:
        return True
    else:
        return False

def get_min_value(x0, x1, f_prime, f_prime_prime):
    if f_prime(x0) * f_prime(x1) == 0:
        raise ZeroDivisionError

    y_prime = f_prime(x0)
    y_prime_prime = f_prime_prime(x0)

    if y_prime * y_prime_prime > 0:
        return f_prime(x0)
    elif y_prime * y_prime_prime < 0:
        return f_prime(x1)
    else:
        raise ValueError("Minimum value is not found")

def step(f, f_prime, x0):
    y = f(x0)
    y_prime = f_prime(x0)

    x1 = x0 - y / y_prime
    return x1

def newtons_method(f, f_prime, f_prime_prime, x0, epsilon, max_iter):
    i = 1
    print(f"{i}. Newton's method: {f(x0)}")
    for _ in range(max_iter):
        i += 1
        x1 = step(f, f_prime, x0)
        print(f"{i}. Newton's method: {f(x1)}")
        min_value = get_min_value(x0, x1, f_prime, f_prime_prime)

        if check(f(x1), min_value, epsilon):
            return float(x1)
        else:
            x0 = x1
    return None

# print(newtons_method(func, func_prime, func_prime_prime, 1, 1e-6, 50))