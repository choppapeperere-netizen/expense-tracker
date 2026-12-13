import json
expenses = []

def load_expenses():
    global expenses
    try:
        with open ("expenses.json" ,"r") as file:
            expenses = json.load(file)
    except (FileNotFoundError, json.JSONDecoder):
        expenses = []

load_expenses()

def add_expense(name, amount, category):
    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }
    expenses.append(expense)

def save_expenses():
        with open("expenses.json", "w") as file:
            json.dump(expenses, file)

def get_total():
    total = 0

    for expense in expenses:
        total += expense["amount"]
    
    return total

def get_by_category(category):
    matches = []

    for expense in expenses:
        if expense["category"] == category:
            matches.append(expense)

    return matches

def main():
    while True:

        print("1. Add expense")
        print("2. Show total")
        print("3. Quit")
        choice = input("Choose: ")
        if choice == "1":
            name = input("Name: ")
            amount = float(input("Amount: "))
            category = input("Category: ")
            add_expense(name, amount, category)
            save_expenses()
        elif choice == "2":
            print(get_total())
        elif choice == "3":
            break

main()


