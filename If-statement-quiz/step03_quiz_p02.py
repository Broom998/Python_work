Age = int(input("Enter Age: "))
if Age < 12:
    print("Ticket price: $5")
elif Age >= 65:
    print("Ticket price: $6")
else:
    print("Ticket price: $10")