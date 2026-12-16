
import json
import os
from datetime import date
import matplotlib.pyplot as plt

print("Welcome to Personal Expense Tracker!")

name = input("Enter your name: ")

print("Hello", name)
print("Let's manage your money")


def get_Expenses():
    categories = [
        "Food", "Transport", "Accommodation",
        "Entertainment", "Healthcare", "Education"
    ]

    expenses = {}

    for category in categories:
        while True:
            try:
                amount = float(input(f"Enter {category} expenses: R"))

                if amount < 0:
                    print("Expenses cannot be negative. Try again.")
                    continue

                expenses[category] = amount
                break

            except ValueError:
                print("Invalid input. Please try again.")

    total = 0

    for category, amount in expenses.items():
        total += amount

    return expenses, total


def get_Budgets(expenses):
    budgets = {}

    for category in expenses:
        while True:
            try:
                budget = float(input(f"Enter monthly budget for {category}: R"))

                if budget < 0:
                    print("Budget cannot be negative. Try again.")
                    continue

                budgets[category] = budget
                break

            except ValueError:
                print("Invalid input. Please enter a number.")

    return budgets


def compare_Budgets(expenses, budgets):
    print("\n=== MONTHLY BUDGET REPORT ===")

    for category, amount in expenses.items():
        budget = budgets[category]

        if amount > budget:
            difference = amount - budget
            print(f"{category}: OVER BUDGET by R{difference:.2f}")

        elif amount == budget:
            print(f"{category}: Budget fully used.")

        else:
            remaining = budget - amount
            print(f"{category}: Within budget. R{remaining:.2f} remaining.")

def monthly_report(income, expenses, total):
    print("\n===MONTHLY FINANCIAL REPORT===")
    remaining = income - total

    print(f"Monthly Income: R{income:.2f}")
    print(f"Total expenses: R{total:.2f}")
    print(f"Remaining balance: R{remaining:.2f}")

    if income > 0:
        percentage = (total/income) * 100
        print(f"Percentage of incomes spent: {percentage:.2f}%")

    highest_category = max(expenses, key = expenses.get)

    print(f"\nHighest spending category: {highest_category}")
    print(f"Amount spent: R{expenses[highest_category]:.2f}")

    print("\n==CATERGORY BREAKDOWN==")
    for category, amount in expenses.items():
        print(f"{category}: R{amount:.2f}")


def add_transaction(transactions):
    print("\n=== ADD NEW EXPENSE ===")

    description = input("Enter expense description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return None

    categories = [
        "Food", "Transport", "Accommodation",
        "Entertainment", "Healthcare", "Education"
    ]

    print("\nAvailable categories:")

    for category in categories:
        print(category)

    category = input("\nEnter expense category: ").strip().title()

    if category not in categories:
        print("Invalid category.")
        return None

    while True:
        try:
            amount = float(input("Enter amount: R"))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Invalid input. Enter a number.")

    transaction = {
        "description": description,
        "category": category,
        "amount": amount,
        "date": str(date.today())
    }

    transactions.append(transaction)

    print("Expense added successfully!")
    return category, amount


def save_data(income, expenses, budgets, total, transactions):
    data = {
        "income": income,
        "expenses": expenses,
        "budgets": budgets,
        "total_expenses": total,
        "transactions": transactions
    }

    with open("expenses.json", "w") as file:
        json.dump(data, file, indent=4)

    print("\nData saved successfully!")

def load_data():
    if os.path.exists("expenses.json"):
        with open("expenses.json", "r") as file:
            data = json.load(file)

        loaded_data = {
            "income": data.get("income", data.get("Income R")),
            "expenses": data.get("expenses", data.get("Expenses R")),
            "budgets": data.get("budgets", data.get("Budgets R")),
            "total_expenses": data.get(
                "total_expenses",
                data.get("total", data.get("total_expences R"))
            ),
            "transactions": data.get("transactions", [])
        }

        if any(
            loaded_data[key] is None
            for key in ["income", "expenses", "budgets", "total_expenses"]
        ):
            print("Saved data is incomplete.")
            return None

        print("Previous data loaded successfully!")
        return loaded_data

    else:
        print("No previous data found.")
        return None

def delete_transaction(transactions, expenses):
    if not transactions:
        print("No transactions available to delete")
        return None
    print("\n=== DELETING TRANSACTION===")

    for index, transaction, in enumerate(transactions, start = 1):
        print(f"{index}. {transaction['description']}| "
              f"{transaction['category']} |"
              f"R{transaction['amount']:.2f}"
        )
    try:
        choice = int(input("\nEnter transaction number to delete: "))
        if(choice < 1 or choice > len(transactions)):
            print("Invalid transaction number")
            return
        transaction = transactions.pop(choice - 1)

        category = transaction["category"]
        amount = transaction["amount"]

        expenses[category] -= amount

        print("transactiion deleted successfully")

    except ValueError:
        print("Please enter a valid number.")

def edit_transactions(transactions, expenses):
    if not transactions:
        print("No transactions available to edit")
        return
    print("\n== EDIT TRANSACTIONS ==")
    for index, transaction, in enumerate(transactions, start = 1):
            print(f"{index}. {transaction['description']}| "
                  f"{transaction['category']} |"
                  f"R{transaction['amount']:.2f}"
            )
    try:
        choice = int(input("\nEnter transaction number to edit: "))
        if choice < 1 or choice > len(transactions):
            print("Invalid index")
            return

        transaction = transactions[choice - 1]

        print("\nCurrent description: ", transaction["description"])
        new_description = input("Enter new description: ").strip()

        if new_description:
            transaction["description"] = new_description

        print("\nCurrent amount: ", transaction["amount"])

        while True:
            try:
                new_amount = float(input("Enter new amount: R"))

                if new_amount <= 0:
                    print("Amount must be greater than zero.")
                    continue
                break
            except ValueError:
                print("Please enter a valid amount")
        old_category = transaction["category"]
        old_amount = transaction["amount"]

        expenses[old_category]-= old_amount
        expenses[old_category] += new_amount

        transaction["amount"] = new_amount

        print("Transaction updated successfully")

    except ValueError:
        print("Please enter a valid transaction nuumber.")

def transaction_menu(transactions, expenses, total, income):
    while True:
        print("\n=== EXPENSE TRACKER MENU ===")
        print("1. Add expense")
        print("2. View transactions")
        print("3. Delete transaction")
        print("4. Edit transaction")
        print("5. View Financial Report")
        print("6. View expense pie chart")
        print("7. View expense bar chart")
        print("8. View monthly expense analysis")
        print("9. Exit.")

        choice = input("Choose an option: ")
        if choice == "1":
            category, amount = add_transaction(transactions)

            if category is not None:
                expenses[category] += amount
                total += amount
        elif choice == "2":
            print("\n=== TRANSACTION HISTORY===")
            #print("DEBUG: ", transactions)
            if not transactions:
                print("No transactions recorded")
            else:
                for transaction in transactions:
                    print(f"{transaction['date']} | "
                          f"{transaction['description']} | "
                          f"{transaction['category']} | "
                          f"R{transaction['amount']:.2f}"
                    )

        elif choice == "3":
            delete_transaction(transactions, expenses)
            total = sum(expenses.values())

        elif choice == "4":
            edit_transactions(transactions, expenses)
            total = sum(expenses.values())

        elif choice == "5":
            monthly_report(income, expenses, total)

        elif choice == "6":
            categories = list(expenses.keys())
            amounts = list(expenses.values())

            plt.figure(figsize = (8,8))

            plt.pie(amounts, labels = categories, autopct = "%1.1f%%", startangle = 90)

            plt.title("Monthly Expense Distribution")
            plt.show()

        elif choice == "7":
            categories = list(expenses.keys())
            amounts = list(expenses.values())

            plt.figure(figsize = (7,4))

            bars = plt.bar(categories, amounts)

            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2, height, f"R{height:.2f}",
                         ha = "center", va = "bottom")
            plt.title("Expenes per Category")
            plt.xlabel("Categories")
            plt.ylabel("Amount(R)")

            plt.xticks(rotation = 30)
            plt.show()

        elif choice == "8":
            month = input("Enter month(YYY-MM) you want to analyze: ")

            monthly_total = 0
            monthly_categories = {}

            for transaction in transactions:
                if transaction["date"].startswith(month):
                    category = transaction["category"]
                    amount = transaction["amount"]

                    monthly_total += amount

                    if category in monthly_categories:
                        monthly_categories[category] += amount
                    else:
                        monthly_categories[category] = amount

            print("\n== MONTHLY EXPENSE ANALYSIS===")
            print("Month: ", month)
            print(f"Total expenses: R{monthly_total:.2f}")

            remaining_balance = income - monthly_total

            labels = ["Income", "Expense", "Remaining Balance"]
            values = [income, monthly_total, remaining_balance]

            plt.figure(figsize=(8,5))

            plt.bar(labels, values)

            plt.title(f"Income vs Expenses - {month}")
            plt.ylabel("Amount(R)")

            plt.show()
            
            print(f"Monthly income: R{income:.2f}")
            print(f"Remaining balance: R{remaining_balance:.2f}")

            if income > 0:
                percentage_spent = (monthly_total/income) * 100
                print(f"Percentage of income spent: R{percentage_spent:.2f}%")

            print("\nSpending per catergory: ")

            if not monthly_categories:
                print("No expenses recorded this month")
            else:
                for category, amount in monthly_categories.items():
                    print(f"{category}: R{amount:.2f}")

                categories = list(monthly_categories.keys())
                amounts = list(monthly_categories.values())

                plt.figure(figsize = (8,4))
                plt.bar(categories, amounts)

                plt.title(f"Monthly expenses for {month}")
                plt.xlabel("Categories")
                plt.ylabel("Amount(R)")

                plt.xticks(rotation = 30)
                plt.show()

        elif choice == "9":
            print("Exiting transaction menu...")
            break

        else:
            print("Invalid Input")

    return total

data = load_data()

if data is not None:
    income = data["income"]
    expenses = data["expenses"]
    budgets = data["budgets"]
    total = data["total_expenses"]
    transactions = data["transactions"]

else:
    income = float(input("Enter monthly income: R"))

    expenses, total = get_Expenses()

    budgets = get_Budgets(expenses)

    transactions = []

print("\n===================================")
print("MONTHLY SUMMARY")
print("===================================")

print(f"Income: R{income:.2f}")
print(f"Expenses: R{total:.2f}")

remaining = income - total

if total > income:
    print("You have overspent.")
    print(f"Deficit: R{abs(remaining):.2f}")

elif total == income:
    print("You have no remaining amount.")

else:
    print("You are within budget.")
    print(f"Remaining: R{remaining:.2f}")


print("\n=== EXPENSES BREAKDOWN ===")

for category, amount in expenses.items():
    print(f"{category}: R{amount:.2f}")

print(f"Total expenses: R{total:.2f}")


compare_Budgets(expenses, budgets)

category, amount = add_transaction(transactions)
if category is not None:
    expenses[category] += amount
    total += amount

save_data(income, expenses, budgets, total, transactions)

total = transaction_menu(transactions, expenses, total, income)
save_data(income, expenses, budgets, total, transactions)
