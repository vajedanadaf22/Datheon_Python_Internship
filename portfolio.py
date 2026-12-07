import csv
def load_stock_prices():
    stock_prices = {}

    with open("stock_prices.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            stock_prices[row["Symbol"]] = {
                "company": row["Company"],
                "price": float(row["Current_Price"])
            }

    return stock_prices
def main():
    stock_prices = load_stock_prices()
    portfolio = {}

    print("===== Investment Portfolio Tracker =====")

    while True:
        symbol = input("\nEnter stock symbol (or 'done' to finish): ").upper()

        if symbol == "DONE":
            break

        if symbol not in stock_prices:
            print("Stock symbol not found!")
            continue

        try:
            buy_price = float(input("Enter buying price: "))
            quantity = int(input("Enter number of shares: "))

            if buy_price <= 0 or quantity <= 0:
                print("Price and quantity must be positive!")
                continue

            portfolio[symbol] = {
                "buy_price": buy_price,
                "quantity": quantity
            }

            print("Stock added successfully!")

        except ValueError:
            print("Please enter valid numbers!")


    total_invested = 0
    total_current_value = 0

    with open("portfolio_summary.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Symbol", "Company", "Buy Price", "Current Price",
            "Quantity", "Invested Amount", "Current Value",
            "Profit/Loss", "Gain/Loss Percentage"
        ])

        for symbol, details in portfolio.items():
            buy_price = details["buy_price"]
            quantity = details["quantity"]
            current_price = stock_prices[symbol]["price"]
            company = stock_prices[symbol]["company"]

            invested = buy_price * quantity
            current_value = current_price * quantity
            profit_loss = current_value - invested
            percentage = (profit_loss / invested) * 100

            total_invested += invested
            total_current_value += current_value

            writer.writerow([
                symbol, company, buy_price, current_price,
                quantity, invested, current_value,
                profit_loss, round(percentage, 2)
            ])

    total_profit_loss = total_current_value - total_invested

    print("\n===== Portfolio Summary =====")
    print("Total Invested:", total_invested)
    print("Current Portfolio Value:", total_current_value)
    print("Total Profit/Loss:", total_profit_loss)

    if total_invested > 0:
        print("Overall Gain/Loss (%):", round(
            (total_profit_loss / total_invested) * 100, 2
        ))

    print("\nReport saved in portfolio_summary.csv")


if __name__ == "__main__":
    main()