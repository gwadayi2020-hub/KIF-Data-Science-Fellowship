from collections import Counter
from pathlib import Path
import sys

# Make the project root available for importing the data files
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

# Level 1: Iterate from 0 to 10
for number in range(11):
    print(number, end=" ")
print()

number = 0
while number <= 10:
    print(number, end=" ")
    number += 1
print()

# Iterate from 10 to 0
for number in range(10, -1, -1):
    print(number, end=" ")
print()

number = 10
while number >= 0:
    print(number, end=" ")
    number -= 1
print()

# Print a triangle
for number in range(1, 8):
    print("#" * number)

# Print an 8-by-8 grid using nested loops
for row in range(8):
    for column in range(8):
        print("#", end=" ")
    print()

# Print squares from 0 to 10
for number in range(11):
    print(f"{number} x {number} = {number ** 2}")

# Iterate through a list
languages = ["Python", "Numpy", "Pandas", "Django", "Flask"]
for language in languages:
    print(language)

# Print even numbers from 0 to 100
for number in range(0, 101, 2):
    print(number, end=" ")
print()

# Print odd numbers from 0 to 100
for number in range(1, 101, 2):
    print(number, end=" ")
print()

# Level 2: Sum numbers from 0 to 100
total = 0
for number in range(101):
    total += number
print("The sum of all numbers is", total)

even_sum = 0
odd_sum = 0
for number in range(101):
    if number % 2 == 0:
        even_sum += number
    else:
        odd_sum += number

print("The sum of all evens is", even_sum)
print("The sum of all odds is", odd_sum)

# Level 3: Import and process the country datasets
from data.countries import countries
from data.countries_data import countries_data

# Countries containing "land"
land_countries = [country for country in countries if "land" in country.lower()]
print("Countries containing 'land':", land_countries)

# Reverse the fruit list using a loop
fruits = ["banana", "orange", "mango", "lemon"]
reversed_fruits = []

for index in range(len(fruits) - 1, -1, -1):
    reversed_fruits.append(fruits[index])

print("Reversed fruits:", reversed_fruits)

# Count the distinct languages and rank them by how many countries use them
language_counts = Counter(
    language
    for country in countries_data
    for language in country["languages"]
)

print("Total number of distinct languages:", len(language_counts))
print("Ten most common languages (by number of countries):")
for language, country_count in language_counts.most_common(10):
    print(f"{language}: {country_count} countries")

# Find the ten most populated countries
most_populated = sorted(
    countries_data,
    key=lambda country: country["population"],
    reverse=True,
)[:10]

print("Ten most populated countries:")
for country in most_populated:
    print(f'{country["name"]}: {country["population"]:,}')