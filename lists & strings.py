# LISTS
# INDEX

fruits = ["mango", "banana", "orange"]
print(fruits[0])
print(fruits[2])
print(fruits[-1])

for i in range(len(fruits)):
    print(i, fruits[i])
# SLICING
nums = [10, 20, 30, 40, 50]
print(nums[1:4])
print(nums[:2])
print(nums[2:])
print(len(nums))
print(max(nums))
print(min(nums))
print(sum(nums))
print(30 in nums)
nums.sort()
nums.reverse

# STRINGS
first = "Owen"
last = "Ahereza"
print(first + " " + last)
print("ah" * 3)
print(f"Hello {first}, you are {19} years old")

text = " Hello Uganda "
print(text.upper())
print(text.lower())
print(text.strip())
print(text.title())
print(text.replace("Uganda ", "Kampala"))
print(text.count("l"))
print(text.find("U"))


# lists and strings combined

name = input("Enter your full name: ")
parts = name.split()
print("Number of names:", len(parts))
print("First letters:", name[0])

vowels = 0
for letters in name.lower():
    if letters in "aeiou":
        vowels = vowels + 1
print("Vowels:", vowels)       






