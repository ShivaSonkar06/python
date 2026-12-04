"""Mathematical utilities built on the standard `math` module."""

import math


def factorial(n):
    if n < 0 or int(n) != n:
        raise ValueError("Factorial is defined only for non-negative whole numbers.")
    return math.factorial(int(n))


def compound_interest(principal, rate, years, times_per_year=1):
    """
    Return (total_amount, interest_earned).
    Formula: A = P * (1 + r / (100 * n)) ** (n * t)
    """
    if principal < 0 or rate < 0 or years < 0 or times_per_year <= 0:
        raise ValueError("Principal, rate and time must not be negative.")
    amount = principal * (1 + rate / (100.0 * times_per_year)) ** (times_per_year * years)
    return amount, amount - principal


_TRIG = {"sin": math.sin, "cos": math.cos, "tan": math.tan}
_INVERSE_TRIG = {"asin": math.asin, "acos": math.acos, "atan": math.atan}


def trigonometry(func, value):
    """
    Evaluate a trig function. sin/cos/tan take DEGREES; asin/acos/atan return DEGREES.
    """
    func = func.strip().lower()
    if func in _TRIG:
        return round(_TRIG[func](math.radians(value)), 6)
    if func in _INVERSE_TRIG:
        return round(math.degrees(_INVERSE_TRIG[func](value)), 6)
    raise ValueError("Unknown function '%s'." % func)


def logarithm(func, value):
    """'log' = natural log, 'log10' = base-10, 'log2' = base-2."""
    if value <= 0:
        raise ValueError("Logarithm is defined only for positive numbers.")
    table = {"log": math.log, "ln": math.log, "log10": math.log10, "log2": math.log2}
    func = func.strip().lower()
    if func not in table:
        raise ValueError("Unknown function '%s'." % func)
    return round(table[func](value), 6)


TRIG_FUNCTIONS = list(_TRIG) + list(_INVERSE_TRIG)
LOG_FUNCTIONS = ["log", "log10", "log2"]


def area(shape, *dims):
    """Area of a circle(r), square(side), rectangle(l, w) or triangle(base, height)."""
    if any(d <= 0 for d in dims):
        raise ValueError("Dimensions must be greater than zero.")
    shape = shape.strip().lower()
    if shape == "circle":
        return math.pi * dims[0] ** 2
    if shape == "square":
        return dims[0] ** 2
    if shape == "rectangle":
        return dims[0] * dims[1]
    if shape == "triangle":
        return 0.5 * dims[0] * dims[1]
    raise ValueError("Unknown shape '%s'." % shape)


if __name__ == "__main__":
    print("5! =", factorial(5))
    print("Compound interest:", compound_interest(1000, 5, 2))
    print("sin(30) =", trigonometry("sin", 30))
    print("Circle area (r=3):", round(area("circle", 3), 2))
