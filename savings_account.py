from account import Account  # Parent Account class import.


class SavingsAccount(Account):  # Inheritance: Account methods and attributes child class ki vasthayi.
    account_type = "Savings"  # Savings account label.
    minimum_balance = 500  # Demo rule: minimum Rs. 500.
    interest_rate = 4  # Demo annual interest percent (real bank rate kaadu).


    def withdraw(self, amount):  # Method overriding: savings-specific withdrawal.
        return super().withdraw(amount)  # Parent method ni call chestham; self.minimum_balance = 500 rule apply avuthundi.


    def calculate_interest(self):  # Sample annual simple interest calculation.
        return self.check_balance() * self.interest_rate // 100  # Whole rupees interest; // fractional rupees discard chestundi.
