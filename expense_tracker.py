from expense import Expense

def main():
    print("Welcome to the Expense Tracker")

    #Get user input for expense details
    expense = get_user_expense()
    #Write their expense details to a file
    save_expense_file()
    #Read file and display all expenses or summaryse ish dont know still
    sumarize_expenses()



def get_user_expense():
    print(f"Add your expenses")
    expense_name = input("Enter expense name: ")
    expense_amount = float(input("Enter expense amount: "))
    expense_categories = ["food", "Transportation", "Entertainment", "Utilities", "work", "other"]
    while True:
        print("Select a category:")
        for i, category_name in enumerate(expense_categories):
            print(f"{i + 1}. {category_name}")

            value_range = f"[1 - {len(expense_categories)}]" 
            selected_index = int(input(f"enter category number:  {value_range}" )) - 1  

            if selected_index in range(len(expense_categories)):
                selected_category = expense_categories[selected_index]
                new_expense = Expense(name=expense_name, category=selected_category, amount=expense_amount)
                return new_expense
            else:
                print(f"Invalid selection. Please select a number in the range {value_range}.")
            

def save_expense_file():
    print(f"saving expenses")

def sumarize_expenses():
    print(f"summary of expenses")


if __name__ == "__main__":
    main()