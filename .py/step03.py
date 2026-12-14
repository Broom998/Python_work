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
ZONE1_RATE = 0.50
ZONE2_RATE = 0.75
ZONE3_RATE = 1.25
MINIMUM_SHIPPING = 4.00
FREE_SHIPPING_AMOUNT = 50.00
RUSH_FEE = 10.00

order_total = float(input("Order total: "))
weight = float(input("Package weight (lbs): "))
zone = int(input("Shipping zone (1-3): "))
rush = input("Rush delivery? (y/n): ")

if order_total <= 0 or weight <= 0:
    print("Error: order total and weight must be more than 0.")
elif zone not in (1, 2, 3):
    print("Error: zone must be 1, 2, or 3.")
else:
    is_rush = rush.lower() == "y"

    if zone == 1:
        rate = ZONE1_RATE
        days = 2
    elif zone == 2:
        rate = ZONE2_RATE
        days = 4
    else:
        rate = ZONE3_RATE
        days = 6

    shipping = weight * rate

    if shipping < MINIMUM_SHIPPING:
        shipping = MINIMUM_SHIPPING

    if order_total >= FREE_SHIPPING_AMOUNT and not is_rush:
        shipping = 0.0

    if is_rush:
        shipping += RUSH_FEE
        if zone == 1 or zone == 2:
            days = 1
        else:
            days = 2

    if weight > 50:
        days += 2

    grand_total = order_total + shipping

    print("\n--- Shipping Summary ---")
    print(f"Order total:  ${order_total:.2f}")
    if shipping == 0:
        print("Shipping:     FREE")
    else:
        print(f"Shipping:     ${shipping:.2f}")
    print(f"Grand total:  ${grand_total:.2f}")
    if days == 1:
        print("Arrives in:   1 day")
    else:
        print(f"Arrives in:   {days} days")
    if weight > 50:
        print("Note: heavy package, 2 extra days added.")

# C

MIN_GPA = 2.0
OFFICER_GPA = 3.0
HONOR_GPA = 3.5
MAX_EVENTS = 2

name = input("Member name: ")
grade = int(input("Grade (9-12): "))
gpa = float(input("GPA (0.0-4.0): "))
dues = input("Dues paid? (y/n): ")
events = int(input("Events signed up for: "))

if grade < 9 or grade > 12:
    print("Error: grade must be 9 to 12.")
elif gpa < 0.0 or gpa > 4.0:
    print("Error: GPA must be 0.0 to 4.0.")
else:
    dues_paid = dues.lower() == "y"

    print(f"\n--- BPA Check for {name} ---")

    if dues_paid and gpa >= MIN_GPA:
        print("Status: ELIGIBLE")
        if events == 0:
            print("Sign up for at least one event.")
        elif events == 1:
            print("You are entered in 1 event.")
        elif events == MAX_EVENTS:
            print("You are entered in 2 events.")
        else:
            extra = events - MAX_EVENTS
            print(f"You can only enter 2 events. Drop {extra}.")
    else:
        print("Status: NOT ELIGIBLE")
        if not dues_paid:
            print("Reason: dues not paid.")
        if gpa < MIN_GPA:
            print("Reason: GPA is below 2.0.")

    if (grade == 11 or grade == 12) and gpa >= OFFICER_GPA:
        print("You can run for chapter office.")
    if grade == 12 and gpa >= HONOR_GPA:
        print("Senior honor cord: yes")