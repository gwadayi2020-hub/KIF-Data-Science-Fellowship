from collections import Counter
from functools import reduce
from pathlib import Path
import sys

# Make the project root available for importing the data files
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

# Examples for Levels 1 and 2
countries = ["Estonia", "Finland", "Sweden", "Denmark", "Norway", "Iceland"]
names = ["Asabeneh", "Lidiya", "Ermias", "Abraham"]
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# map transforms each item; filter selects items that pass a condition;
# reduce combines all items into one result.
#
# A higher-order function takes or returns another function.
# A closure is a function that remembers variables from its enclosing scope.
# A decorator is a function that wraps another function to extend its behavior.

# Define callbacks before using map, filter, or reduce
def to_uppercase(value):
    return value.upper()


def square(number):
    return number**2


def contains_land(country):
    return "land" in country.lower()


def has_six_characters(country):
    return len(country) == 6


def has_at_least_six_characters(country):
    return len(country) >= 6


def starts_with_e(country):
    return country.startswith("E")


def is_string(value):
    return isinstance(value, str)


# Level 1: Print each item using for loops
for country in countries:
    print(country)

for name in names:
    print(name)

for number in numbers:
    print(number)

# Level 2: Use map
print("Uppercase countries:", list(map(to_uppercase, countries)))
print("Squared numbers:", list(map(square, numbers)))
print("Uppercase names:", list(map(to_uppercase, names)))

# Use filter
print("Countries containing 'land':", list(filter(contains_land, countries)))
print("Countries with six characters:", list(filter(has_six_characters, countries)))
print(
    "Countries with six or more characters:",
    list(filter(has_at_least_six_characters, countries)),
)
print("Countries starting with E:", list(filter(starts_with_e, countries)))

# Chain map and filter
mapped_then_filtered = list(
    filter(lambda country: country.startswith("E"), map(to_uppercase, countries))
)
print("Chained map and filter:", mapped_then_filtered)


def get_string_lists(items):
    return list(filter(is_string, items))


print("String items:", get_string_lists(["Python", 10, "Java", True]))

# Use reduce to sum numbers
print("Sum of numbers:", reduce(lambda total, number: total + number, numbers))

# Use reduce to join country names into the requested sentence
countries_text = reduce(lambda result, country: f"{result}, {country}", countries[:-1])
sentence = f"{countries_text}, and {countries[-1]} are north European countries"
print(sentence)


def categorize_countries(country_list, pattern):
    """Return country names containing the given pattern, ignoring case."""
    return [
        country for country in country_list
        if pattern.lower() in country.lower()
    ]


def count_countries_by_first_letter(country_list):
    counts = {}
    for country in country_list:
        first_letter = country[0].upper()
        counts[first_letter] = counts.get(first_letter, 0) + 1
    return counts


# Load the full country list and country data for Level 3
from data.countries import countries as all_countries
from data.countries_data import countries_data


def get_first_ten_countries():
    return all_countries[:10]


def get_last_ten_countries():
    return all_countries[-10:]


print("Countries containing 'stan':", categorize_countries(all_countries, "stan"))
print("Country counts by starting letter:", count_countries_by_first_letter(all_countries))
print("First ten countries:", get_first_ten_countries())
print("Last ten countries:", get_last_ten_countries())

# Sort country data by name, capital, and population
print(
    "Countries sorted by name:",
    [country["name"] for country in sorted(countries_data, key=lambda item: item["name"])],
)
print(
    "Countries sorted by capital:",
    [country["name"] for country in sorted(
        countries_data, key=lambda item: item.get("capital") or ""
    )],
)
print(
    "Countries sorted by population:",
    [country["name"] for country in sorted(
        countries_data, key=lambda item: item["population"]
    )],
)

# Rank languages by the number of countries where they are spoken
language_counts = Counter(
    language
    for country in countries_data
    for language in country["languages"]
)
print("Ten most spoken languages by location:", language_counts.most_common(10))

# Ten most populated countries
most_populated = sorted(
    countries_data,
    key=lambda country: country["population"],
    reverse=True,
)[:10]
print(
    "Ten most populated countries:",
    [(country["name"], country["population"]) for country in most_populated],
)