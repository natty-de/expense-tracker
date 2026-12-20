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

expense = Expense()

def main(d='first'):
    if d == 'first':
        print(f"{'[Expense Tracker]':-^100}")
        d = 'again'
    if d == 'stop':
        return
    u_input = input('"add" to record expenses,      "total" to see the total money spent,     "display" to see the expense history,     "exit" to exit from the program.\nChoose what you would like to do by entering the "action", and clicking Enter: ')

    if u_input.lower() == 'add':
        n_input = input("Enter expense name: ")
        a_amount = int(input("Enter amount spent: "))
        expense.add(n_input,a_amount)
    if u_input.lower() == 'display':
        expense.display()
    if u_input.lower() == 'total':
        expense.total()
    if u_input.lower() == 'exit':
        d = 'stop'
    main(d)
if __name__ =='__main__':
    main()