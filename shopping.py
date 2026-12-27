n = int(input("how many items did you buy? "))
total = 0
for item in range(1, n + 1):
    
    price = 0
    while price <= 0:
        price = int(input("Enter price for item " + str(item) + ": "))
        if price <= 0:
            print("invalid! price must be above 0.")
    total = price + total    

if total > 100:
    print("Big spender")
elif total >= 50 and total <= 100:
    print("Normal")
else:
    print("Saving money")
         

     
    
