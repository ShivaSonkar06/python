"""
Multi-Utility Toolkit - menu-driven entry point.

Run with:  python main.py

Reusable logic lives in the `toolkit` package; this file only contains the
user interface. The __name__ / __main__ check at the bottom makes sure the
menu starts only when the script is run directly, not when it is imported.
"""

from toolkit import (
    datetime_utils as dtu,
    math_utils as mu,
    random_utils as ru,
    uuid_utils as uu,
    file_ops as fo,
    unit_tools as ut,
    explorer as ex,
    logger_utils as lg,
)

SEP = "=" * 26
HANDLED_ERRORS = (ValueError, OSError, ZeroDivisionError, OverflowError, RuntimeError)


# ----------------------------------------------------------------- input helpers
def ask(prompt):
    return input(prompt).strip()


def ask_float(prompt):
    while True:
        try:
            return float(ask(prompt))
        except ValueError:
            print("Invalid number. Please try again.")


def ask_int(prompt):
    while True:
        try:
            return int(ask(prompt))
        except ValueError:
            print("Invalid whole number. Please try again.")


def submenu(title, items):
    """Show a numbered sub-menu; 'Back to Main Menu' is added as the last option."""
    back = len(items) + 1
    while True:
        print("\n%s:" % title)
        for number, (label, _) in enumerate(items, 1):
            print("%d. %s" % (number, label))
        print("%d. Back to Main Menu" % back)
        choice = ask("Enter your choice: ")
        if choice == str(back):
            return
        if choice.isdigit() and 1 <= int(choice) <= len(items):
            print()
            try:
                items[int(choice) - 1][1]()
            except HANDLED_ERRORS as error:
                print("Error:", error)
                lg.log_event("ERROR", "%s: %s" % (title, error))
            print(SEP)
        else:
            print("Invalid choice. Please try again.")


# ------------------------------------------------------------ 1. date and time
def dt_display():
    now = dtu.current_datetime()
    print("Current Date and Time: %s" % now)
    lg.log_event("DATETIME", "Current date and time: %s" % now)


def dt_difference():
    first = ask("Enter the first date (YYYY-MM-DD): ")
    second = ask("Enter the second date (YYYY-MM-DD): ")
    days = dtu.date_difference(first, second)
    print("Difference: %d days" % days)
    lg.log_event("DATETIME", "Difference between %s and %s = %d days" % (first, second, days))


def dt_format():
    date_text = ask("Enter a date (YYYY-MM-DD): ")
    fmt = ask("Enter a format (e.g. %d %B %Y, %A): ") or "%d %B %Y"
    result = dtu.format_date(date_text, fmt)
    print("Formatted Date: %s" % result)
    lg.log_event("DATETIME", "Formatted %s with '%s' = %s" % (date_text, fmt, result))


def dt_stopwatch():
    watch = dtu.Stopwatch()
    ask("Press Enter to start the stopwatch...")
    watch.start()
    ask("Stopwatch running... press Enter to stop.")
    elapsed = watch.stop()
    print("Elapsed Time: %.2f seconds" % elapsed)
    lg.log_event("DATETIME", "Stopwatch elapsed time: %.2f seconds" % elapsed)


def dt_countdown():
    seconds = ask_int("Enter countdown time (in seconds): ")
    dtu.countdown(seconds)
    lg.log_event("DATETIME", "Countdown of %d seconds completed" % seconds)


def dt_working_hours():
    start = ask("Enter start time (HH:MM, 24-hour): ")
    end = ask("Enter end time (HH:MM, 24-hour): ")
    hours = dtu.working_hours(start, end)
    print("Working Hours: %.2f" % hours)
    lg.log_event("DATETIME", "Working hours %s to %s = %.2f" % (start, end, hours))


def datetime_menu():
    submenu("Datetime and Time Operations", [
        ("Display current date and time", dt_display),
        ("Calculate difference between two dates/times", dt_difference),
        ("Format date into custom format", dt_format),
        ("Stopwatch", dt_stopwatch),
        ("Countdown Timer", dt_countdown),
        ("Calculate Working Hours", dt_working_hours),
    ])


# ------------------------------------------------------------ 2. mathematics
def math_factorial():
    n = ask_int("Enter a number: ")
    result = mu.factorial(n)
    print("Factorial: %d" % result)
    lg.log_event("MATH", "Factorial of %d = %d" % (n, result))


def math_compound_interest():
    principal = ask_float("Enter principal amount: ")
    rate = ask_float("Enter rate of interest (in %): ")
    years = ask_float("Enter time (in years): ")
    amount, interest = mu.compound_interest(principal, rate, years)
    print("Total Amount: %.2f" % amount)
    print("Compound Interest: %.2f" % interest)
    lg.log_event("MATH", "Compound interest P=%s R=%s T=%s -> amount %.2f, interest %.2f"
                 % (principal, rate, years, amount, interest))


def math_trigonometry():
    print("Functions: %s | logarithms: %s" % (", ".join(mu.TRIG_FUNCTIONS),
                                              ", ".join(mu.LOG_FUNCTIONS)))
    func = ask("Enter function: ").lower()
    if func in mu.LOG_FUNCTIONS:
        value = ask_float("Enter a positive number: ")
        result = mu.logarithm(func, value)
    else:
        unit = "ratio (-1 to 1)" if func.startswith("a") else "angle in degrees"
        value = ask_float("Enter %s: " % unit)
        result = mu.trigonometry(func, value)
    print("Result: %s(%s) = %s" % (func, value, result))
    lg.log_event("MATH", "%s(%s) = %s" % (func, value, result))


def math_area():
    shape = ask("Enter shape (circle, square, rectangle, triangle): ").lower()
    if shape == "circle":
        dims = [ask_float("Enter radius: ")]
    elif shape == "square":
        dims = [ask_float("Enter side length: ")]
    elif shape == "rectangle":
        dims = [ask_float("Enter length: "), ask_float("Enter width: ")]
    elif shape == "triangle":
        dims = [ask_float("Enter base: "), ask_float("Enter height: ")]
    else:
        raise ValueError("Unknown shape '%s'." % shape)
    result = mu.area(shape, *dims)
    print("Area of %s: %.2f" % (shape, result))
    lg.log_event("MATH", "Area of %s %s = %.2f" % (shape, dims, result))


def math_units():
    category = ask("Enter category (length, weight, temperature): ").lower()
    if category not in ut.CATEGORIES:
        raise ValueError("Unknown category '%s'." % category)
    print("Units: %s" % ", ".join(ut.CATEGORIES[category]))
    value = ask_float("Enter value: ")
    from_unit = ask("Convert from: ")
    to_unit = ask("Convert to: ")
    result = ut.convert(category, value, from_unit, to_unit)
    print("Result: %s %s = %.4f %s" % (value, from_unit, result, to_unit))
    lg.log_event("MATH", "Converted %s %s to %.4f %s" % (value, from_unit, result, to_unit))


def math_menu():
    submenu("Mathematical Operations", [
        ("Calculate Factorial", math_factorial),
        ("Solve Compound Interest", math_compound_interest),
        ("Trigonometric Calculations", math_trigonometry),
        ("Area of Geometric Shapes", math_area),
        ("Unit Conversions", math_units),
    ])


# ------------------------------------------------------------ 3. random data
def rnd_number():
    low = ask_int("Enter minimum value: ")
    high = ask_int("Enter maximum value: ")
    result = ru.random_number(low, high)
    print("Random Number: %d" % result)
    lg.log_event("RANDOM", "Random number between %d and %d = %d" % (low, high, result))


def rnd_list():
    size = ask_int("Enter list size: ")
    low = ask_int("Enter minimum value: ")
    high = ask_int("Enter maximum value: ")
    data = ru.random_list(size, low, high)
    sample = ru.random_sample(data, 3)
    print("Random List: %s" % data)
    print("Random Sample (up to 3 items): %s" % sample)
    lg.log_event("RANDOM", "Random list %s, sample %s" % (data, sample))


def rnd_password():
    length = ask_int("Enter password length: ")
    password = ru.random_password(length)
    print("Generated Password: %s" % password)
    lg.log_event("RANDOM", "Generated a password of length %d" % length)  # password is not logged


def rnd_otp():
    length = ask_int("Enter OTP length: ")
    otp = ru.random_otp(length)
    print("Generated OTP: %s" % otp)
    lg.log_event("RANDOM", "Generated an OTP of length %d" % length)  # OTP is not logged


def rnd_game():
    rounds = ask_int("Enter number of rounds: ")
    results, score, final = ru.dice_game(rounds)
    for line in results:
        print(line)
    print("Score -> Player 1: %d | Player 2: %d" % tuple(score))
    print(final)
    lg.log_event("RANDOM", "Dice game of %d rounds: %s (score %d-%d)"
                 % (rounds, final, score[0], score[1]))


def random_menu():
    submenu("Random Data Generation", [
        ("Generate Random Number", rnd_number),
        ("Generate Random List", rnd_list),
        ("Create Random Password", rnd_password),
        ("Generate Random OTP", rnd_otp),
        ("Dice Game Simulation", rnd_game),
    ])


# ------------------------------------------------------------ 4. UUID
def uuid_menu():
    print("\nGenerate Unique Identifiers:")
    value = uu.generate_uuid4()
    invoice = uu.generate_invoice_id()
    print("Generated UUID: %s" % value)
    print("Invoice ID: %s" % invoice)
    lg.log_event("UUID", "Generated UUID %s and invoice ID %s" % (value, invoice))
    print(SEP)


# ------------------------------------------------------------ 5. file operations
def file_create():
    name = ask("Enter file name: ")
    fo.create_file(name)
    print("File created successfully!")
    lg.log_event("FILE", "Created file %s" % name)


def file_write():
    name = ask("Enter file name: ")
    data = ask("Enter data to write: ")
    fo.write_file(name, data)
    print("Data written successfully!")
    lg.log_event("FILE", "Wrote %d characters to %s" % (len(data), name))


def file_read():
    name = ask("Enter file name: ")
    content = fo.read_file(name)
    print("File Content:")
    print(content)
    lg.log_event("FILE", "Read file %s" % name)


def file_append():
    name = ask("Enter file name: ")
    data = ask("Enter data to append: ")
    fo.append_file(name, data)
    print("Data appended successfully!")
    lg.log_event("FILE", "Appended %d characters to %s" % (len(data), name))


def file_menu():
    submenu("File Operations", [
        ("Create a new file", file_create),
        ("Write to a file", file_write),
        ("Read from a file", file_read),
        ("Append to a file", file_append),
    ])


# ------------------------------------------------------------ 6. dir() explorer
def explore_menu():
    print("\nExplore Module Attributes:")
    name = ask("Enter module name to explore: ")
    try:
        attributes = ex.explore_module(name)
    except ValueError as error:
        print("Error:", error)
        return
    print("Available Attributes in %s module:" % name)
    print(attributes)
    lg.log_event("DIR", "Explored module %s (%d attributes)" % (name, len(attributes)))
    print(SEP)


# ------------------------------------------------------------ main menu
MAIN_MENU = """
{sep}
Welcome to Multi-Utility Toolkit
{sep}
Choose an option:
1. Datetime and Time Operations
2. Mathematical Operations
3. Random Data Generation
4. Generate Unique Identifiers (UUID)
5. File Operations (Custom Module)
6. Explore Module Attributes (dir())
7. Exit
{sep}""".format(sep=SEP)


def main():
    actions = {
        "1": datetime_menu,
        "2": math_menu,
        "3": random_menu,
        "4": uuid_menu,
        "5": file_menu,
        "6": explore_menu,
    }
    lg.log_event("SESSION", "Toolkit started")
    try:
        while True:
            print(MAIN_MENU)
            choice = ask("Enter your choice: ")
            if choice == "7":
                break
            action = actions.get(choice)
            if action:
                action()
            else:
                print("Invalid choice. Please enter a number from 1 to 7.")
    except (EOFError, KeyboardInterrupt):
        print()
    lg.log_event("SESSION", "Toolkit closed")
    print(SEP)
    print("Thank you for using the Multi-Utility Toolkit!")
    print(SEP)


if __name__ == "__main__":
    main()
