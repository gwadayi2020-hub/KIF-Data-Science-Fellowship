thirty_days_of_python = " ".join(["Thirty", "Days", "Of", "Python"])
coding_for_all = " ".join(["Coding", "For", "All"])
print(thirty_days_of_python)
print(coding_for_all)

company = "Coding For All"
print(company)
print(len(company))
print(company.upper())
print(company.lower())
print(company.capitalize())
print(company.title())
print(company.swapcase())

# Slice off the first word and its following space
print(company[7:])

# find() returns -1 if "Coding" is not present
print(company.find("Coding") != -1)