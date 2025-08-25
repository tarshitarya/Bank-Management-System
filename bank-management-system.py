import json
import os

DATA_FILE = 'data.json'

# Load data from JSON
def load_data():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

# Save data to JSON
def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

# Create new account
def create_account(data):
    acc_number = input("Enter account number: ")
    if acc_number in data:
        print("Account already exists.")
        return
    name = input("Enter account holder's name: ")
    balance = float(input("Enter initial deposit: "))
    data[acc_number] = {
        "name": name,
        "balance": balance
    }
    save_data(data)
    print("Account created successfully.")

# View account details
def view_account(data):
    acc_number = input("Enter account number: ")
    if acc_number in data:
        print(f"Name: {data[acc_number]['name']}")
        print(f"Balance: ${data[acc_number]['balance']:.2f}")
    else:
        print("Account not found.")

# Deposit money
def deposit(data):
    acc_number = input("Enter account number: ")
    if acc_number in data:
        amount = float(input("Enter amount to deposit: "))
        data[acc_number]['balance'] += amount
        save_data(data)
        print("Deposit successful.")
    else:
        print("Account not found.")

# Withdraw money
def withdraw(data):
    acc_number = input("Enter account number: ")
    if acc_number in data:
        amount = float(input("Enter amount to withdraw: "))
        if amount > data[acc_number]['balance']:
            print("Insufficient funds.")
        else:
            data[acc_number]['balance'] -= amount
            save_data(data)
            print("Withdrawal successful.")
    else:
        print("Account not found.")

# Menu
def main():
    data = load_data()
    while True:
        print("\n--- Bank Management System ---")
        print("1. Create Account")
        print("2. View Account")
        print("3. Deposit")
        print("4. Withdraw")
        print("5. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            create_account(data)
        elif choice == '2':
            view_account(data)
        elif choice == '3':
            deposit(data)
        elif choice == '4':
            withdraw(data)
        elif choice == '5':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

