import datetime
import expense_manager
import reports
from expense import Expense

manager = expense_manager.ExpenseManager()
report = reports.ExpenseReport(manager)

#Expense Manager attributes - id, amount, category, description, date
while True:
    print("====== Expense Tracker ======")
    print("1. Add Expense" '\n' "2. View Expenses" '\n' "3. Delete Expense" '\n' 
          "4. Update Expense" '\n' "5. Search" '\n' "6. Total Expenses" '\n' "7. Clear all Expenses" '\n' "8. Reports" '\n' "9. Exit" )
    choice = input("Enter your choice: ")
    if choice == '1':
        # id = input("Enter expense ID: ")
        amount = float(input("Enter expense amount: "))
        if (amount <= 0):
            print("Invalid amount. Please enter a positive number.")
            continue
        category = input("Enter expense category: ")
        if (category.strip() == "" or category.lower() not in Expense.VALID_CATEGORIES):
            print("Invalid category. Please enter a valid category from the list: food, transport, shopping, entertainment, utilities, other and try again.")
            continue
        description = input("Enter expense description: ")
        if description.strip() == "":
            print("Invalid description. Please enter a non-empty description.")
            continue
        date = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        if date.strip() == "":
            print("Invalid date. Please enter a non-empty date.")
            continue
        # expense = expense.Expense(amount, category, description, date)
        manager.add_expense(amount, category, description, date)

    elif choice == '2':       
        manager.view_expenses()

    elif choice == '3':
        try:
            exp_id = int(input("Enter the expense ID to delete: "))
            manager.delete_expense(exp_id)
        except ValueError:
            print("Invalid input. Please enter a valid expense ID.") 

    elif choice == '4':
        exp_id = int(input("Enter the expense ID to update: "))
        amount = input("Enter new amount (leave blank to keep current): ")
        category = input("Enter new category (leave blank to keep current): ")
        description = input("Enter new description (leave blank to keep current): ")
        date = input("Enter new date (YYYY-MM-DD HH:MM:SS) (leave blank to keep current): ")

        # Convert empty strings to None
        amount = amount if amount else None
        category = category if category else None
        description = description if description else None
        date = date if date else None

        manager.update_expense(exp_id, amount, category, description, date)
        print("Expense with ID", exp_id, "updated successfully.")

    elif choice == '5':
        search_choice = input("Search by ID (1) or Category (2)? or Amount(3) Enter 1 or 2 or 3: ")
        if search_choice == '1':
            exp_id = int(input("Enter the expense ID to search: "))
            manager.search_by_id(exp_id)
        elif search_choice == '2':
            category = input("Enter the expense category to search: ")
            manager.search_by_category(category)
        else:
            amount = input("Enter the expense amount to search: ")
            manager.search_by_amount(amount)

    elif choice == '6':
        total = report.total_expenses()
        print("Total Expenses: ", total)
        print("Total Expenses by month: ", report.get_monthly_expenses())

    elif choice == '7':
        confirm = input("Are you sure you want to clear all expenses? (yes/no): ")
        if confirm.lower() == "yes":
            manager.clear_expenses()

    elif choice == '8':
        while True:
            print("====== Expense Reports ======")
            print("1. Total Expenses" '\n' "2. Total Expenses by Month" '\n' "3. Average Expenses" '\n' "4. Highest Expense" '\n' "5. Lowest Expense" '\n' "6. Number of Transactions" '\n' "7. Number of Transactions by Category" '\n' "8. Most Expensive Category by Month." '\n' "9. Exit")
            report_choice = input("Enter your choice: ")
            if report_choice == '1':
                print("Total Expenses: ", report.total_expenses())
            elif report_choice == '2':
                print("Total Expenses by month: ", report.get_monthly_expenses())
            elif report_choice == '3':
               average = report.average_expenses()
               print("Average Expenses: ", average)
            elif report_choice == '4':
                highest = report.highest_expense()
                print("Highest Expense: ", highest)
            elif report_choice == '5':
                lowest = report.lowest_expense()
                print("Lowest Expense: ", lowest)
            elif report_choice == '6':
               txns = report.number_of_transactions()
               print(f"Number of transactions: {txns}")

            elif report_choice == '7':
                report.number_of_transactions_by_category()
            elif report_choice == '8':
                print("Most expensive category: ", report.most_expensive_category())
            elif report_choice == '9':
                print("Exiting the reports menu.")
                break

    elif choice == '9':
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please try again.")
        