#A
child_Price = 7.00
adult_Price = 11.00
senior_Price = 8.00
tuesday_Discount = 3.00
three_D_Charge = 2.50

name = input("Enter name: ")
age = int(input("Enter age: "))
day_of_week = input("Enter day of the week: ").strip().lower()
is_3d = input("Is the movie 3D? (Y/N): ").strip().lower()

if age <= 0 or age >= 120:
    print("Invalid age. Please enter a valid age between 0 and 120.")
elif age < 13:
    ticket_price = child_Price
elif age >= 65:
    ticket_price = senior_Price
else:
    ticket_price = adult_Price


print(f"\n--- Ticket for {name} ---")
print(f"Ticket type:   {'Child' if age < 13 else 'Senior' if age >= 65 else 'Adult'}")
print(f"Base price:    ${ticket_price:.2f}")
if day_of_week == "tuesday":
    ticket_price -= tuesday_Discount
    print(f"Tuesday deal:  -${tuesday_Discount:.2f}")
if is_3d == "y":
    ticket_price += three_D_Charge
    print(f"3D charge:     ${three_D_Charge:.2f}")
print(f"Total price:   ${ticket_price:.2f}")

#B
