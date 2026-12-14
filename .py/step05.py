# Lesson
'''
def area_print(width, length):
    print(width * length)

def area_return(width, length):
    return width * length

room = area_return(12, 15)
print(f"Two room: {room * 2} square feet")


def calculate_tip(bill, percentage):
    # Comment
    
    Purpose:
        work out a tip in a resturaunt

    Parameters:
        bill (float) - bill amount
        percentage (int) - the tip percent, ex. 20
    Returns:
        Tip amount(float)
    
    return bill * (percentage / 100)

print(f"Tip: ${calculate_tip(12, 20):.2f}")


def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

for score in [85, 92, 98]:
    print(f"Letter grade: {letter_grade(score)}")


def calculate_total(price, quantity):
    
    Docstring
    
    return price * quantity

def main():
    
    docstring
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    # processing
    total = calculate_total(price, quantity)
    # output
    print(f"Total: ${total:.2f}")

if __name__ == "__main__":
    main()
'''

'''
# 1

def print_banner():
    print("=" * 20)
    print(" BPA Python Club ")
    print("=" * 20)

print_banner()
print_banner()


# 2

def greet(name):
    print(f"Hello, {name}! Welcome to class")

for name in ["Avery", "Blake", "Casey"]:
    greet(name)


# 3

def square(num):
    return num * num
for number in range (1, 6):
    print(f"{number} squared is {square(number)}")
   

# 4

def average_of_three(num1, num2, num3):
    return (num1 + num2 + num3) / 3
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
average = average_of_three(num1, num2, num3)
print(f"Average: {average:.1f}")


# 5
num = int(input("Enter a number: "))
def is_even(num):
    return num % 2 == 0
if is_even(num):
    print(f"{num} is even")
else:
    print(f"{num} is odd")

# 6
score = float(input("Enter score: "))
def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"
print(f"Letter grade: {letter_grade(score)}")


# 7
def calculate_tip(bill, percentage):
    return bill * (percentage / 100)

bill = float(input("Enter bill amount: "))
percentage = int(input("Enter tip percentage: "))
tip = calculate_tip(bill, percentage)
total = bill + tip
print(f" Bill: ${bill:.2f}\n Tip Percentage: {percentage}% \n Tip: ${tip:.2f}\n Total: ${total:.2f}")


# 8
def print_line(symbol, length):
    print(symbol * length)
print_line("*", 10)

# 9
width = float(input("Enter width: "))
height = float(input("Enter height: "))
def calculate_area(width, height):
    return width * height

def calculate_perimeter(width, height):
    return 2 * (width + height)
print(f"Width: {width:.2f}")
print(f"Height: {height:.2f}")
print(f"Area: {calculate_area(width, height):.2f}")
print(f"Perimeter: {calculate_perimeter(width, height):.2f}")

# 10
def to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

for i in range(0, 101, 20):
    print(f"{i}°C = {to_fahrenheit(i):.1f}°F")

# 11
First = int(input("Enter first number: "))
Second = int(input("Enter second number: "))
def bigger(a, b):
    if a > b:
        return a
    else:
        return b
print(f" First number: {First}")
print(f" Second number: {Second}")
print(f" The bigger number is: {bigger(First, Second)}")

# 12
def calculate_total(price, quantity):
    return price * quantity

def main():
    item = input("Enter item name: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    total = calculate_total(price, quantity)
    print(f"{quantity} {item} cost: ${total:.2f}")

if __name__ == "__main__":
    main()
'''
# Challenge

PIZZA_PRICE = 11.99
TAX_RATE = 0.0675

def get_pizza_count():
    pizzas = int(input("Enter the number of pizzas: "))
    if pizzas < 1 or pizzas > 10:
        print("Error: must order at least 1 pizza and no more than 10.")
        return get_pizza_count()
    return pizzas

def calculate_subtotal(pizzas):
    return pizzas * PIZZA_PRICE

def calculate_tax(subtotal):
    return subtotal * TAX_RATE

def print_receipt(name, pizzas, subtotal, tax):
    print(f"Receipt for {name}:")
    print(f"Pizzas: {pizzas}")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Total: ${subtotal + tax:.2f}")

def main():
    name = input("Enter your name: ")
    pizzas = get_pizza_count()
    subtotal = calculate_subtotal(pizzas)
    tax = calculate_tax(subtotal)
    print_receipt(name, pizzas, subtotal, tax)

if __name__ == "__main__":
    main()

'''
snacks = ["chester's hot fires", "papa johns", "cheese sticks", "100 yams"]

print(snacks[-1])
print(snacks[0])
for i in range(len(snacks)):
    print(f"{i + 1}. {snacks[i]}")


scores = []

how_many = int(input("How many scores do you want to enter? "))
for count in range(how_many):
    score = float(input(f"Enter score {count + 1}: "))
    scores.append(score)
print(f"Scores: {scores}")
print(f"Average: {sum(scores) / len(scores):.1f}")


scores = [90, 85, 75, 62, 100]

total = 0
passing = 0

for score in scores:
    total += score
    if score >= 70:
        passing += 1

average = total / len(scores)
print(f"total: {total}")
print(f"average: {average:.1f}")
print(f"passing: {passing}")

scores = [90, 85, 75, 62, 100]

highest = scores[0]
for score in scores:
    if score > highest:
        highest = score
print(f"highest: {highest}")

scores = [90, 85, 75, 62, 100]
print(sorted(scores))
print(sorted(scores, reverse=True))
'''

