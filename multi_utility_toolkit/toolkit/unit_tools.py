"""Custom module: mathematical utilities for unit conversions."""

# Every unit is stored as a factor relative to a base unit (metre / kilogram).
LENGTH = {"mm": 0.001, "cm": 0.01, "m": 1.0, "km": 1000.0,
          "inch": 0.0254, "ft": 0.3048, "mile": 1609.344}
WEIGHT = {"mg": 1e-6, "g": 0.001, "kg": 1.0, "lb": 0.45359237, "oz": 0.028349523125}
TEMPERATURE = ["c", "f", "k"]

CATEGORIES = {"length": list(LENGTH), "weight": list(WEIGHT), "temperature": TEMPERATURE}


def _convert_table(value, from_unit, to_unit, table):
    if from_unit not in table or to_unit not in table:
        raise ValueError("Unknown unit. Choose from: %s" % ", ".join(table))
    return value * table[from_unit] / table[to_unit]


def _convert_temperature(value, from_unit, to_unit):
    if from_unit not in TEMPERATURE or to_unit not in TEMPERATURE:
        raise ValueError("Unknown unit. Choose from: c, f, k")
    celsius = {"c": value, "f": (value - 32) * 5 / 9, "k": value - 273.15}[from_unit]
    return {"c": celsius, "f": celsius * 9 / 5 + 32, "k": celsius + 273.15}[to_unit]


def convert(category, value, from_unit, to_unit):
    category, from_unit, to_unit = category.lower(), from_unit.lower(), to_unit.lower()
    if category == "length":
        return _convert_table(value, from_unit, to_unit, LENGTH)
    if category == "weight":
        return _convert_table(value, from_unit, to_unit, WEIGHT)
    if category == "temperature":
        return _convert_temperature(value, from_unit, to_unit)
    raise ValueError("Unknown category. Choose from: length, weight, temperature")


if __name__ == "__main__":
    print("5 km in miles:", round(convert("length", 5, "km", "mile"), 3))
    print("100 C in F:", convert("temperature", 100, "c", "f"))
