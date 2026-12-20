import json

# Class initialization
class Expense:
    def __init__(self):
        self.expenses = {}
        
    def add(self, name, amount, category):
        name = name.strip().lower()
        category = category.strip().lower()
        if category in self.expenses:
            if name in self.expenses[category]:
                self.expenses[category][name] += amount
            else:
                self.expenses[category][name] = amount
        else:
            self.expenses[category] = {name: amount}
        return self.expenses
    def display(self):
        if not self.expenses:
            return 'There is no Expense to display: First you need to add Expenses.'
        result = 'Here are all the expenses\n\n'
        for c, cv in self.expenses.items():
            result += f'{c}:\n'
            for i, (k, v) in enumerate(cv.items(), start=1):
                result += f'   {i}. {k}: ${v:.2f}\n'
        return result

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

def files():
    try:
        with open('data.json', 'r', encoding='utf-8') as data:
            expense.expenses = json.load(data)
    except (FileNotFoundError, json.JSONDecodeError):
        with open('data.json', 'w', encoding='utf-8') as file:
            json.dump({}, file, indent=2)

def main():
    print(f"{'[Expense Tracker]':-^100}")
    while True:
        u_input = input('"add" to record expenses,      "total" to see the total money spent,     "display" to see the expense history,     "exit" to exit from the program.\nChoose what you would like to do by entering the "action", and clicking Enter: ')
        u_input = u_input.strip().lower()



        if u_input == 'add':
            print('-' * 100)
            

            try:
                c_input = input("Enter category: ")
                c_input = c_input.strip().lower()
                if not c_input:
                    raise ValueError("Invalid Input: category can't be empty")
                n_input = input("Enter expense name: ")
                n_input = n_input.strip().lower()
                if not n_input:
                    raise ValueError("Invalid Input: expense name can't be empty")
                a_amount = float(input("Enter amount spent: "))
                if a_amount <= 0:
                    raise ValueError("Invalid Input: amount has to be greater than 0.")
            except ValueError as e:
                print(f"\nError: {e}")
                print('-' * 100)
                continue
            with open('data.json', 'w', encoding='utf-8') as f:
                json.dump(expense.add(n_input,a_amount,c_input), f, indent=2)
            print("Expense recorded successfully.")
            print('-' * 100)


        
        elif u_input == 'display':
            print(expense.display())
        elif u_input == 'total':
            expense.total()
        elif u_input  == 'exit':
            break
        else:
            print("Invalid input: You must choose from the specified actions.")
if __name__ =='__main__':
    files()
    main()