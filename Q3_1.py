# Name: Komal Sahu
# Erp: RU-25-10691
# Unit: 3
# Question No: 3.1

class BankAccount:

    bank_name = "State Bank"

    def __init__(self, account_no, name, balance=0):
        self.__account_no = account_no
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited successfully.")
        else:
            print("Invalid amount.")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Withdrawal successful.")
        else:
            print("Insufficient balance or invalid amount.")

    def show_balance(self):
        print("Account Holder:", self.name)
        print("Account Number:", self.__account_no)
        print("Balance:", self.__balance)

    @classmethod
    def show_bank(cls):
        print("Bank Name:", cls.bank_name)

    @staticmethod
    def welcome():
        print("Welcome to Bank Management System")


# Main Program
BankAccount.welcome()
BankAccount.show_bank()

account = BankAccount(101, "Komal", 5000)

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter amount: "))
        account.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter amount: "))
        account.withdraw(amount)

    elif choice == "3":
        account.show_balance()

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")