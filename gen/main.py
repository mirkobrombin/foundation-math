"""Computes the functions with 60 digits from their series, without a library.

A line has the name of a function, its numbers and the result, each with
the digits that give the same number of binary64.
"""

import os
import random
from decimal import Decimal as D, getcontext

getcontext().prec = 90
random.seed(3)
HERE = os.path.dirname(os.path.abspath(__file__))


def series(term, step):
    total, count = D(0), 0
    while term and abs(term) > D(10) ** -85 * max(abs(total), D(10) ** -60):
        total += term
        count += 1
        term = step(term, count)
    return total


def sin(x):
    return series(x, lambda t, n: -t * x * x / (2 * n * (2 * n + 1)))


def cos(x):
    return series(D(1), lambda t, n: -t * x * x / (2 * n * (2 * n - 1)))


def atan(x):
    halvings = 0
    while abs(x) > D("0.01"):
        x, halvings = x / (1 + (1 + x * x).sqrt()), halvings + 1
    power, total, n = x, D(0), 1
    while abs(power) > D(10) ** -88 * abs(x or 1):
        total, power, n = total + power / n, -power * x * x, n + 2
    return total * 2**halvings


PI = 4 * atan(D(1))


def asin(x):
    return (PI / 2).copy_sign(x) if abs(x) == 1 else atan(x / (1 - x * x).sqrt())


def atan2(y, x):
    if x == 0:
        return (PI / 2).copy_sign(y)
    return atan(y / x) + (0 if x > 0 else PI.copy_sign(y))


def sinh(x):
    return series(x, lambda t, n: t * x * x / (2 * n * (2 * n + 1)))


def cosh(x):
    return (x.exp() + (-x).exp()) / 2


def erf(x):
    total, power, n = D(0), x, 0
    while n < 20 or abs(power / (2 * n + 1)) > D(10) ** -85:
        total, n = total + power / (2 * n + 1), n + 1
        power = -power * x * x / n
    return 2 * total / PI.sqrt()


def log_gamma(x):
    """Stirling's series after moving far to the right."""
    less = D(0)
    while x < 60:
        less, x = less + x.ln(), x + 1
    bernoulli = [(1, 6), (-1, 30), (1, 42), (-1, 30), (5, 66), (-691, 2730), (7, 6), (-3617, 510), (43867, 798)]
    total = (x - D("0.5")) * x.ln() - x + (2 * PI).ln() / 2
    for k, (top, low) in enumerate(bernoulli, 1):
        total += D(top) / low / (2 * k * (2 * k - 1)) / x ** (2 * k - 1)
    return total - less


ONE = {
    "sin": (sin, -9, 9), "cos": (cos, -9, 9), "tan": (lambda x: sin(x) / cos(x), -9, 9),
    "asin": (asin, -1, 1), "acos": (lambda x: PI / 2 - asin(x), -1, 1), "atan": (atan, -50, 50),
    "sinh": (sinh, -20, 20), "cosh": (cosh, -20, 20), "tanh": (lambda x: sinh(x) / cosh(x), -5, 5),
    "asinh": (lambda x: (abs(x) + (x * x + 1).sqrt()).ln().copy_sign(x), -50, 50),
    "acosh": (lambda x: (x + (x * x - 1).sqrt()).ln(), 1, 50), "atanh": (lambda x: ((1 + x) / (1 - x)).ln() / 2, -0.999, 0.999),
    "exp2": (lambda x: (x * D(2).ln()).exp(), -200, 200), "expless1": (lambda x: x.exp() - 1, -3, 3),
    "log2": (lambda x: x.ln() / D(2).ln(), 1e-9, 1e9), "log10": (lambda x: x.log10(), 1e-9, 1e9),
    "log1plus": (lambda x: (1 + x).ln(), -0.99, 9), "cbrt": (lambda x: ((abs(x).ln() / 3).exp()).copy_sign(x), -1e6, 1e6),
    "gamma": (lambda x: log_gamma(x).exp(), 0.01, 100), "loggamma": (log_gamma, 0.01, 1000),
    "erf": (erf, -5, 5), "erfc": (lambda x: 1 - erf(x), -5, 8),
}
TWO = {
    "atan2": (atan2, -9, 9), "pow": (lambda x, y: (y * abs(x).ln()).exp(), 0.01, 40),
    "hypot": (lambda x, y: (x * x + y * y).sqrt(), -1e3, 1e3), "rest": (lambda x, y: x % y, -1e3, 1e3),
}


with open(os.path.join(HERE, "..", "testdata", "values.txt"), "w", encoding="ascii") as out:
    for names, count in ((ONE, 1), (TWO, 2)):
        for name, (function, low, high) in names.items():
            for at in range(60):
                numbers = [random.uniform(low, high) for _ in range(count)]
                if at % 4 == 3 and low <= 0:
                    numbers = [number * 2.0 ** -random.randint(5, 30) for number in numbers]
                result = float(function(*map(D, numbers)))
                out.write(" ".join([name, *map(repr, numbers), repr(result)]) + "\n")
