price = {"bread": 5000, "milk": 2000, "sugar": 4500}

item = input("Enter item: ").lower()

if item in price:
    print("price: UGX", price[item])
else:
    print("item not available")

fruits = {"mango": 500, "banana": 200}
fruits["banana"] = 300
fruits["orange"] = 700

print(fruits["banana"])
print(len(fruits))

marks = {"Ali": 60, "fowen": 80, "john": 75}
marks["Ali"] = 80
marks["john"] = 50
marks["fowen"] = 65

print(marks["Ali"])
print(marks["john"])
print(marks["fowen"])
print(len(marks))

# loops in dictionary

for name, score in marks.items():
    print(name, "got", score)

# part b tuples

days = ("Monday", "Tuesday", "Wednesday",)
print(days[0])
print(len(days))

# days[0] = "sunday"
print(days[0])

# part c sets

courses = {"python", "java", "c++", "SQL"}
print(len(courses))

courses.add("networking")
courses.remove("c++")
print(courses)

numbers = {5, 2, 3, 5, 2}
print(len(numbers))

# loops in sets

subjects = {"math","english","python"}
for subject in subjects:
    print(subject)
