# logical operators  = evaluate multiple conditions (or, and, not)
#                       or =  atleast one condition must be True
#                      and = both conditions must be True
#                      not = inverts/reverses the condition(not false, not true)

# and 

temp = -5
is_sunny = True

if temp >= 28 and is_sunny:
    print("it is hot outside")
    print("it is sunny")
elif temp <= 0 and is_sunny:
    print("it is cold outside")
    print("it is sunny")
elif temp >= 28 and not is_sunny:
    print("it is warm outside")
    print("it is cloudy")



name = input("Enter your full name: ")

result = len(name)
print(result)

results = name.find("n")
print(results)



    


                      
