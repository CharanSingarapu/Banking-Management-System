from datetime import datetime  # Transaction timestamp kosam date/time.
from uuid import uuid4  # Unique transaction ID generate cheyyadaniki.


class Transaction:  # Deposit, withdrawal, transfer records kosam class.
    def __init__(self, account_number, transaction_type, amount, description="", transaction_id=None, timestamp=None):  # New transaction properties initialize chestham.
        self.transaction_id = transaction_id or str(uuid4())  # Existing ID unte restore; otherwise random unique ID.
        self.account_number = account_number  # Transaction related bank account number.
        self.transaction_type = transaction_type  # Deposit/Withdrawal/etc type store chestham.
        self.amount = amount  # Transaction amount store chestham.
        self.timestamp = timestamp or datetime.now().isoformat(timespec="seconds")  # Existing timestamp leda current date-time.
        self.description = description  # Additional transaction explanation.


    def display_transaction(self):  # Transaction details show chestham.
        print(self)  # __str__ method ni automatic ga call chestundi.


    def __str__(self):  # Transaction readable display.
        return f"{self.timestamp} | {self.transaction_type} | Rs. {self.amount} | {self.description} | ID: {self.transaction_id}"  # All useful details formatted string lo return.


    def to_dict(self):  # JSON save kosam transaction dictionary.
        return dict(self.__dict__)  # Object instance attributes ni dictionary copy ga return chestham.
