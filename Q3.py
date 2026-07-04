# Class to represent a Bank Account
class BankAccount:

    # Constructor to initialize account holder and balance
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    # Method to deposit money into the account
    def deposit(self, amount):
        self.balance += amount
        print("₹", amount, "deposited successfully.")

    # Method to withdraw money from the account
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("₹", amount, "withdrawn successfully.")
        else:
            print("Insufficient balance!")

    # Method to display the current balance
    def show_balance(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance: ₹", self.balance)


# Creating a BankAccount object
account1 = BankAccount("Rahul Jindam", 10000)

# Displaying initial balance
account1.show_balance()

# Depositing money
account1.deposit(2000)

# Displaying updated balance
account1.show_balance()

# Withdrawing money
account1.withdraw(5000)

# Displaying final balance
account1.show_balance()

# Trying to withdraw more than available balance
account1.withdraw(10000)