# Error handling calculator excercise


try:
    a = float(input("Enter first number: "))
    b = float(input("Enter the second number: "))
    operation = input("Enter the operation (+, -, *, /):")
    if operation == "+":
        print(a + b)
    elif operation == "-":
        print(a -b)
    elif operation == "*":
        print(a * b)
    elif operation == "/":
        print(a / b)
        print(f"{a / b:.2f}")
    else:
        raise KeyError(operation)
except ZeroDivisionError:
    print("second number cannot be 0.")
except ValueError:
    print("please enter valid numbers.")
except KeyError:
    print("invalid operation. use +, -, *, or /.")
finally:
    print("Done processing calculation.")



