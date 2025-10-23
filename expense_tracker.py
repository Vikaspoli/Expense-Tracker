import json
import os
import matplotlib.pyplot as plt

# File path to store expenses
DATA_FILE = "data/expenses.json"

# Load existing expenses
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []

# Save expenses to file
def save_data(data):
    os.makedirs("data", exist_ok=True)  # create data folder if it doesn't exist
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Add a new expense
def add_expense(data):
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    data.append({"date": date, "category": category, "amount": amount})
    save_data(data)
    print("✅ Expense added!")

# Show summary of expenses and pie chart
def show_summary(data):
    if not data:
        print("No expenses recorded.")
        return

    summary = {}
    for item in data:
        summary[item["category"]] = summary.get(item["category"], 0) + item["amount"]

    print("\n📊 Expense Summary:")
    for k, v in summary.items():
        print(f"{k}: ${v:.2f}")

    # Plot pie chart
    plt.pie(summary.values(), labels=summary.keys(), autopct='%1.1f%%')
    plt.title("Expenses by Category")
    plt.show()

# Main program loop
def main():
    data = load_data()
    while True:
        print("\n1. Add Expense\n2. Show Summary\n3. Exit")
        choice = input("Enter choice: ")
        if choice == "1":
            add_expense(data)
        elif choice == "2":
            show_summary(data)
        elif choice == "3":
            print("Exiting program. Goodbye!")
            break
        else:
            print("❌ Invalid choice, try again.")

if __name__ == "__main__":
    main()
