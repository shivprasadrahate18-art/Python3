
# =====================================================
# PROJECT 03: PERSONAL EXPENSE TRACKER WITH CSV
# Python Programming
# =====================================================

import csv
from datetime import datetime
from collections import defaultdict

# CSV file name and column names
FILE = "expenses.csv"

FIELDS = ["date", "category", "description", "amount"]


# =====================================================
# CREATE CSV FILE
# =====================================================

def create_file():

    try:
        with open(FILE, "x", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()

    except FileExistsError:
        pass


# =====================================================
# LOAD EXPENSES
# =====================================================

def load_expenses():

    create_file()

    try:
        with open(FILE, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            return list(reader)

    except FileNotFoundError:
        print("Expense file not found!")
        return []


# =====================================================
# SAVE EXPENSE
# =====================================================

def save_expense(row):

    create_file()

    with open(FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=FIELDS)

        writer.writerow(row)


# =====================================================
# ADD EXPENSE
# =====================================================

def add_expense():

    print("\n========== ADD EXPENSE ==========")

    # Validate date
    while True:

        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            break

        except ValueError:
            print("Invalid date! Use YYYY-MM-DD format.")

    # Category
    while True:

        category = input("Enter category: ").strip()

        if category:
            break

        print("Category cannot be empty!")

    # Description
    while True:

        description = input("Enter description: ").strip()

        if description:
            break

        print("Description cannot be empty!")

    # Validate amount
    while True:

        try:

            amount = float(input("Enter amount: "))

            if amount < 0:
                print("Amount cannot be negative!")

            else:
                break

        except ValueError:
            print("Invalid amount! Enter a number.")

    # Save expense
    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": f"{amount:.2f}"
    }

    save_expense(expense)

    print("\nExpense added successfully!")


# =====================================================
# DISPLAY EXPENSES
# =====================================================

def display_expenses(expenses):

    if not expenses:

        print("\nNo expenses found.")
        return

    print("\n" + "=" * 75)

    print(
        f"{'DATE':<13}"
        f"{'CATEGORY':<15}"
        f"{'DESCRIPTION':<27}"
        f"{'AMOUNT':>12}"
    )

    print("-" * 75)

    for expense in expenses:

        print(
            f"{expense['date']:<13}"
            f"{expense['category']:<15}"
            f"{expense['description'][:26]:<27}"
            f"{float(expense['amount']):>12.2f}"
        )

    print("=" * 75)


# =====================================================
# VIEW ALL EXPENSES
# =====================================================

def view_expenses():

    print("\n========== ALL EXPENSES ==========")

    expenses = load_expenses()

    display_expenses(expenses)


# =====================================================
# FILTER EXPENSES
# =====================================================

def filter_expenses():

    print("\n========== FILTER EXPENSES ==========")

    print("1. Filter by Category")
    print("2. Filter by Month")

    choice = input("Enter your choice: ").strip()

    expenses = load_expenses()

    if choice == "1":

        category = input("Enter category: ").strip()

        filtered = [
            expense for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

        print("\nExpenses in category:", category)

        display_expenses(filtered)

    elif choice == "2":

        while True:

            month = input("Enter month (YYYY-MM): ").strip()

            try:
                datetime.strptime(month, "%Y-%m")
                break

            except ValueError:
                print("Invalid month! Use YYYY-MM.")

        filtered = [
            expense for expense in expenses
            if expense["date"].startswith(month)
        ]

        print("\nExpenses for month:", month)

        display_expenses(filtered)

    else:

        print("Invalid choice!")


# =====================================================
# CATEGORY SUMMARY
# =====================================================

def totals_by_category(expenses):

    totals = defaultdict(float)

    for expense in expenses:

        category = expense["category"]

        amount = float(expense["amount"])

        totals[category] += amount

    return dict(totals)


def expense_summary():

    print("\n========== EXPENSE SUMMARY ==========")

    expenses = load_expenses()

    if not expenses:

        print("No expenses available for summary.")
        return

    totals = totals_by_category(expenses)

    print("\nTotal Spending by Category")

    print("--------------------------------")

    for category, amount in totals.items():

        print(f"{category:<20} Rs. {amount:.2f}")

    grand_total = sum(
        float(expense["amount"]) for expense in expenses
    )

    biggest_expense = max(
        expenses,
        key=lambda expense: float(expense["amount"])
    )

    print("--------------------------------")

    print(f"Grand Total: Rs. {grand_total:.2f}")

    print("\nBiggest Single Expense")

    print("Category:", biggest_expense["category"])

    print("Description:", biggest_expense["description"])

    print("Amount: Rs.", biggest_expense["amount"])


# =====================================================
# MAIN MENU
# =====================================================

def main():

    create_file()

    while True:

        print("\n====================================")
        print("       PERSONAL EXPENSE TRACKER")
        print("====================================")

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Expense Summary")
        print("5. Quit")

        print("====================================")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            filter_expenses()

        elif choice == "4":

            expense_summary()

        elif choice == "5":

            print("\nThank you for using Personal Expense Tracker!")

            print("Goodbye!")

            break

        else:

            print("\nInvalid choice! Please select 1 to 5.")


# =====================================================
# START PROGRAM
# =====================================================

if __name__ == "__main__":

    main()
