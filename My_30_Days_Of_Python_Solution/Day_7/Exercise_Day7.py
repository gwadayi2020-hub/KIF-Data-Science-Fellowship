# Starting sets and list
it_companies = {"Facebook", "Google", "Microsoft", "Apple", "IBM", "Oracle", "Amazon"}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

# Level 1
print("Number of IT companies:", len(it_companies))

it_companies.add("Twitter")
it_companies.update({"Nvidia", "Intel", "Adobe"})
print("After adding companies:", it_companies)

it_companies.remove("IBM")
print("After removing IBM:", it_companies)

# remove() raises KeyError if the item is missing; discard() does nothing.
it_companies.discard("Nonexistent Company")

# Level 2
print("A union B:", A.union(B))
print("A intersection B:", A.intersection(B))
print("A is a subset of B:", A.issubset(B))
print("A and B are disjoint:", A.isdisjoint(B))
print("A joined with B:", A | B)
print("B joined with A:", B | A)
print("Symmetric difference:", A.symmetric_difference(B))

# Delete the sets after completing their operations
del A, B

# Level 3
age_set = set(age)
print("Age list length:", len(age))
print("Age set length:", len(age_set))
print("The list is bigger:", len(age) > len(age_set))

# Data type differences:
# String: ordered, immutable sequence of characters.
# List: ordered, mutable sequence; duplicates are allowed.
# Tuple: ordered, immutable sequence; duplicates are allowed.
# Set: unordered collection of unique items; it is mutable.

sentence = "I am a teacher and I love to inspire and teach people."
unique_words = set(sentence.split())
print("Unique words:", unique_words)
print("Number of unique words:", len(unique_words))