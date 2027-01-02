# Error handling

# try:
#   age = int(input("Enter your age: "))
#   print("Next year you will be", age + 1)
# except ValueError:
 #   print("Please type a number, like 20.")


# try:
  
# with open ("marks.txt", "r") as file:
#        print(file.read())
#except FileNotFoundError:
# print("That file does not exist yet. please check the file name and try again.")


  # handling several errors

#try:
 #   a = int(input("First number: "))
 #   b = int(input("Second number: "))
  #  print(a / b)
  #  print(f"{a / b:.2f}")
#except ValueError:
 #   print("Please enter valid numbers.")
#except ZeroDivisionError:
# print("Second number cannot be 0.")


# else and finally

try:
    number = int(input("Enter the number: "))
except ValueError:
    print("please enter a valid number.")
else:
    print("Double of the number is", number * 2)
finally:
    print("Done processing the number.")

# asking until the input is correct

