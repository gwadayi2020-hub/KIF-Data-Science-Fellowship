# Level 1: Driving age
age = int(input("Enter your age: "))
if age >= 18:
    print("You are old enough to drive.")
else:
    years_left = 18 - age
    print(f"You need {years_left} more {'year' if years_left == 1 else 'years'} to learn to drive.")

# Compare your age with my_age
my_age = 30  # Change this value to your age
your_age = int(input("Enter your age: "))

if your_age > my_age:
    difference = your_age - my_age
    print(f"You are {difference} year{'s' if difference != 1 else ''} older than me.")
elif your_age < my_age:
    difference = my_age - your_age
    print(f"I am {difference} year{'s' if difference != 1 else ''} older than you.")
else:
    print("We are the same age.")

# Compare two numbers
a = float(input("Enter number one: "))
b = float(input("Enter number two: "))

if a > b:
    print(f"{a:g} is greater than {b:g}")
elif a < b:
    print(f"{a:g} is smaller than {b:g}")
else:
    print(f"{a:g} is equal to {b:g}")

# Level 2: Student grade
score = float(input("Enter the student's score (0-100): "))

if 90 <= score <= 100:
    grade = "A"
elif 80 <= score < 90:
    grade = "B"
elif 70 <= score < 80:
    grade = "C"
elif 60 <= score < 70:
    grade = "D"
elif 0 <= score < 60:
    grade = "F"
else:
    grade = None

if grade is None:
    print("Score must be between 0 and 100.")
else:
    print(f"Grade: {grade}")

# Determine the season
month = input("Enter a month: ").strip().lower()

seasons = {
    "autumn": {"september", "october", "november"},
    "winter": {"december", "january", "february"},
    "spring": {"march", "april", "may"},
    "summer": {"june", "july", "august"},
}

for season, months in seasons.items():
    if month in months:
        print(f"The season is {season.title()}.")
        break
else:
    print("That is not a valid month.")

# Check whether a fruit is already in the list
fruits = ["banana", "orange", "mango", "lemon"]
fruit = input("Enter a fruit: ").strip().lower()

if fruit in fruits:
    print("That fruit already exists in the list.")
else:
    fruits.append(fruit)
    print("Updated fruit list:", fruits)

# Level 3: Person dictionary
person = {
    "first_name": "Asabeneh",
    "last_name": "Yetayeh",
    "age": 250,
    "country": "Finland",
    "is_married": True,
    "skills": ["JavaScript", "React", "Node", "MongoDB", "Python"],
    "address": {
        "street": "Space street",
        "zipcode": "02210",
    },
}

skills = person.get("skills", [])

if skills:
    print("Middle skill:", skills[len(skills) // 2])

print("Has Python skill:", "Python" in skills)

if {"React", "Node", "MongoDB"}.issubset(skills):
    print("He is a fullstack developer.")
elif {"Node", "Python", "MongoDB"}.issubset(skills):
    print("He is a backend developer.")
elif {"JavaScript", "React"}.issubset(skills):
    print("He is a front end developer.")
else:
    print("Unknown title.")

if person["is_married"] and person["country"] == "Finland":
    print(
        f'{person["first_name"]} {person["last_name"]} '
        f'lives in {person["country"]} and is married.'
    )