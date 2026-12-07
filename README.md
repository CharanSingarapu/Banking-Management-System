# Banking Management System using Advanced Python

Educational, console-based banking simulation. Not a real banking application.
Runs with Python 3.9+ using only standard-library modules.

## Run
Open the extracted Banking_Management_System folder in VS Code, then run:
```powershell
py main.py
```
Alternatively: `python main.py`.

## Features
Create, view, search, update and close accounts; deposit, withdraw, balance enquiry,
transfer, transaction history, list all accounts, and persistent JSON storage.
Savings and Current accounts use different withdrawal rules through inheritance.

## Demo assumptions
All monetary amounts are whole rupees (no paise); savings minimum is Rs. 500,
annual interest estimate is 4% rounded down to whole rupees, and current overdraft
limit is Rs. 5,000. Interest is an estimate, not credited automatically.
Account closure simulates payout of non-negative balance and retains history.
Mobile validation assumes a 10-digit number; email validation is basic.
No authentication, encryption, or cross-file atomic transactions are implemented.
Use fictional customer information only. JSON files are local plaintext and ignored
by Git; do not upload personal customer information to GitHub.

## Structure
main.py: menu and inputs
bank.py: account management and transactions
customer.py: customer model
account.py: base account model
savings_account.py and current_account.py: specialized accounts
transaction.py: transaction records
exceptions.py: custom errors
validation.py: input validation
file_handler.py: JSON persistence
data/: local JSON files, created on first save if missing

## Quick test
1. Create a Savings account with opening balance 5000.
2. Create a Current account with opening balance 2000.
3. Deposit 1000 to account 1001; withdraw 500 from it.
4. Transfer 1000 from 1001 to 1002.
5. Check balances: 4500 and 3000.
6. Exit, restart, and check balances and transaction history again.
