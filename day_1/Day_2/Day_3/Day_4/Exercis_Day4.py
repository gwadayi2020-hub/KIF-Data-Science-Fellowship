print("Coding For All".replace("Coding", "Python"))
print("Python for Everyone".replace("Everyone", "All"))
print("Coding For All".split(" "))
print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(", "))

text = "Coding For All"
print(text[0])       # Character at index 0
print(len(text) - 1) # Last index
print(repr(text[10]))  # Character at index 10 (a space)

print("".join(word[0] for word in "Python For Everyone".split()))  # PFE
print("".join(word[0] for word in "Coding For All".split()))      # CFA
print(text.index("C"))

text = "Coding For All"
print(text.index("F"))

print("Coding For All People".rfind("l"))

sentence = (
    "You cannot end a sentence with because because because "
    "is a conjunction"
)
first_because = sentence.find("because")
last_because = sentence.rindex("because")

print(first_because)
print(last_because)

# Slice out the three repeated occurrences of "because"
phrase_end = sentence.index(" is a conjunction")
print(sentence[first_because:phrase_end])

# The first-occurrence position, repeated as requested
print(sentence.index("because"))

print(text.startswith("Coding"))  # True
print(text.endswith("coding"))    # False; matching is case-sensitive

spaced_text = "   Coding For All      "
print(spaced_text.strip())

print("30DaysOfPython".isidentifier())       # False
print("thirty_days_of_python".isidentifier())  # True

libraries = ["Django", "Flask", "Bottle", "Pyramid", "Falcon"]
print(" # ".join(libraries))

print("I am enjoying this challenge.\nI just wonder what is next.")

# Display columns separated by tabs
print("Name\t\tAge\tCountry\tCity")
print("Asabeneh\t250\tNigeria\tAbuja")

# Format the circle area
radius = 10
area = 3.14 * radius**2
print("The area of a circle with radius {} is {:.0f} meters square.".format(radius, area))

# Format arithmetic results
a, b = 8, 6
print("{} + {} = {}".format(a, b, a + b))
print("{} - {} = {}".format(a, b, a - b))
print("{} * {} = {}".format(a, b, a * b))
print("{} / {} = {:.2f}".format(a, b, a / b))
print("{} % {} = {}".format(a, b, a % b))
print("{} // {} = {}".format(a, b, a // b))
print("{} ** {} = {}".format(a, b, a**b))