# Dictionary with stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 150
}

print("📈 Welcome to Stock Portfolio Tracker")

total_investment = 0

while True:

    # User input
    stock_name = input("\nEnter stock name (or type 'done' to finish): ").upper()

    # Exit condition
    if stock_name == "DONE":
        break

    # Check stock exists
    if stock_name in stocks:

        quantity = int(input("Enter quantity: "))

        stock_price = stocks[stock_name]
        investment = stock_price * quantity

        total_investment += investment

        print(f"✅ {stock_name} Investment Value = ${investment}")

    else:
        print("❌ Stock not found.")

# Final total
print("\n💰 Total Investment Value = $", total_investment)

# Optional: Save result to a text file
file = open("portfolio_result.txt", "w")

file.write(f"Total Investment Value = ${total_investment}")

file.close()

print("📁 Result saved in portfolio_result.txt")