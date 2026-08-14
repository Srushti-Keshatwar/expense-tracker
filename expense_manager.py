
from expense import Expense
from storage import save_expenses
from storage import load_expenses
import datetime

class ExpenseManager:
    def __init__(self):
        self.expenses = load_expenses()
        highest = 0
        for expense in self.expenses:
            if expense.id > highest:
                highest = expense.id
        self.counter = highest + 1

    def get_next_id(self):
        next_id = self.counter
        self.counter += 1
        return next_id
    
    def add_expense(self, amount, category, description, date=None):
        if(date is None):
            date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        else:
            try:
                datetime.datetime.strptime(date, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                print("Invalid date format. Please enter the date in the format YYYY-MM-DD HH:MM:SS.")
                return
        expense = Expense(
            self.get_next_id(),
            amount,
            category,
            description,
            date            
        )
        self.expenses.append(expense)
        save_expenses(self.expenses)
        print("Expense added successfully.")
    
    def view_expenses(self):
        print("VIEW EXPENSES FUNCTION CALLED")
        print("Number of expenses:", len(self.expenses))

        if not self.expenses:
            print("No expenses found.")
            return
        print("\nExpenses:\n")
        for expense in self.expenses:
            print(f"ID          : {expense.id}")
            print(f"Amount      : {expense.amount}")
            print(f"Category    : {expense.category}")
            print(f"Description : {expense.description}")
            print(f"Date        : {expense.date}")
            print("-" * 30)

    def delete_expense(self, expense_id):
        try:
            for expense in self.expenses:
                if expense.id == expense_id:
                    self.expenses.remove(expense)
                    print("Expense with ID", expense_id, "deleted successfully.")
                    return
        except Exception as e:
            print("Expense with ID", expense_id, "not found.")
        finally:
            save_expenses(self.expenses)

    def update_expense(self, expense_id, amount=None, category=None, description=None, date=None):
        for expense in self.expenses:
            if expense.id == expense_id:
                if amount is not None:
                    expense.amount = amount
                if category is not None:
                    expense.category = category
                if description is not None:
                    expense.description = description
                if date is not None:
                    expense.date = date
                save_expenses(self.expenses)
                print("Expense with ID", expense_id, "updated successfully.")
                return
        print("Expense with ID", expense_id, "not found.")


    def search_by_id(self, expense_id):
        for expense in self.expenses:
            if expense.id == expense_id:
                print(f"ID          : {expense.id}")
                print(f"Amount      : {expense.amount}")
                print(f"Category    : {expense.category}")
                print(f"Description : {expense.description}")
                print(f"Date        : {expense.date}")
                return expense
            
        print("Expense with ID", expense_id, "not found.")
        return None

    def search_by_category(self, category):
        for expense in self.expenses:
            if expense.category.lower() == category.lower():
                print(f"ID          : {expense.id}")
                print(f"Amount      : {expense.amount}")
                print(f"Category    : {expense.category}")
                print(f"Description : {expense.description}")
                print(f"Date        : {expense.date}")
                return expense
        print("Expense with category", category, "not found.")
        return None
    
    def search_by_amount(self, amount):
        for expense in self.expenses:
            if float(expense.amount) == float(amount):
                print(f"ID          : {expense.id}")
                print(f"Amount      : {expense.amount}")
                print(f"Category    : {expense.category}")
                print(f"Description : {expense.description}")
                print(f"Date        : {expense.date}")
                return expense
        print("Expense with amount", amount, "not found.")
        return None

    def clear_expenses(self):
        self.expenses = []
        save_expenses(self.expenses)
        print("All expenses cleared.")


        