import json
from datetime import datetime
FILE_NAME = "expenses.json"
# Load Existing Expenses
def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
# Save Expenses to File
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

# Add Expense
def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount! Try again.")
        return
    category = input("Enter category (Food/Transport/Shopping/Other): ").strip()
    date_input = input("Enter date (YYYY-MM-DD) or press Enter for today: ").strip()
    if date_input == "":
        date = datetime.today().strftime("%Y-%m-%d")
    else:
        date = date_input
    expense = {
        "amount": amount,
        "category": category,
        "date": date
    }
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!")
# View Summary
def view_summary(expenses):
    print("\n--- SUMMARY MENU ---")
    print("1. Total spending by category")
    print("2. Total overall spending")
    print("3. Monthly spending summary")
    choice = input("Enter your choice: ")
    if choice == "1":
        category = input("Enter category: ").strip()
        total = sum(e["amount"] for e in expenses if e["category"].lower() == category.lower())
        print(f"Total spent on {category}: Rs.{total}")
    elif choice == "2":
        total = sum(e["amount"] for e in expenses)
        print(f"Total overall spending: Rs.{total}")
    elif choice == "3":
        month = input("Enter month (MM): ")
        year = input("Enter year (YYYY): ")
        total = sum(
            e["amount"] for e in expenses 
            if e["date"].startswith(f"{year}-{month}")
        )
        print(f"Total spending in {month}/{year}: Rs.{total}")
    else:
        print("Invalid option!")
# Delete an Expense
def delete_expense(expenses):
    view_all_expenses(expenses)
    try:
        idx = int(input("Enter expense number to delete: ")) - 1
        if 0 <= idx < len(expenses):
            removed = expenses.pop(idx)
            save_expenses(expenses)
            print(f"Deleted: {removed}")
        else:
            print("Invalid selection!")
    except ValueError:
        print("Invalid input!")
# Edit an Expense
def edit_expense(expenses):
    view_all_expenses(expenses)
    try:
        idx = int(input("Enter expense number to edit: ")) - 1
    except ValueError:
        print("Invalid input!")
        return
    if 0 <= idx < len(expenses):
        print("Leave blank to keep original value.")
        amount = input(f"Amount ({expenses[idx]['amount']}): ").strip()
        category = input(f"Category ({expenses[idx]['category']}): ").strip()
        date = input(f"Date ({expenses[idx]['date']}): ").strip()
        if amount:
            expenses[idx]["amount"] = float(amount)
        if category:
            expenses[idx]["category"] = category
        if date:
            expenses[idx]["date"] = date
        save_expenses(expenses)
        print("Expense updated successfully!")
    else:
        print("Invalid selection!")
# View All Expenses
def view_all_expenses(expenses):
    print("\n--- ALL EXPENSES ---")
    if not expenses:
        print("No expenses found.")
        return
    for i, e in enumerate(expenses, 1):
        print(f"{i}. Rs.{e['amount']} | {e['category']} | {e['date']}")
# Main Menu
def main():
    expenses = load_expenses()
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Summary")
        print("3. View All Expenses")
        print("4. Edit Expense")
        print("5. Delete Expense")
        print("6. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_summary(expenses)
        elif choice == "3":
            view_all_expenses(expenses)
        elif choice == "4":
            edit_expense(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")
if __name__ == "__main__":
    main()
