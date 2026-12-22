from datetime import date
expenses=[]
def add_expense():
    amount =float(input("Add Expense Amount:"))
    category=input("Add the category of expense(for eg.food,clothes,books,furniture etc.):")
    description=input("Add Description:")
    today=date.today()
    new_expense={
        "amount": amount,
        "category": category,
        "description": description,
        "date":str(today)
    }
    expenses.append(new_expense)
    print("Expense Added successfully!!")
    print(expenses)
add_expense()