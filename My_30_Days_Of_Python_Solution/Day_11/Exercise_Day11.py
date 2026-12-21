from cmath import sqrt
from numbers import Real


def add_two_numbers(number_one, number_two):
    return number_one + number_two


def area_of_circle(radius):
    pi = 3.141592653589793
    return pi * radius * radius


def add_all_nums(*args):
    if not all(isinstance(value, Real) and not isinstance(value, bool) for value in args):
        raise TypeError("All arguments must be numbers.")
    return sum(args)


def convert_celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def check_season(month):
    month = month.strip().lower()
    seasons = {
        "autumn": {"september", "october", "november"},
        "winter": {"december", "january", "february"},
        "spring": {"march", "april", "may"},
        "summer": {"june", "july", "august"},
    }

    for season, months in seasons.items():
        if month in months:
            return season.title()

    raise ValueError("Enter a valid month.")


def calculate_slope(x1, y1, x2, y2):
    if x2 == x1:
        raise ValueError("The slope is undefined when x1 and x2 are equal.")
    return (y2 - y1) / (x2 - x1)


def solve_quadratic_eqn(a, b, c):
    if a == 0:
        raise ValueError("This is not a quadratic equation because a cannot be zero.")

    discriminant = b**2 - 4 * a * c
    root_one = (-b + sqrt(discriminant)) / (2 * a)
    root_two = (-b - sqrt(discriminant)) / (2 * a)
    return root_one, root_two


def print_list(items):
    for item in items:
        print(item)


def reverse_list(items):
    reversed_items = []
    for index in range(len(items) - 1, -1, -1):
        reversed_items.append(items[index])
    return reversed_items


def capitalize_list_items(items):
    if not all(isinstance(item, str) for item in items):
        raise TypeError("All list items must be strings.")
    return [item.capitalize() for item in items]


# Examples
print(add_two_numbers(3, 5))
print(area_of_circle(3))
print(add_all_nums(1, 2, 3, 4))
print(convert_celsius_to_fahrenheit(25))
print(check_season("March"))
print(calculate_slope(2, 2, 6, 10))
print(solve_quadratic_eqn(1, -3, 2))
print(reverse_list([1, 2, 3, 4, 5]))
print(reverse_list(["A", "B", "C"]))
print(capitalize_list_items(["python", "coding"]))