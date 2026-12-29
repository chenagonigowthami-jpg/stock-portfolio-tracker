# Stock Portfolio Tracker - CodeAlpha Task 2
# Created by Gowthami Chenagoni

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 150,
    "INFY": 1550,
    "RELIANCE": 2450,
    "TCS": 3900
}

print("=== Stock Portfolio Tracker ===")
print("Available Stocks:", ", ".join(stock_prices.keys()))
print("--------------------------------")

portfolio = {}
total_investment = 0

while True:
    stock = input("\nEnter stock name (or type 'done' to finish): ").upper()
    
    if stock == 'DONE':
        break
    
    if stock not in stock_prices:
        print(f"Sorry, {stock} not available. Please choose from list.")
        continue
    
    try:
        quantity = int(input(f"Enter quantity for {stock}: "))
    except ValueError:
        print("Please enter a valid number!")
        continue
    
    price = stock_prices[stock]
    investment = price * quantity
    total_investment += investment
    
    if stock in portfolio:
        portfolio[stock] += quantity
    else:
        portfolio[stock] = quantity
    
    print(f"Added: {stock} | Price: ${price} | Quantity: {quantity} | Investment: ${investment}")

print("\n===== Portfolio Summary =====")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    print(f"{stock}: {qty} shares x ${price} = ${qty * price}")

print(f"\nTotal Investment Value: ${total_investment}")

# Save result to a text file
with open("portfolio_summary.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-----------------------\n")
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        file.write(f"{stock}: {qty} shares x ${price} = ${qty * price}\n")
    file.write(f"\nTotal Investment Value: ${total_investment}\n")

print("Portfolio saved to portfolio_summary.txt")