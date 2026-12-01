fuel_type = "RON95"
prices = [4.42, 4.27, 3.87, 3.72, 3.47]
latest_prices = {
    "RON95": 3.47,
    "RON97": 3.75,
    "diesel": 4.47
}


for price in prices:
    if price > 2.5:
        print(price, ": above RM2.50")
    else:
        print(price, ": at or below RM2.50")

for fuel_type, price in latest_prices.items():
    print(fuel_type,": ",f"RM{price}", sep="")