import json
from expense import Expense
def save_expenses(expenses):
    expense_list = []
    for expense in expenses:
        expense_list.append(expense.to_dict())
    #expense_list
#         ↓
# Convert to JSON
#         ↓
# Write into file
    with open("data/expenses.json", "w") as file:
        json.dump(expense_list, file, indent=4)

def load_expenses():
    with open("data/expenses.json", "r") as file:
        expense_list = json.load(file)
    expenses = []
    for expense in expense_list:
        expenses.append(Expense(
            expense["id"],
            expense["amount"],
            expense["category"],
            expense["description"],
            expense["date"]
        ))
    return expenses