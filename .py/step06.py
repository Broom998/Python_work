'''
Name: Logan Morrison
Date: 14 Dec 2026
Program: price list - ask for price ad print the formatted list
'''
def get_prices(count):
    prices = []
    for i in range(count):
        price = float(input(f"Enter price {i + 1}: "))
        prices.append(price)
    return prices

def print_prices(prices):
    for i in range(len(prices)):
        print(i + 1, prices[i])

prices = get_prices(4)
print_prices(prices)