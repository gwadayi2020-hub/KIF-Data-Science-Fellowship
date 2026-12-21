age = 25
height = 1.75
complex_number = 1 + 2j

base = float(input("Enter the base of the triangle: "))
triangle_height = float(input("Enter the height of the triangle: "))

area = 0.5 * base * triangle_height
print(f"The area of the triangle is {area}")

side_a = float(input("Enter side a: "))
side_b = float(input("Enter side b: "))
side_c = float(input("Enter side c: "))

perimeter = side_a + side_b + side_c
print(f"The perimeter of the triangle is {perimeter}")

# Rectangle area and perimeter
length = float(input("Enter the rectangle's length: "))
width = float(input("Enter the rectangle's width: "))

rectangle_area = length * width
rectangle_perimeter = 2 * (length + width)
print(f"Rectangle area: {rectangle_area}")
print(f"Rectangle perimeter: {rectangle_perimeter}")

# Circle area and circumference
radius = float(input("Enter the circle's radius: "))
pi = 3.14

circle_area = pi * radius * radius
circumference = 2 * pi * radius
print(f"Circle area: {circle_area}")
print(f"Circle circumference: {circumference}")

# Line y = 2x - 2
line_slope = 2
x_intercept = 1  # Set y to 0
y_intercept = -2  # Set x to 0
print(f"Slope of y = 2x - 2: {line_slope}")
print(f"x-intercept: {x_intercept}")
print(f"y-intercept: {y_intercept}")

# Slope and Euclidean distance between (2, 2) and (6, 10)
x1, y1 = 2, 2
x2, y2 = 6, 10

point_slope = (y2 - y1) / (x2 - x1)
distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
print(f"Slope between the points: {point_slope}")
print(f"Euclidean distance between the points: {distance}")

# Compare the slopes
if line_slope == point_slope:
    print("The slopes are equal.")
else:
    print("The slopes are different.")

# Evaluate y = x^2 + 6x + 9 for different x values
for x in [-5, -4, -3, -2, 0]:
    y = x**2 + 6 * x + 9
    print(f"When x = {x}, y = {y}")

# Lengths and a falsy comparison
print(f"Length of python: {len('python')}")
print(f"Length of dragon: {len('dragon')}")
print(f"Lengths are different: {len('python') != len('dragon')}")

# Check whether "on" appears in both words
print("'on' is in both words:", "on" in "python" and "on" in "dragon")

# Check whether "jargon" appears in the sentence
sentence = "I hope this course is not full of jargon."
print("'jargon' is in the sentence:", "jargon" in sentence)

# Check whether "on" is absent from both words
print("'on' is absent from both words:",
      "on" not in "dragon" and "on" not in "python")

# Convert the length of "python" to float and then to string
python_length = len("python")
length_as_float = float(python_length)
length_as_string = str(length_as_float)
print(length_as_string)

# Check whether a number is even
number = int(input("Enter a number to check if it is even: "))
print(f"{number} is even:", number % 2 == 0)

# Check floor division and type equality
print(7 // 3 == int(2.7))
print(type("10") == type(10))

# int() cannot parse "9.8" directly; convert through float first
print(int(float("9.8")) == 10)

# Calculate pay
hours = float(input("Enter hours worked: "))
rate_per_hour = float(input("Enter rate per hour: "))
pay = hours * rate_per_hour
print(f"Pay: {pay}")

age = int(input("Enter your age in years: "))
years_remaining = max(0, 100 - age)
seconds_remaining = years_remaining * 365 * 24 * 60 * 60

print(f"You could live approximately {seconds_remaining} more seconds.")

for number in range(1, 6):
    print(number, 1, number, number**2, number**3)

