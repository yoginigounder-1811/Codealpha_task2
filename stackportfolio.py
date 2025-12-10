# Stock Portfolio Tracker
# Scope: User inputs stock names and quantities, hardcoded dictionary for prices,
# calculates total investment, optional file save.
# Key concepts: dictionary, input/output, arithmetic, file handling (optional).

def stock_tracker():
    # Hardcoded dictionary of stock prices
    prices = {
        "AAPL": 180,   # Apple
        "TSLA": 250,   # Tesla
        "MSFT": 300,   # Microsoft
        "GOOG": 2800,  # Google
        "AMZN": 3500   # Amazon
    }

    total_investment = 0
    portfolio = []  # to store details for optional file save

    print("Stock Portfolio Tracker")
    print("Available stocks:", ", ".join(prices.keys()))
    print("Type 'done' when finished.\n")

    while True:
        stock = input("Enter stock symbol (or 'done' to finish): ").upper().strip()

        if stock == "DONE":
            break

        if stock not in prices:
            print("Stock not found in dictionary. Try again.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock}: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        value = prices[stock] * quantity
        total_investment += value
        portfolio.append(f"{stock}: {quantity} shares worth ${value}")
        print(f"Added {quantity} shares of {stock} worth