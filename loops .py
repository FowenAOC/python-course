fruits = ["mango", "banana", "orange"]
for fruit in fruits:
    print(fruit)

# 1-10
for i in range(1, 11):
    print(i)

# even numbers
for i in range(2, 21, 2):
    print(i)

# from 10-1
for i in range(10, 0, -1):
    print(i)

    # total and average
    total = 0
    for i in range(1, 6):
        number = int(input(f"Enter number {i}: "))
        total = total + number

    average = total / 5 
    print("Total:", total)
    print("Average:", average)

    
    

