from customer import Customer  # Customer object reconstruction kosam import.
from savings_account import SavingsAccount  # Savings account blueprint.
from current_account import CurrentAccount  # Current account blueprint.
from transaction import Transaction  # Transaction records class.
from exceptions import AccountNotFoundError, InvalidAccountError  # Custom errors import.
from validation import validate_amount  # Transaction amount check function.
from file_handler import load_json, save_json  # JSON storage helpers.


class Bank:  # Accounts and transactions ni manage chese central class.
    def __init__(self):  # Bank object create ayinappudu initializer.
        self.accounts = {}  # Account number key, account object value ga dictionary.
        self.transactions = []  # Transaction objects store chese list.
        self.load_data()  # Previous run records ni disk nunchi load chestham.


    def __len__(self):  # len(bank) call chesinappudu Python ee method ni use chestundi.
        return len(self.accounts)  # Registered accounts count return chestham.


    def create_account(self, customer, account_type, balance):  # New bank account register chese method.
        validate_amount(balance, allow_zero=True)  # Opening deposit zero or positive whole rupees.
        used = [int(n) for n in self.accounts]  # Existing IDs ni integers list ga collect chestham.
        used += [int(t.account_number) for t in self.transactions]  # Closed account IDs kuda reuse kakunda history consider chestham.
        number = str(max(used, default=1000) + 1)  # Largest existing ID + 1; first account 1001.
        if account_type == "Savings":  # User Savings select chesthe.
            account = SavingsAccount(number, customer, balance)  # SavingsAccount object create chestham.
        elif account_type == "Current":  # User Current select chesthe.
            account = CurrentAccount(number, customer, balance)  # CurrentAccount object create chestham.
        else:  # Rendu account types kaakapothe.
            raise InvalidAccountError("Invalid account type")  # Wrong choice ni reject chestham.
        self.accounts[number] = account  # Account ni dictionary lo unique number tho store chestham.
        self.record(number, "Opening", balance, "Account created")  # Opening transaction history create chestham.
        self.save_data()  # Updated accounts and transactions save chestham.
        return account  # New account object return chestham.


    def find_account(self, number):  # Account number batti search.
        if number not in self.accounts:  # Dictionary lo key lekapothe.
            raise AccountNotFoundError("Account not found")  # Custom exception raise chestham.
        return self.accounts[number]  # Matching account object return chestham.


    def record(self, number, kind, amount, description=""):  # Transaction history entry create chese helper.
        self.transactions.append(Transaction(number, kind, amount, description))  # New Transaction object list lo add chestham.


    def deposit_money(self, number, amount):  # Account number batti deposit operation.
        account = self.find_account(number)  # Matching account object retrieve chestham.
        balance = account.deposit(amount)  # Account deposit method call chestham.
        self.record(number, "Deposit", amount)  # Deposit history store chestham.
        self.save_data()  # Changes disk lo save chestham.
        return balance  # Updated balance return chestham.


    def withdraw_money(self, number, amount):  # Withdrawal operation ni manage chestham.
        account = self.find_account(number)  # Account object search chestham.
        balance = account.withdraw(amount)  # Polymorphism: account type withdrawal rule apply avuthundi.
        self.record(number, "Withdrawal", amount)  # Successful withdrawal record chestham.
        self.save_data()  # New balance and history save chestham.
        return balance  # Remaining balance return chestham.


    def transfer_money(self, source, destination, amount):  # Rendu accounts madhya money move chestham.
        validate_amount(amount)  # Transfer mundu amount validate chestham.
        if source == destination:  # Same account ki transfer avoid chestham.
            raise InvalidAccountError("Cannot transfer to the same account")  # Same account transfer reject.
        sender = self.find_account(source)  # Sender exists aa ani check chesi object retrieve.
        receiver = self.find_account(destination)  # Receiver kuda withdrawal mundu validate chestham.
        sender.withdraw(amount)  # Sender balance rule fail ayithe receiver ki deposit jaragadu.
        receiver.deposit(amount)  # Successful withdrawal tarvatha receiver ki money add chestham.
        self.record(source, "Transfer out", amount, f"To {destination}")  # Sender history entry.
        self.record(destination, "Transfer in", amount, f"From {source}")  # Receiver history entry.
        self.save_data()  # Rendu account balances and histories save chestham.


    def show_history(self, number):  # Given account transaction history display.
        history = [t for t in self.transactions if t.account_number == number]  # List comprehension tho matching transactions filter chestham.
        if not history:  # Filter result empty ga unte.
            print("No transactions found")  # History ledu ani display chestham.
        for transaction in history:  # Matching transaction objects okkokkati iterate chestham.
            transaction.display_transaction()  # Prathi transaction details print chestham.


    def update_customer(self, number, name, age, mobile, email, address):  # Existing account customer details update cheyyadam.
        account = self.find_account(number)  # Account find chestham.
        account.customer.update_customer(name, age, mobile, email, address)  # Customer method validate chesi details replace chestundi.
        self.save_data()  # Modified data JSON ki save chestham.


    def delete_account(self, number):  # Account closure operation.
        account = self.find_account(number)  # Account exists aa check chestham.
        balance = account.check_balance()  # Closure mundu remaining funds check chestham.
        if balance < 0:  # Overdraft loan outstanding unte.
            raise InvalidAccountError("Repay overdraft before closing account")  # Negative balance account close cheyyalem.
        self.record(number, "Closure", balance, "Remaining funds paid out at closure")  # Closing balance payout simulation ni record chestham.
        del self.accounts[number]  # Account dictionary nunchi remove chestham.
        self.save_data()  # Account removal save chestham; history retain avuthundi.
        return balance  # Customer ki closing payout amount display kosam return.


    def display_all_accounts(self):  # All accounts display chese method.
        if not self.accounts:  # No accounts case.
            print("No accounts found")  # Empty message.
        for account in self.accounts.values():  # Dictionary values ante account objects.
            account.display_account()  # Each account details show chestham.
            print("-" * 40)  # Readable separator 40 dashes.


    def save_data(self):  # Both lists ni permanent storage lo save chestham.
        save_json("accounts.json", [a.to_dict() for a in self.accounts.values()])  # Accounts objects ni dictionaries list ga convert chestham.
        save_json("transactions.json", [t.to_dict() for t in self.transactions])  # Transactions kuda dictionaries list ga convert chestham.


    def load_data(self):  # Disk nunchi data retrieve chesi objects rebuild chestham.
        for row in load_json("accounts.json"):  # JSON list lo prathi account dictionary iterate chestham.
            customer = Customer(**row["customer"])  # ** dictionary keys ni named arguments ga pass chesi Customer create chestundi.
            kind = row["account_type"]  # Saved account type read chestham.
            classes = {"Savings": SavingsAccount, "Current": CurrentAccount}  # Type label ki corresponding class mapping.
            if kind not in classes:  # Unknown stored type ni check chestham.
                raise InvalidAccountError("Unknown saved account type")  # Invalid data tho continue cheyyakunda stop.
            cls = classes[kind]  # Correct child class select chestham.
            account = cls(row["account_number"], customer, row["balance"], row["created_at"])  # Saved details nunchi object reconstruct chestham.
            if account.account_number in self.accounts:  # Duplicate saved number check.
                raise InvalidAccountError("Duplicate saved account number")  # Incorrect duplicate data reject.
            self.accounts[account.account_number] = account  # Restored object dictionary lo add chestham.
        self.transactions = [Transaction(**row) for row in load_json("transactions.json")]  # Saved transaction dictionaries nunchi objects reconstruct.
