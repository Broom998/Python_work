'''
Name: Logan Morrison
Date: 14 Dec 2026
Program: price list - ask for price ad print the formatted list
'''
'''
def get_prices(count):
    prices = []
    for i in range(count):
        price = float(input(f"Enter price {i + 1}: "))
        prices.append(price)
    return prices

def print_prices(prices):
    for i in range(len(prices)):
        print(f"Item {i + 1}: ${prices[i]:.2f}")

prices = get_prices(4)
print_prices(prices)

# 1
def food():
    foods = ["pizza", "tacos", "ramen", "wings"]
    for i in foods:
        print(i)
food()

#2 
states = ["Ohio", "Texas", "Maine", "Utah", "Iowa"]

print(f"First: {states[0]}")
print(f"Last:  {states[-1]}")
print(f"Count: {len(states)}")

# 3
groceries = ["milk", "bread", "eggs"]
print(groceries)

groceries[1] = "bagels"
groceries.append("juice")
print(groceries)

# 4
snacks = ["Chips", "Pretzels", "Popcorn", "Trail mix"]

print("--- Snack Menu ---")
for i in range(len(snacks)):
    print(f"{i + 1}. {snacks[i]}")

# 5
team = []

for i in range(3):
    name = input("Player name: ")
    team.append(name)

print(f"Team: {', '.join(team)}")

# 6
prices = [4.99, 12.50, 3.25, 8.00]
total = 0

for price in prices:
    total += price

average = total / len(prices)

print(f"Total:   ${total:.2f}")
print(f"Average: ${average:.2f}")

# 7
scores = [88, 64, 92, 71, 55, 79, 100]
passing = 0

for score in scores:
    if score >= 70:
        passing += 1

print(f"{passing} of {len(scores)} scores are passing.")

# 8
temps = [61, 58, 67, 72, 64, 59, 70]
highest = temps[0]

for temp in temps:
    if temp > highest:
        highest = temp

print(f"Highest: {highest}")

# 9
temps = [61, 58, 67, 72, 64, 59, 70]
lowest_index = 0

for i in range(len(temps)):
    if temps[i] < temps[lowest_index]:
        lowest_index = i

print(f"Lowest: {temps[lowest_index]} on day {lowest_index + 1}")

# 10
packing_list = []
item = input("Item (done to stop): ")

while item != "done":
    packing_list.append(item)
    item = input("Item (done to stop): ")

print(f"You packed {len(packing_list)} items:")
for thing in packing_list:
    print(f"- {thing}")

# 11
times = [48, 52, 45, 50, 47]

print(f"Fastest first: {sorted(times)}")
print(f"Slowest first: {sorted(times, reverse=True)}")
print(f"Original:      {times}")

# 12
def average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

quizzes = [8, 9, 8, 9]
tests = [80, 90, 85]

print(f"Quiz average: {average(quizzes)}")
print(f"Test average: {average(tests)}")
'''

# Challenge
GOAL = 10000

def how_many():
    days = int(input("How many days? (1-7): "))
    if days > 7 or days < 1:
        print("Error: must be 1 to 7.")
        return how_many()
    return days

def steps_per_day(days):
    steps = []
    for i in range(days):
        step_count = int(input(f"Steps for day {i + 1}: "))
        steps.append(step_count)
    return steps

def main():
    days = how_many()
    steps = steps_per_day(days)
    total_steps = sum(steps)
    average_steps = total_steps / days

    print(f"\nTotal steps:   {total_steps}")
    print(f"Average steps: {average_steps:.1f}")
    print(f"Best day:      {max(steps)}")

    if total_steps >= GOAL:
        print("Congratulations! You met your goal!")
    else:
        print("You did not meet your goal. Keep trying!")

if __name__ == "__main__":
    main()