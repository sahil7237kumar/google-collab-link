# Stock Portfolio Tracker

# Hardcoded stock prices (dictionary)
stock_prices = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "GOOG": 2800,  # Google
    "AMZN": 3300   # Amazon
}

# Dictionary to store user portfolio
portfolio = {}

# Take user input
print("Available Stocks:", list(stock_prices.keys()))
n = int(input("Enter number of different stocks you want to buy: "))

for i in range(n):
    stock = input(f"Enter stock name {i+1}: ").upper()
    qty = int(input(f"Enter quantity of {stock}: "))
    
    if stock in stock_prices:
        portfolio[stock] = portfolio.get(stock, 0) + qty
    else:
        print(f"{stock} not available in stock list.")

# Calculate total investment
total_investment = 0
print("\nYour Portfolio:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    investment = price * qty
    total_investment += investment
    print(f"{stock} - {qty} shares × ${price} = ${investment}")

print(f"\nTotal Investment Value: ${total_investment}")

# Ask if user wants to save results
choice = input("\nDo you want to save the result? (yes/no): ").lower()

if choice == "yes":
    file_type = input("Enter file type to save (txt/csv): ").lower()
    
    if file_type == "txt":
        with open("portfolio.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock} - {qty} shares × ${stock_prices[stock]} = ${stock_prices[stock]*qty}\n")
            f.write(f"\nTotal Investment Value: ${total_investment}\n")
        print("Saved as portfolio.txt")
    
    elif file_type == "csv":
        import csv
        with open("portfolio.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Stock", "Quantity", "Price", "Investment"])
            for stock, qty in portfolio.items():
                writer.writerow([stock, qty, stock_prices[stock], stock_prices[stock]*qty])
            writer.writerow(["Total", "", "", total_investment])
        print("Saved as portfolio.csv")
    
    else:
        print("Invalid file type. Not saved.")
