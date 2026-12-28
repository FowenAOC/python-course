# simple student marks managment system

def get_average(marks):
    return(sum(marks)) / len(marks)
def grade(average):
    if average >= 50:
        return "pass"
    else:
        return "fail"

students = {}
students["ali"] = [70, 80, 90]
students["fowen"] = [30, 45, 40]

for name, marks in students.items():
    average = get_average(marks)
    result = grade(average)
    print(f"{name}: total {sum(marks)}, average {average:.1f}, {grade(average)}")

def add_student(name, marks):
    students[name] = marks

students = {}
students["john"] = [60, 70, 80]
students["anna"] = [45, 46, 70]
students["aye"] = [60, 76, 45]
students["abio"] = [45, 34, 70]
students["monica"] = [56, 47, 47]


for name, marks in students.items():
    average = get_average(marks)
    print(f"{name}: total {sum(marks)}, average {average:.1f}, {grade(average)}")

# adding a student from the keyboard

def add_student(students):
    name = input("student name: ")
    marks = []
    for number in range(1, 4):
        mark = int(input(f"Mark {number}: "))
        marks.append(mark)
    students[name] = marks
    print(name, "added")
add_student(students)
for name, marks in students.items():
    average = get_average(marks)
    print(f"{name}: total {sum(marks)}, average {average:.1f}, {grade(average)}")

# seaching for a student

def search_student(students):
    name = input("search name: ").lower()
    if name in students:
        marks = students[name]
        average = get_average(marks)
        print(f"{name}: total {sum(marks)}, average {average:.1f}, {grade(average)}")
    else:
        print(name, "not found")
search_student(students)


    
    
