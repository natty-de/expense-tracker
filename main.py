# The below variable stores a list of dictionaries of expenses
expenses = []
# This function adds expenses to the expenses list as a dictionary
def add(name, amount):
    expenses.append({name: amount})
# This function displays all the expenses nicely
def display():
    if expenses == []:
        print('There is no Expense to display: First you need to add Expenses')
        return
    print('Here are all the expenses')
    for i, (name, amount) in enumerate(expenses, 1):
        print(f'{i}. {name}: ${amount}\n')

# Adding expenses
add("banana", 45)
add("coffee", 20)
add('soap', 100)
add('toothpaste', 205)
add('date', 2470)
# Displaying
display()