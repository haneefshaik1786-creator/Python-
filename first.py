import json
import os
import random
from datetime import datetime

DATA_FILE = "accounts.json"


# -----------------------------
# File Handling
# -----------------------------

def load_accounts():
    if not os.path.exists(DATA_FILE):
        return {}

    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}


def save_accounts(accounts):
    with open(DATA_FILE, "w") as file:
        json.dump(accounts, file, indent=4)


# -----------------------------
# Utility Functions
# -----------------------------

def generate_account_number(accounts):
    while True:
        account_number = str(random.randint(1000000000, 9999999999))

        if account_number not in accounts:
            return account_number


def get_current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def add_transaction(account, transaction_type, amount, description):
    transaction = {
        "date": get_current_time(),
        "type": transaction_type,
        "amount": amount,
        "description": description,
        "balance": account["balance"]
    }

    account["transactions"].append(transaction)


def find_account(accounts):
    account_number = input("Enter account number: ").strip()

    if account_number not in accounts:
        print("\nAccount not found.")
        return None, None

    return account_number, accounts[account_number]


def verify_pin(account):
    pin = input("Enter your 4-digit PIN: ").strip()

    if pin == account["pin"]:
        return True

    print("Incorrect PIN.")
    return False


# -----------------------------
# Create Account
# -----------------------------

def create_account(accounts):
    print("\n========== CREATE ACCOUNT ==========")

    name = input("Enter full name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    phone = input("Enter phone number: ").strip()

    if not phone.isdigit() or len(phone) != 10:
        print("Enter a valid 10-digit phone number.")
        return

    email = input("Enter email: ").strip()

    pin = input("Create a 4-digit PIN: ").strip()

    if not pin.isdigit() or len(pin) != 4:
        print("PIN must contain exactly 4 digits.")
        return

    try:
        initial_deposit = float(input("Enter initial deposit: "))
    except ValueError:
        print("Invalid amount.")
        return

    if initial_deposit < 0:
        print("Deposit cannot be negative.")
        return

    account_number = generate_account_number(accounts)

    accounts[account_number] = {
        "name": name,
        "phone": phone,
        "email": email,
        "pin": pin,
        "balance": initial_deposit,
        "created_date": get_current_time(),
        "transactions": []
    }

    add_transaction(
        accounts[account_number],
        "Deposit",
        initial_deposit,
        "Initial account deposit"
    )

    save_accounts(accounts)

    print("\nAccount created successfully!")
    print("--------------------------------")
    print(f"Account Holder : {name}")
    print(f"Account Number : {account_number}")
    print(f"Balance        : ₹{initial_deposit:.2f}")
    print("--------------------------------")


# -----------------------------
# Deposit Money
# -----------------------------

def deposit_money(accounts):
    print("\n========== DEPOSIT MONEY ==========")

    account_number, account = find_account(accounts)

    if account is None:
        return

    if not verify_pin(account):
        return

    try:
        amount = float(input("Enter deposit amount: "))
    except ValueError:
        print("Invalid amount.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    account["balance"] += amount

    add_transaction(
        account,
        "Deposit",
        amount,
        "Money deposited"
    )

    save_accounts(accounts)

    print(f"\n₹{amount:.2f} deposited successfully.")
    print(f"Current balance: ₹{account['balance']:.2f}")


# -----------------------------
# Withdraw Money
# -----------------------------

def withdraw_money(accounts):
    print("\n========== WITHDRAW MONEY ==========")

    account_number, account = find_account(accounts)

    if account is None:
        return

    if not verify_pin(account):
        return

    try:
        amount = float(input("Enter withdrawal amount: "))
    except ValueError:
        print("Invalid amount.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    if amount > account["balance"]:
        print("Insufficient balance.")
        return

    account["balance"] -= amount

    add_transaction(
        account,
        "Withdrawal",
        amount,
        "Money withdrawn"
    )

    save_accounts(accounts)

    print(f"\n₹{amount:.2f} withdrawn successfully.")
    print(f"Current balance: ₹{account['balance']:.2f}")


# -----------------------------
# Check Balance
# -----------------------------

def check_balance(accounts):
    print("\n========== CHECK BALANCE ==========")

    account_number, account = find_account(accounts)

    if account is None:
        return

    if not verify_pin(account):
        return

    print("\n--------------------------------")
    print(f"Account Holder : {account['name']}")
    print(f"Account Number : {account_number}")
    print(f"Balance        : ₹{account['balance']:.2f}")
    print("--------------------------------")


# -----------------------------
# Account Details
# -----------------------------

def account_details(accounts):
    print("\n========== ACCOUNT DETAILS ==========")

    account_number, account = find_account(accounts)

    if account is None:
        return

    if not verify_pin(account):
        return

    print("\n--------------------------------")
    print(f"Name          : {account['name']}")
    print(f"Account Number: {account_number}")
    print(f"Phone         : {account['phone']}")
    print(f"Email         : {account['email']}")
    print(f"Balance       : ₹{account['balance']:.2f}")
    print(f"Created Date  : {account['created_date']}")
    print("--------------------------------")


# -----------------------------
# Transfer Money
# -----------------------------

def transfer_money(accounts):
    print("\n========== MONEY TRANSFER ==========")

    sender_number, sender = find_account(accounts)

    if sender is None:
        return

    if not verify_pin(sender):
        return

    receiver_number = input("Enter receiver account number: ").strip()

    if receiver_number not in accounts:
        print("Receiver account not found.")
        return

    if receiver_number == sender_number:
        print("You cannot transfer money to the same account.")
        return

    receiver = accounts[receiver_number]

    try:
        amount = float(input("Enter transfer amount: "))
    except ValueError:
        print("Invalid amount.")
        return

    if amount <= 0:
        print("Amount must be greater than zero.")
        return

    if amount > sender["balance"]:
        print("Insufficient balance.")
        return

    sender["balance"] -= amount
    receiver["balance"] += amount

    add_transaction(
        sender,
        "Transfer",
        amount,
        f"Transferred to account {receiver_number}"
    )

    add_transaction(
        receiver,
        "Transfer",
        amount,
        f"Received from account {sender_number}"
    )

    save_accounts(accounts)

    print("\nTransfer successful!")
    print(f"₹{amount:.2f} transferred to {receiver_number}")
    print(f"Your remaining balance: ₹{sender['balance']:.2f}")


# -----------------------------
# Transaction History
# -----------------------------

def transaction_history(accounts):
    print("\n========== TRANSACTION HISTORY ==========")

    account_number, account = find_account(accounts)

    if account is None:
        return

    if not verify_pin(account):
        return

    transactions = account["transactions"]

    if not transactions:
        print("No transactions found.")
        return

    print()

    for index, transaction in enumerate(transactions, start=1):
        print(f"Transaction #{index}")
        print(f"Date        : {transaction['date']}")
        print(f"Type        : {transaction['type']}")
        print(f"Amount      : ₹{transaction['amount']:.2f}")
        print(f"Description : {transaction['description']}")
        print(f"Balance     : ₹{transaction['balance']:.2f}")
        print("----------------------------------------")


# -----------------------------
# Change PIN
# -----------------------------

def change_pin(accounts):
    print("\n========== CHANGE PIN ==========")

    account_number, account = find_account(accounts)

    if account is None:
        return

    if not verify_pin(account):
        return

    new_pin = input("Enter new 4-digit PIN: ").strip()

    if not new_pin.isdigit() or len(new_pin) != 4:
        print("PIN must contain exactly 4 digits.")
        return

    confirm_pin = input("Confirm new PIN: ").strip()

    if new_pin != confirm_pin:
        print("PINs do not match.")
        return

    account["pin"] = new_pin

    save_accounts(accounts)

    print("PIN changed successfully.")


# -----------------------------
# Close Account
# -----------------------------

def close_account(accounts):
    print("\n========== CLOSE ACCOUNT ==========")

    account_number, account = find_account(accounts)

    if account is None:
        return

    if not verify_pin(account):
        return

    if account["balance"] != 0:
        print(
            f"Account cannot be closed because the balance is "
            f"₹{account['balance']:.2f}."
        )
        print("Please withdraw or transfer the remaining money first.")
        return

    confirmation = input(
        "Are you sure you want to close this account? (yes/no): "
    ).lower()

    if confirmation != "yes":
        print("Account closure cancelled.")
        return

    del accounts[account_number]

    save_accounts(accounts)

    print("Account closed successfully.")


# -----------------------------
# Main Menu
# -----------------------------

def main_menu():
    accounts = load_accounts()

    while True:
        print("\n")
        print("==========================================")
        print("       PYTHON BANK MANAGEMENT SYSTEM")
        print("==========================================")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Account Details")
        print("6. Transfer Money")
        print("7. Transaction History")
        print("8. Change PIN")
        print("9. Close Account")
        print("10. Exit")
        print("==========================================")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            create_account(accounts)

        elif choice == "2":
            deposit_money(accounts)

        elif choice == "3":
            withdraw_money(accounts)

        elif choice == "4":
            check_balance(accounts)

        elif choice == "5":
            account_details(accounts)

        elif choice == "6":
            transfer_money(accounts)

        elif choice == "7":
            transaction_history(accounts)

        elif choice == "8":
            change_pin(accounts)

        elif choice == "9":
            close_account(accounts)

        elif choice == "10":
            print("\nThank you for using Python Bank Management System.")
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-10.")


# -----------------------------
# Program Execution
# -----------------------------

if __name__ == "__main__":
    main_menu()