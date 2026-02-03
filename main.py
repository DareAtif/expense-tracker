expenses = []

def add_expense():
    amount = float(input("Enter amount: ₹"))
    category = input("Enter category (Food/Travel/Shopping/etc): ")
    note = input("Enter note: ")
    
    expense = {
        "amount": amount,
        "category": category,
        "note": note
    }
    
    expenses.append(expense)
    print("✅ Expense Added!\n")


def view_expenses():
    if not expenses:
        print("No expenses recorded.\n")
        return
    
    print("\n📋 All Expenses:")
    for i, exp in enumerate(expenses, start=1):
        print(f"{i}. ₹{exp['amount']} | {exp['category']} | {exp['note']}")
    print()


def total_expense():
    total = sum(exp["amount"] for exp in expenses)
    print(f"\n💰 Total Expense: ₹{total}\n")


def category_summary():
    summary = {}
    
    for exp in expenses:
        cat = exp["category"]
        summary[cat] = summary.get(cat, 0) + exp["amount"]
    
    print("\n📊 Category-wise Expense:")
    for cat, amt in summary.items():
        print(f"{cat}: ₹{amt}")
    print()


def menu():
    while True:
        print("==== Smart Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category Summary")
        print("5. Exit")
        
        choice = input("Choose option (1-5): ")
        
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("👋 Exiting... Bye!")
            break
        else:
            print("❌ Invalid choice\n")


menu()
