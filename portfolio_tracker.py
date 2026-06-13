import csv
from datetime import datetime

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 320,
    "AMZN": 170
}

portfolio = []

def show_available_stocks():

    print("\nAvailable Stocks")
    print("-" * 30)

    for stock, price in STOCK_PRICES.items():
        print(f"{stock} : ${price}")

def add_stock():

    stock = input("\nEnter Stock Symbol: ").upper()

    if stock not in STOCK_PRICES:
        print("Stock not found!")
        return

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("Quantity must be positive")
            return

    except ValueError:
        print("Enter valid quantity")
        return

    price = STOCK_PRICES[stock]

    investment = price * quantity

    portfolio.append({
        "Stock": stock,
        "Price": price,
        "Quantity": quantity,
        "Investment": investment
    })

    print("Stock Added Successfully!")

def view_portfolio():

    if not portfolio:
        print("Portfolio Empty")
        return

    total = 0

    print("\nPORTFOLIO")

    for item in portfolio:

        print(
            f"{item['Stock']} | "
            f"Qty:{item['Quantity']} | "
            f"Value:${item['Investment']}"
        )

        total += item["Investment"]

    print("-" * 30)
    print(f"Total Investment = ${total}")

def export_csv():

    if not portfolio:
        print("Portfolio Empty")
        return

    with open("portfolio.csv", "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Stock","Price","Quantity","Investment"]
        )

        for item in portfolio:

            writer.writerow([
                item["Stock"],
                item["Price"],
                item["Quantity"],
                item["Investment"]
            ])

    print("CSV Exported!")

def generate_report():

    if not portfolio:
        print("Portfolio Empty")
        return

    total = sum(
        item["Investment"]
        for item in portfolio
    )

    with open("report.txt","w") as report:

        report.write(
            "STOCK PORTFOLIO REPORT\n"
        )

        report.write("=" * 40 + "\n")

        report.write(
            f"Generated: {datetime.now()}\n\n"
        )

        for item in portfolio:

            report.write(
                f"{item['Stock']} | "
                f"Qty:{item['Quantity']} | "
                f"Value:${item['Investment']}\n"
            )

        report.write("\n")
        report.write(
            f"Total Portfolio Value = ${total}"
        )

    print("Report Generated!")

def menu():

    while True:

        print("\n")
        print("1. View Stocks")
        print("2. Add Stock")
        print("3. View Portfolio")
        print("4. Export CSV")
        print("5. Generate Report")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            show_available_stocks()

        elif choice == "2":
            add_stock()

        elif choice == "3":
            view_portfolio()

        elif choice == "4":
            export_csv()

        elif choice == "5":
            generate_report()

        elif choice == "6":
            print("Thank You")
            break

        else:
            print("Invalid Choice")

menu()