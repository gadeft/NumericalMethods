from sympy import *

from step_by_step import step_by_step
from bisection import bisection
from interval import interval
from newtons_method import newtons_method


t = symbols('t')
g = 9.81
k = 0.25
expr = 100 - g/k * ( t - (1 - exp(-k * t) )/k )

f = lambdify(t, expr)
f_prime = lambdify(t, expr.diff(t, 1))
f_prime_prime = lambdify(t, expr.diff(t, 2))


interval = interval(f, 0.2, 1, 0.1)


print(interval)
print("\n---------------------------------------\n")
print("X coordinate of the result: {0}".format(
    step_by_step(f, interval[0], interval[1], 1e-3)
))
print("\n---------------------------------------\n")
print("X coordinate of the result: {0}".format(
    bisection(f, interval[0], interval[1], 1e-3)
))

print("\n---------------------------------------\n")
print("X coordinate of the result: {0}".format(
    newtons_method(f, f_prime, f_prime_prime, 1, 1e-3, 50)
))
print("\n---------------------------------------\n")
print("X coordinate of the result: {0}".format(
    newtons_method(f, f_prime, f_prime_prime, 1, 1e-15, 50)
))