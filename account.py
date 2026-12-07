from datetime import datetime  # Date and time access cheyyadaniki standard module.
from exceptions import InsufficientBalanceError  # Balance error class import.
from validation import validate_amount  # Money input validation function import.


class Account:  # Savings and Current accounts ki parent class.
    account_type = "Account"  # Default account type class attribute.
    minimum_balance = 0  # Base account lo minimum allowed balance zero.


    def __init__(self, account_number, customer, balance=0, created_at=None):  # Account object initial data; balance default zero.
        if type(balance) is not int:  # Stored balance whole rupees lo undali.
            raise TypeError("Balance must be a whole number")  # Invalid type reject chestham.
        if balance < self.minimum_balance:  # Account type rule prakaram opening/stored balance check.
            raise InsufficientBalanceError("Balance below allowed limit")  # Rule fail ayithe account create avvadu.
        self.account_number = account_number  # Unique account number store chestham.
        self.customer = customer  # Customer object ni account tho link chestham.
        self.__balance = balance  # Double underscore name mangling tho balance encapsulate chestham.
        self.created_at = created_at or datetime.now().isoformat(timespec="seconds")  # Existing date unte use chestham, lekapothe ippati date/time.


    def deposit(self, amount):  # Account lo money add chese method.
        validate_amount(amount)  # Deposit positive whole number ga undali.
        self.__balance += amount  # Existing balance ki deposit add chestham.
        return self.__balance  # Updated balance return chestham.


    def withdraw(self, amount):  # Money withdraw chese base method.
        validate_amount(amount)  # Withdrawal amount valid aa ani check chestham.
        if self.__balance - amount < self.minimum_balance:  # Withdraw ayyaka minimum allowed balance check.
            raise InsufficientBalanceError("Withdrawal exceeds allowed balance")  # Funds saripokapothe transaction cancel.
        self.__balance -= amount  # Balance nunchi amount deduct chestham.
        return self.__balance  # Remaining balance return chestham.


    def check_balance(self):  # Private balance ni safely read chese method.
        return self.__balance  # Current balance return chestham.


    def display_account(self):  # Account and customer details show chese method.
        print(self)  # Account __str__ output print chestham.
        self.customer.display_customer()  # Linked customer details display chestham.


    def __str__(self):  # Account readable text representation.
        return f"Account: {self.account_number}, Type: {self.account_type}, Balance: Rs. {self.__balance}, Created: {self.created_at}"  # Account data ni f-string lo display chestham.


    def __repr__(self):  # Debugging display kosam magic method.
        return f"{type(self).__name__}({self.account_number!r})"  # Actual child class name and ID show chestham.


    def __eq__(self, other):  # Rendu account objects == tho compare ayinappudu call avuthundi.
        if not isinstance(other, Account):  # Other object account type kaakapothe check.
            return NotImplemented  # Python ki ee comparison support kaadu ani cheptham.
        return self.account_number == other.account_number  # Account numbers equal ayithe True.


    def to_dict(self):  # Account object ni JSON-friendly dictionary ga convert chestham.
        return dict(account_number=self.account_number, customer=self.customer.to_dict(), account_type=self.account_type, balance=self.__balance, created_at=self.created_at)  # Nested customer dictionary tho account fields return chestham.
