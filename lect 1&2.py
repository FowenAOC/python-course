name = input("Enter student name: ")
subjects = 3
total = 0

for i in range(1, subjects + 1):
    marks = int(input(f"Enter marks for subject {i}: "))

    while marks  < 0 or marks > 100:
        print("Invalid! Marks must be 0 to 100.")
        marks = int(input(f"Enter marks for subject {i} again: "))

    total = total + marks

average = total / subjects

print("\n---RESULTS---")
print("Name:", name) 
print("Total:", total)  
print("Average:", round(average, 1)) 

if average >= 80:
    print("Grade: A")
elif average >= 70:
    print("Grade: B")
elif average >= 60:
    print("Grade: C")
elif average >= 50:
    print("Grade: D")
else:
    print("Grade: F")


