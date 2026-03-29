from datetime import datetime


class Expense:
    def __init__(self, amount, category, description, date=None):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date if date else datetime.now().strftime("%Y-%m-%d")

    def __str__(self):
        return f"${self.amount:.2f} | {self.category} | {self.description} | {self.date}"


class ExpenseManager:
    def __init__(self):
        # Sample data stored in code
        self.expenses = [
            Expense(25.50, "Food", "Lunch", "2026-03-20"),
            Expense(60.00, "Transport", "Gas refill", "2026-03-21"),
            Expense(120.75, "Shopping", "Groceries", "2026-03-22"),
        ]

    # Add expense
    def add_expense(self):
        try:
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            description = input("Enter description: ")

            expense = Expense(amount, category, description)
            self.expenses.append(expense)

            print("Expense added successfully!\n")

        except ValueError:
            print("Invalid amount. Please enter a number.\n")

    # View all expenses
    def view_expenses(self):
        if not self.expenses:
            print("No expenses recorded.\n")
            return

        print("\n All Expenses")
        print("-" * 50)
        for i, expense in enumerate(self.expenses, start=1):
            print(f"{i}. {expense}")
        print("-" * 50 + "\n")

    # Show total expenses
    def show_total(self):
        total = sum(expense.amount for expense in self.expenses)
        print(f"\n Total Expenses: ${total:.2f}\n")

    # Filter by category
    def filter_by_category(self):
        category = input("Enter category to filter: ")
        filtered = [
            expense for expense in self.expenses
            if expense.category.lower() == category.lower()
        ]

        if not filtered:
            print("No matching expenses found.\n")
            return

        print(f"\n Expenses in '{category}':")
        for expense in filtered:
            print(expense)
        print()

    # Delete expense
    def delete_expense(self):
        self.view_expenses()
        try:
            index = int(input("Enter expense number to delete: ")) - 1
            if 0 <= index < len(self.expenses):
                deleted = self.expenses.pop(index)
                print(f" Deleted: {deleted}\n")
            else:
                print("Invalid selection.\n")
        except ValueError:
            print("Please enter a valid number.\n")


def main():
    manager = ExpenseManager()

    while True:
        print("====== EXPENSE MANAGER ======")
        print("1. View Expenses")
        print("2. Add Expense")
        print("3. Show Total")
        print("4. Filter by Category")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            manager.view_expenses()
        elif choice == "2":
            manager.add_expense()
        elif choice == "3":
            manager.show_total()
        elif choice == "4":
            manager.filter_by_category()
        elif choice == "5":
            manager.delete_expense()
        elif choice == "6":
            print("Goodbye")
            break
        else:
            print("Invalid option. Try again.\n")


if __name__ == "__main__":
    main()