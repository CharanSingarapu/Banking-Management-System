from account import Account  # Base class ni import chestham.


class CurrentAccount(Account):  # Account class nunchi inherit avuthundi.
    account_type = "Current"  # Current account label.
    overdraft_limit = 5000  # Demo overdraft facility limit Rs. 5000.
    minimum_balance = -overdraft_limit  # Overdraft valla allowed balance -5000 varaku.


    def withdraw(self, amount):  # Current-specific withdrawal method.
        return super().withdraw(amount)  # Parent logic current account minimum -5000 ni use chestundi.
