# Keep only negative numbers and zero
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
negative_and_zero = [number for number in numbers if number <= 0]
print(negative_and_zero)

# Flatten a list of lists
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flattened = [item for sublist in list_of_lists for item in sublist]
print(flattened)

# Create tuples containing powers of each number
powers = [
    (number, number**0, number**1, number**2, number**3, number**4, number**5)
    for number in range(11)
]
print(powers)

# Transform country and city data
countries = [
    [("Finland", "Helsinki")],
    [("Sweden", "Stockholm")],
    [("Norway", "Oslo")],
]

country_city_list = [
    [country.upper(), country[:3].upper(), city.upper()]
    for group in countries
    for country, city in group
]
print(country_city_list)

# Convert country and city data to dictionaries
country_city_dicts = [
    {"country": country.upper(), "city": city.upper()}
    for group in countries
    for country, city in group
]
print(country_city_dicts)

# Join names into full-name strings
names = [
    [("Asabeneh", "Yetayeh")],
    [("David", "Smith")],
    [("Donald", "Trump")],
    [("Bill", "Gates")],
]
full_names = [
    f"{first_name} {last_name}"
    for group in names
    for first_name, last_name in group
]
print(full_names)

# Linear equation helpers: slope between two points, and y-intercept
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
y_intercept = lambda x, y, m: y - m * x

print("Slope:", slope(1, 2, 3, 6))
print("Y-intercept:", y_intercept(1, 2, 2))