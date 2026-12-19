from expense import Expense
import calendar
import datetime


def main():
    print("Welcome to the Expense Tracker")
    expense_file_path = "expenses.csv"
    budget = 2000

    # Get user input for expense details
    expense = get_user_expense()

    # Write their expense details to a file
    save_expense_file(expense, expense_file_path)

    # Read file and display summary
    summarize_expenses(expense_file_path, budget)


def get_user_expense():
    print("Add your expenses")
    expense_name = input("Enter expense name: ")
    expense_amount = float(input("Enter expense cost: "))
    expense_categories = ["food", "Transportation", "Entertainment", "Utilities", "work", "other"]

    while True:
        print("Select a category:")
        for i, category_name in enumerate(expense_categories):
            print(f"{i + 1}. {category_name}")

        value_range = f"[1 - {len(expense_categories)}]"
        selected_index = int(input(f"Enter category number {value_range}: ")) - 1

        if selected_index in range(len(expense_categories)):
            selected_category = expense_categories[selected_index]
            return Expense(name=expense_name, category=selected_category, amount=expense_amount)
        else:
            print(f"Invalid selection. Please select a number in the range {value_range}.")


def save_expense_file(expense: Expense, expense_file_path):
    print(f"Saving expense {expense} to file {expense_file_path}")
    with open(expense_file_path, "a") as f:
        f.write(f"{expense.name},{expense.category},{expense.amount}\n")


def green(text):
    return f"\033[92m{text}\033[0m"


def summarize_expenses(expense_file_path, budget):
    print("Summary of expenses")
    expenses: list[Expense] = []
    with open(expense_file_path, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            # Mismo orden con el que se guarda: nombre, categoría, monto
            expense_name, expense_category, expense_amount = line.split(",")
            expenses.append(
                Expense(
                    name=expense_name,
                    amount=float(expense_amount),
                    category=expense_category,
                )
            )

    amount_by_category = {}
    for expense in expenses:
        key = expense.category
        amount_by_category[key] = amount_by_category.get(key, 0) + expense.amount

    print("Expenses by category:")
    for key, amount in amount_by_category.items():
        print(f"  {key}: ${amount:.2f}")

    total_spent = sum(expense.amount for expense in expenses)
    print(f"Total spent: ${total_spent:.2f}")

    remaining_budget = budget - total_spent
    print(f"Remaining budget: ${remaining_budget:.2f}")

    # we use this for etter experience of the user in the future
    now = datetime.datetime.now()
    days_in_month = calendar.monthrange(now.year, now.month)[1]
    remaining_days = days_in_month - now.day

    if remaining_days > 0:
        daily_budget = remaining_budget / remaining_days
        print(green(f"Daily budget: ${daily_budget:.2f}"))
    else:
        print(green("Last day of the month: no daily budget to calculate."))


if __name__ == "__main__":
    main()