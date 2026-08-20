def expense_tracker():
    total = 0.0
    count = 0

    print("Expense Tracker - DecodeLabs")
    print("Enter expense amounts one by one. Type 'quit' to stop.")

    while True:
        entry = input("Enter expense (or 'quit' to finish): ").strip()

        if entry.lower() == "quit":
            break

        try:
            expense = float(entry)

            if expense < 0:
                print("Invalid Data: Expense cannot be negative.")
                continue

            total = total + expense
            count = count + 1

            print("Expense added:", expense)
            print("Current Total:", total)

        except ValueError:
            print("Invalid Data: Please enter a valid number.")

    print("\nExpense Summary")
    print("Number of expenses:", count)
    print("Final Total Spent:", total)


expense_tracker()
    