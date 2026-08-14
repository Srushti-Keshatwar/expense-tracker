from expense import Expense
import datetime

class ExpenseReport:
    def __init__(self, manager):
        self.manager = manager
        self.expenses = manager.expenses   
                
    def total_expenses(self):
        total = 0
        category_sum = {category.lower() : 0 for category in Expense.VALID_CATEGORIES}
        for expense in self.expenses:
            amount = float(expense.amount)
            total += amount
            category_sum[expense.category.lower()] += amount
        for category, amount in category_sum.items():
            print(f"Total expenses for category '{category}': {amount}")
        return total

    def get_monthly_expenses(self):
        monthly_expenses = {}
        for expense in self.expenses:
            month = datetime.datetime.strptime(expense.date, "%Y-%m-%d %H:%M:%S").strftime("%Y-%m")
            if month not in monthly_expenses:
                monthly_expenses[month] = []
            monthly_expenses[month].append(float(expense.amount))
        for month, items in monthly_expenses.items():
            print(f"\nExpenses for {month}: {sum(items)}" )

    def average_expenses(self):
        if not self.expenses:
            print("No expenses found.")
            return
        total = 0
        for expense in self.expenses:
            total += float(expense.amount)
        average = total / len(self.expenses)
        return average    
    def highest_expense(self):
        if not self.expenses:
            print("No expenses found.")
            return
        highest = 0.0
        for expense in self.expenses:
            if float(expense.amount) > highest:
                highest = float(expense.amount)
        return highest

    def lowest_expense(self):
        if not self.expenses:
            print("No expenses found.")
            return
        lowest = float('inf')
        for expense in self.expenses:
            if(float(expense.amount) < lowest):
                lowest = float(expense.amount)
        return lowest

    def number_of_transactions(self):
        return len(self.expenses)

    def number_of_transactions_by_category(self):
        category_count = {category.lower() : 0 for category in Expense.VALID_CATEGORIES}
        for expense in self.expenses:
            category_count[expense.category.lower()] +=1
        for category, count in category_count.items():
            print(f"Number of transactions for category '{category}': {count}")

    def most_expensive_category(self):
        category_sum = {category.lower() : 0 for category in Expense.VALID_CATEGORIES}
        for expense in self.expenses:
            category_sum[expense.category.lower()] += float(expense.amount)
        most_expensive_category = 0
        most_expensive_category_name = ""
        for category, amount in category_sum.items():
            if amount > most_expensive_category:
                most_expensive_category = amount
                most_expensive_category_name = category
        print(f"Most expensive category: {most_expensive_category_name} with total expenses of {most_expensive_category}")
