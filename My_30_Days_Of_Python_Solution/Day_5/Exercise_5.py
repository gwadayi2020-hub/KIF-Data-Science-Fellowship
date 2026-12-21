# Empty list
empty_list = []

# List with more than five items
items = ["pen", "book", "phone", "bag", "cup", "keys"]
print("Items:", items)
print("Number of items:", len(items))
print("First item:", items[0])
print("Middle item:", items[len(items) // 2])
print("Last item:", items[-1])

# Mixed data types
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))
marital_status = input("Enter your marital status: ")
address = input("Enter your address: ")

mixed_data_types = [name, age, height, marital_status, address]
print("Mixed data types:", mixed_data_types)

# Companies
it_companies = [
    "Facebook", "Google", "Microsoft", "Apple",
    "IBM", "Oracle", "Amazon"
]
print("Companies:", it_companies)
print("Number of companies:", len(it_companies))
print("First company:", it_companies[0])
print("Middle company:", it_companies[len(it_companies) // 2])
print("Last company:", it_companies[-1])

# Modify a company
it_companies[0] = "Meta"
print("Companies after modification:", it_companies)

# Add a company to the end and insert one in the middle
it_companies.append("Nvidia")
it_companies.insert(len(it_companies) // 2, "Intel")
print("After adding companies:", it_companies)

# Change a company name to uppercase (not IBM)
it_companies[it_companies.index("Google")] = "GOOGLE"
print("After uppercasing Google:", it_companies)

# Join the companies and check whether a company exists
print("#;  ".join(it_companies))
print("Microsoft" in it_companies)

# Sort alphabetically, then reverse to descending order
it_companies.sort()
it_companies.reverse()
print("Descending order:", it_companies)

# Slice the first three and last three companies
print("First three:", it_companies[:3])
print("Last three:", it_companies[-3:])

# Slice the middle company (or two middle companies for an even-sized list)
middle_start = (len(it_companies) - 1) // 2
middle_end = len(it_companies) // 2 + 1
print("Middle company or companies:", it_companies[middle_start:middle_end])

# Remove the first company
it_companies.pop(0)
print("After removing the first company:", it_companies)

# Remove the middle company or companies
middle_start = (len(it_companies) - 1) // 2
middle_end = len(it_companies) // 2 + 1
del it_companies[middle_start:middle_end]
print("After removing the middle company or companies:", it_companies)

# Remove the last company
it_companies.pop()
print("After removing the last company:", it_companies)

# Remove all companies, then destroy the list variable
it_companies.clear()
print("After clearing the list:", it_companies)
del it_companies

# Join the front-end and back-end lists
front_end = ["HTML", "CSS", "JS", "React", "Redux"]
back_end = ["Node", "Express", "MongoDB"]
joined_list = front_end + back_end
print("Joined list:", joined_list)

# Copy the joined list and add Python and SQL after Redux
full_stack = joined_list.copy()
redux_index = full_stack.index("Redux")
full_stack[redux_index + 1:redux_index + 1] = ["Python", "SQL"]
print("Full stack:", full_stack)

# Age calculations
ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()

min_age = min(ages)
max_age = max(ages)
print("Sorted ages:", ages)
print("Minimum age:", min_age)
print("Maximum age:", max_age)

ages.extend([min_age, max_age])
ages.sort()

middle = len(ages) // 2
if len(ages) % 2 == 0:
    median_age = (ages[middle - 1] + ages[middle]) / 2
else:
    median_age = ages[middle]

average_age = sum(ages) / len(ages)
age_range = max_age - min_age

print("Ages after adding min and max:", ages)
print("Median age:", median_age)
print("Average age:", average_age)
print("Age range:", age_range)
print("Absolute differences:", abs(min_age - average_age), abs(max_age - average_age))

# Country list: find the middle country and split into two halves
countries = ["China", "Russia", "USA", "Finland", "Sweden", "Norway", "Denmark"]

middle = len(countries) // 2
middle_countries = countries[middle:middle + 1] if len(countries) % 2 else countries[middle - 1:middle + 1]
print("Middle country or countries:", middle_countries)

split_point = (len(countries) + 1) // 2
first_half = countries[:split_point]
second_half = countries[split_point:]
print("First half:", first_half)
print("Second half:", second_half)

# Unpack the first three countries and the remaining countries
china, russia, usa, *scandic_countries = countries
print(china, russia, usa)
print("Scandic countries:", scandic_countries)