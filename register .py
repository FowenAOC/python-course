# tuple
terms = ("term1", "term2", "term3")
# dictionary
students = {"Ali": 60, "Fowen": 80, "john": 75}
students["anna"] = 90

for name, score in students.items():
    print(name, "got", score)

# sets 

subjects = {"math", "english", "python", "math"}
for subject in subjects:
    print (subject)

print(len(terms))
print(len(students))
print(len(subjects))
