marks = 65
if marks >= 80:
    print("Distiction")
elif marks >= 50:
    print("Pass")
else:
    print("Fail")

password = ""
while password != "python123":   
    password = input("Enter password: ")
print("Access granted")

age = 5
if age < 13:
    print("Child")
elif age >= 13 and age <= 19:
    print("Teenager")
else:
    print("Adult")

for i in range(1, 11):
    print(i)

count = 1
while count <= 3:
    print("hello")
    count = count + 1

total = 0
for student in range(1, 4):
    marks = -1
    while marks < 0 or marks > 100:
        marks = int(input("Enter marks for students " + str(student) + ": "))
        if marks < 0 or marks > 100:
            print("invalid! ENTER 0 to 100. ")

    if marks >= 80:
       print("Distiction")
    elif marks >= 50:
         print("Pass")
    else:
        print ("Fail")

    total = total + marks
print("Total:", total)
print("Average:", total/3)

            
        
            
        
            
