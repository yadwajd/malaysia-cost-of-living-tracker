from functions import average_price

fuel_type = "RON95"
prices = [4.42, 4.27, 3.87, 2, 2.05]
latest_prices = {
    "RON95": 3.47,
    "RON97": 3.75,
    "diesel": 4.47
}


for price in prices:
    if price > 2.5:
        print(f"RM{price:.2f}: above RM2.50")
    else:
        print(f"RM{price:.2f}: at or below RM2.50")

for fueltype, price in latest_prices.items():
    print(f"{fueltype}: RM{price:.2f}")

average = average_price(prices)
print(f"Average price: RM{average:.2f}")

empty_list = []
average_empty = average_price(empty_list)
print(average_empty)