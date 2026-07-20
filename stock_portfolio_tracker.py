# Stock Portfolio Tracker

stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "MSFT": 330,
    "AMZN": 150
}

print("===== STOCK PORTFOLIO TRACKER =====")

total = 0

while True:
    stock = input("Enter Stock Name (AAPL/TSLA/GOOGLE/MSFT/AMZN): ").upper()

    if stock not in stocks:
        print("Stock not found!")
        continue

    quantity = int(input("Enter Quantity: "))

    investment = stocks[stock] * quantity
    total += investment

    print(f"{stock} Investment = {investment}")

    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice != "yes":
        break

print("\n===== PORTFOLIO SUMMARY =====")
print("Total Investment =", total)

save = input("Save result to file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Total Investment = " + str(total))
    print("Result saved in portfolio.txt")

print("Thank you!")
