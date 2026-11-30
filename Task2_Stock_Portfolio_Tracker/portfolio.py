import csv

portfolio = {}

print("=" * 50)
print("     STOCK PORTFOLIO PERFORMANCE TRACKER")
print("=" * 50)

while True:
    ticker = input("\nEnter stock symbol (or 'done' to finish): ").upper()

    if ticker == "DONE":
        break

    try:
        quantity = int(input("Enter quantity of shares: "))
        purchase_price = float(input("Enter purchase price per share: "))
        current_price = float(input("Enter current price per share: "))

        if quantity <= 0 or purchase_price < 0 or current_price < 0:
            print("Please enter valid values.")
            continue

        portfolio[ticker] = {
            "quantity": quantity,
            "purchase_price": purchase_price,
            "current_price": current_price
        }

    except ValueError:
        print("Invalid input! Enter numeric values.")

if not portfolio:
    print("\nNo stocks entered.")
    exit()

total_investment = 0
total_market_value = 0

print("\n" + "=" * 75)
print("                         PORTFOLIO SUMMARY")
print("=" * 75)

print(f"{'Stock':<10}{'Quantity':<10}{'Invested':<15}{'Current Value':<15}{'Gain/Loss':<15}")

for ticker, data in portfolio.items():

    quantity = data["quantity"]
    purchase_price = data["purchase_price"]
    current_price = data["current_price"]

    invested = quantity * purchase_price
    market_value = quantity * current_price
    gain_loss = market_value - invested

    total_investment += invested
    total_market_value += market_value

    print(f"{ticker:<10}{quantity:<10}{invested:<15.2f}{market_value:<15.2f}{gain_loss:<15.2f}")

total_gain_loss = total_market_value - total_investment

percentage = (total_gain_loss / total_investment * 100) if total_investment else 0

print("=" * 75)
print(f"Total Investment       : {total_investment:.2f}")
print(f"Current Portfolio Value: {total_market_value:.2f}")
print(f"Total Gain/Loss       : {total_gain_loss:.2f}")
print(f"Overall Percentage    : {percentage:.2f}%")
print("=" * 75)

# Save portfolio to CSV
with open("portfolio_summary.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Stock",
        "Quantity",
        "Purchase Price",
        "Current Price",
        "Investment",
        "Current Value",
        "Gain/Loss"
    ])

    for ticker, data in portfolio.items():

        quantity = data["quantity"]
        purchase_price = data["purchase_price"]
        current_price = data["current_price"]

        invested = quantity * purchase_price
        market_value = quantity * current_price
        gain_loss = market_value - invested

        writer.writerow([
            ticker,
            quantity,
            purchase_price,
            current_price,
            invested,
            market_value,
            gain_loss
        ])

    writer.writerow([])
    writer.writerow(["Total Investment", total_investment])
    writer.writerow(["Current Portfolio Value", total_market_value])
    writer.writerow(["Total Gain/Loss", total_gain_loss])
    writer.writerow(["Percentage Gain/Loss", percentage])

print("\nPortfolio saved successfully to portfolio_summary.csv")