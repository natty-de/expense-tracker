expenses = []

def add(name, amount):
    expenses.append({name: amount})

def display():
    if expenses == []:
        print('There is no Expense to display: First you need to add Expenses')
        return
    print('Here are all the expenses\n')
    for i, each in enumerate(expenses, start=1):
        for key, value in each.items():
            print(f'{i}. {key}: ${value}')

add("banana", 45)
add("coffee", 20)
add('soap', 100)
add('toothpaste', 205)
add('date', 2470)

display()