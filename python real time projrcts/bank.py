#Bank Manage system
import json

# Load data from file
def load_data():
    try:
        with open("bank_data.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}

# Save data to file
def save_data(accounts):
    with open("bank_data.json", "w") as file:
        json.dump(accounts, file)

# Create account
def create_account(accounts):
    acc_no = input("Enter account number: ")

    if acc_no in accounts:
        print("Account already exists!")
        return

    name = input("Enter account holder name: ")

    try:
        balance = float(input("Enter initial balance: "))
    except ValueError:
        print("Invalid amount!")
        return

    accounts[acc_no] = {"name": name, "balance": balance}
    save_data(accounts)
    print("Account created successfully!")

# Deposit money
def deposit(accounts):
    acc_no = input("Enter account number: ")

    if acc_no not in accounts:
        print("Account not found!")
        return

    try:
        amount = float(input("Enter amount to deposit: "))
    except ValueError:
        print("Invalid amount!")
        return

    accounts[acc_no]["balance"] += amount
    save_data(accounts)
    print("Amount deposited successfully!")

# Withdraw money
def withdraw(accounts):
    acc_no = input("Enter account number: ")

    if acc_no not in accounts:
        print("Account not found!")
        return

    try:
        amount = float(input("Enter amount to withdraw: "))
    except ValueError:
        print("Invalid amount!")
        return

    if accounts[acc_no]["balance"] >= amount:
        accounts[acc_no]["balance"] -= amount
        save_data(accounts)
        print("Withdrawal successful!")
    else:
        print("Insufficient balance!")

# Check balance
def check_balance(accounts):
    acc_no = input("Enter account number: ")

    if acc_no in accounts:
        print("Account Holder:", accounts[acc_no]["name"])
        print("Available Balance:", accounts[acc_no]["balance"])
    else:
        print("Account not found!")

# Main program
def main():
    accounts = load_data()

    while True:
        print("\n------ BANK MANAGEMENT SYSTEM ------")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_account(accounts)
        elif choice == "2":
            deposit(accounts)
        elif choice == "3":
            withdraw(accounts)
        elif choice == "4":
            check_balance(accounts)
        elif choice == "5":
            print("Thank you for using Bank Management System!")
            break
        else:
            print("Invalid choice! Please try again.")

# Run program
if __name__ == "__main__":
    main()
