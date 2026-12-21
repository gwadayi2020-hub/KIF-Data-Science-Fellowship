# Create and populate the dog dictionary
dog = {}
dog["name"] = "Buddy"
dog["color"] = "brown"
dog["breed"] = "Labrador"
dog["legs"] = 4
dog["age"] = 3
print("Dog:", dog)

# Create and populate the student dictionary
student = {
    "first_name": "Alex",
    "last_name": "Morgan",
    "gender": "Other",
    "age": 20,
    "marital status": "Single",
    "skills": ["Python", "Problem solving"],
    "country": "Nigeria",
    "city": "Abuja",
    "address": "Example address",
}

print("Student:", student)
print("Student dictionary length:", len(student))
print("Skills:", student["skills"])
print("Skills data type:", type(student["skills"]))

# Add skills
student["skills"].extend(["Communication", "Git"])
print("Updated skills:", student["skills"])

print("Keys:", list(student.keys()))
print("Values:", list(student.values()))
print("Items as tuples:", list(student.items()))

# Delete one item, then delete the dog dictionary
del student["address"]
del dog