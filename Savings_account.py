from Account import Account

class Savings(Account):

    def __init__(self, owner, balance=0):

        # Calling the parent constructor
        super().__init__(owner, balance)

        # Savings account interest rate
        self.interest_rate = 0.02

        # Withdrawal limit attribute
        self.withdraw_limit = 100

    # Overriding the withdrawal method
    def withdraw(self, amount):

        # Check if amount exceeds withdrawal limit
        if amount > self.withdraw_limit:
            print(f"Withdrawal cannot exceed ${self.withdraw_limit}")

        else:
            # Call parent class withdraw method
            super().withdraw(amount)

    def apply_interest(self):

        interest = self.get_balance() * self.interest_rate

        self.deposit(interest)

        print(f"Interest of ${interest} applied. New balance: ${self.get_balance()}")


# Testing the Savings Account

print("----- Savings Account -----")

savings = Savings("Alice", 1000)

print(f"Initial balance: ${savings.get_balance()}")

# Deposit money
savings.deposit(500)

# Withdrawal greater than limit
savings.withdraw(200)

# Valid withdrawal
savings.withdraw(50)

# Apply interest
savings.apply_interest()