
# Bank Account Management System

class BankAccount:

    def __init__(self, account_number, account_holder, balance):

        self.__account_number = account_number
        self.__account_holder = account_holder
        self.__balance = balance

    # Display account details
    def display_account(self):

        print("\n----- ACCOUNT DETAILS -----")

        print("Account Number:", self.__account_number)
        print("Account Holder:", self.__account_holder)
        print("Available Balance:", self.__balance)

    # Deposit money
    def deposit(self, amount):

        if amount > 0:

            self.__balance += amount

            print("\nAmount Deposited Successfully!")
            print("Deposited Amount:", amount)

        else:

            print("Invalid Deposit Amount!")

    # Withdraw money
    def withdraw(self, amount):

        if amount <= 0:

            print("Invalid Withdrawal Amount!")

        elif amount > self.__balance:

            print("Insufficient Balance!")

        else:

            self.__balance -= amount

            print("\nWithdrawal Successful!")
            print("Withdrawn Amount:", amount)

    # Check balance
    def check_balance(self):

        print("\nCurrent Balance:", self.__balance)

    # Update account holder name
    def update_name(self, new_name):

        if new_name.strip() != "":

            self.__account_holder = new_name

            print("Account Holder Name Updated!")

        else:

            print("Invalid Name!")


# Main program

account = BankAccount(123456, "Avdhut", 10000)

while True:

    print("\n===== BANK MANAGEMENT SYSTEM =====")

    print("1. Display Account Details")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. Update Account Holder Name")
    print("6. Exit")

    choice = int(input("\nEnter Your Choice: "))

    if choice == 1:

        account.display_account()

    elif choice == 2:

        amount = float(input("Enter Deposit Amount: "))

        account.deposit(amount)

    elif choice == 3:

        amount = float(input("Enter Withdrawal Amount: "))

        account.withdraw(amount)

    elif choice == 4:

        account.check_balance()

    elif choice == 5:

        new_name = input("Enter New Account Holder Name: ")

        account.update_name(new_name)

    elif choice == 6:

        print("\nThank You For Using Our Bank!")

        break

    else:

        print("\nInvalid Choice! Please Try Again.")
