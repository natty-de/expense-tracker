# The below variable stores a list of dictionaries of expenses
expenses = []
# This function adds expenses to the expenses list as a dictionary
def add(name, amount):
    expenses.append({name: amount})
# This function displays all the expenses nicely
def display():
    if expenses == []:
        print('There is no Expense to display: First you need to add Expenses.')
        return
    print('Here are all the expenses\n')
    for i, each in enumerate(expenses, start=1):
        for key, value in each.items():
            print(f'{i}. {key}: ${value}')
    print()

def biggest():
    if expenses == []:
        print("There is no expense spent.")
        return
    big = 0
    for i in expenses:
        for amount in i.values():
            if amount > big:
                big = amount
    print(f"The biggest expense is ${big}\n")

def total():
    if expenses == []:
        print("There is no expense spent.")
        return
    total_expense = 0
    total_item = 0
    for i in expenses:
        total_item += 1
        for amount in i.values():
            total_expense += amount
    print(f"Number of expenses: {total_item}\nTotal spent: ${total_expense}\n")   

# Adding expenses
add("banana", 45)
add("coffee", 20)
add('soap', 100)
add('toothpaste', 205)
add('date', 2470)

# Displaying
display()

biggest()

total()