'''
#1
for i in range (1, 11):
    print(i)

#2
count= 1

while count <= 10:
    print(count)
    count += 1

#3
for n in range(2, 21, 2):
    print(n)

#4
total = 0

for o in range(0, 101):
    total += o
print(total)

#5
password = input("Enter the password: ")
while password != "python123":
    print("Incorrect password. Please try again.")
    password = input("Enter the password: ")
print("Access granted!")

#6
number = int(input("Enter a number: "))
for p in range(1, 11):
    product = number * p
    print(f"{number} x {p} = {product}")

#7
tot = 0
num = int(input("Enter a number 0 to stop: "))
while num != 0:
    tot += num
    num = int(input("Enter a number 0 to stop: "))
print(f"Total sum of numbers entered: {tot}")

#8
for lift in range(5, 0, -1):
    print(f"{lift}")
print("Lift off!")

#9
num = int(input("Enter a number 0 to stop: "))
while num != 0:
    if num < 0:
        print("Negative")
    else:
        print("Positive")
    num = int(input("Enter a number 0 to stop: "))
print("Program ended.")

#10
total_Score = 0
for i in range(5):
    score = int(input(f"Enter score: "))
    total_Score += score
avg_Score = total_Score / 5
print(f"Average score: {avg_Score}")

#11
rating = int(input("Rate the movie (1-10): "))
while rating < 1 or rating > 10:
    print("Please enter 1 to 10.")
    rating = int(input("Rate the movie (1-10): "))
print(f"Your rating: {rating}")

#12
name = input("Player name: ")
points = int(input("Points scored: "))

bar = ""
for i in range(points):
    bar += "*"

print(f"{name}: {bar}")
'''
#13
total = 0
count = 0

number = int(input("Enter a number (0 to stop): "))
while number != 0:
    total += number
    count += 1
    number = int(input("Enter a number (0 to stop): "))

print(f"You entered {count} numbers.")
print(f"The total is {total}")