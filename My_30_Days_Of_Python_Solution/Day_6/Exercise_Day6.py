# Level 1
empty_tuple = ()

brothers = ("Alex", "Jordan")
sisters = ("Taylor", "Morgan")

siblings = brothers + sisters
print("Siblings:", siblings)
print("Number of siblings:", len(siblings))

father = "Chris"
mother = "Jamie"
family_members = siblings + (father, mother)
print("Family members:", family_members)

# Level 2
*family_siblings, family_father, family_mother = family_members
print("Siblings:", family_siblings)
print("Parents:", family_father, family_mother)

fruits = ("apple", "banana", "orange")
vegetables = ("carrot", "spinach", "pepper")
animal_products = ("milk", "cheese", "eggs")

food_stuff_tp = fruits + vegetables + animal_products
food_stuff_lt = list(food_stuff_tp)

middle = len(food_stuff_lt) // 2
if len(food_stuff_lt) % 2 == 0:
    print("Middle items:", food_stuff_lt[middle - 1:middle + 1])
else:
    print("Middle item:", food_stuff_lt[middle])

print("First three:", food_stuff_lt[:3])
print("Last three:", food_stuff_lt[-3:])

del food_stuff_tp

nordic_countries = ("Denmark", "Finland", "Iceland", "Norway", "Sweden")
print("'Estonia' is Nordic:", "Estonia" in nordic_countries)
print("'Iceland' is Nordic:", "Iceland" in nordic_countries)