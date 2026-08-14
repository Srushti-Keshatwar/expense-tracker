import datetime
import expense_manager
class Expense:
    VALID_CATEGORIES = ["food", "transport", "shopping", "entertainment", "utilities", "other"]
    def __init__(self, id,amount, category, description, date):
        self.id = id
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date

    def to_dict(self):
        return {
            "id":self.id,
            "amount": self.amount,
            "category":self.category,
            "description":self.description,
            "date":self.date
        }

    