# Class initialization
class Expense:
    def __init__(self):
        self.expenses = []
        
    def add(self, name, amount):
        self.expenses.append({name: amount})

    def display(self):
        if self.expenses == []:
            print('There is no Expense to display: First you need to add Expenses.')
            return
        print('Here are all the expenses\n')
        for i, each in enumerate(self.expenses, start=1):
            for key, value in each.items():
                print(f'{i}. {key}: ${value}')
        print()

    def biggest(self):
        if self.expenses == []:
            print("There is no expense spent.")
            return
        big = 0
        for i in self.expenses:
            for amount in i.values():
                if amount > big:
                    big = amount
        print(f"The biggest expense is ${big}\n")

    def total(self):
        if self.expenses == []:
            print("There is no expense spent.")
            return
        total_expense = 0
        total_item = 0
        for i in self.expenses:
            total_item += 1
            for amount in i.values():
                total_expense += amount
        print(f"Number of expenses: {total_item}\nTotal spent: ${total_expense}\n")   

# Adding expenses
expense = Expense()

expense.add("banana", 45)
expense.add("coffee", 20)
expense.add('soap', 100)
expense.add('toothpaste', 205)
expense.add('date', 2470)

# Displaying
expense.display()

expense.biggest()

expense.total()