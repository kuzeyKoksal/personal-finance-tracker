def displayBoard():
    transactions = []

    while True:
        print("\n--- Personal Finance Tracker ---")
        print("1. Add income")
        print("2. Add expense")
        print("3. Show transactions")
        print("4. Show balance")
        print("5. Exit")

        try:
            choice = int(input("Choose an option: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            amount = float(input("Enter income amount: "))
            transactions.append({"type": "income", "amount": amount})
            print("Income added successfully")

        elif choice == 2:
            amount = float(input("Enter expense amount: "))
            transactions.append({"type": "expense", "amount": amount})
            print("Expense added successfully")

        elif choice == 3:
            if len(transactions) == 0:
                print("No transactions found.")
            else:
                print("\nTransactions")
                for transaction in transactions:
                    print(transaction["type"], "-", transaction["amount"])

        elif choice == 4:
            balance = 0
            for transaction in transactions:
                if transaction["type"] == "income":
                    balance += transaction["amount"]
                elif transaction["type"] == "expense":
                    balance -= transaction["amount"]

            print("Current balance:", balance)

        elif choice == 5:
            print("Exiting program...")
            break

        else:
            print("Invalid option. Please choose 1-5.")


def main():
    displayBoard()

main()
