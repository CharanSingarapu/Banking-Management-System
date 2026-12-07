from bank import Bank  # Banking operations manage chese Bank class import.
from customer import Customer  # Customer object create cheyyadaniki.
from savings_account import SavingsAccount  # Interest display kosam SavingsAccount class import.
from exceptions import AccountNotFoundError, InsufficientBalanceError, InvalidAccountError  # Expected banking errors import.
from uuid import uuid4  # Unique customer ID generate cheyyadaniki.


def read_customer():  # User nunchi customer details collect chese helper function.
    name = input("Name: ").strip()  # Customer name input; extra spaces remove chestham.
    age = int(input("Age: "))  # String age ni integer loki convert chestham.
    mobile = input("Mobile (10 digits): ").strip()  # Mobile number string ga store chestham.
    email = input("Email: ").strip()  # Email input.
    address = input("Address: ").strip()  # Address input.
    return name, age, mobile, email, address  # Five values tuple ga return chestham.


def read_number(prompt="Account number: "):  # Account number input kosam reusable function.
    return input(prompt).strip()  # Account number string ga return chestham.


def read_amount(prompt="Amount (whole Rs.): "):  # Whole rupee amount input helper.
    return int(input(prompt))  # Input text integer ga convert chestham.


def run():  # Main application entry point function.
    try:  # Saved records load ayyetappudu errors handle chestham.
        bank = Bank()  # Bank object create ayyi previous JSON data load avuthundi.
    except (OSError, ValueError, TypeError, KeyError, InvalidAccountError, InsufficientBalanceError) as error:  # File/input/data-related startup errors catch.
        print("Cannot load bank data:", error)  # Saved data issue user ki report chestham.
        return  # Corrupt data overwrite kakunda app start cheyyamu.


    while True:  # Exit select chese varaku menu repeat avuthundi.
        print("\n===== ABC BANK: BANKING MANAGEMENT SYSTEM =====")  # Menu header.
        print("1. Create Account")  # New account option.
        print("2. View Account")  # Account details option.
        print("3. Deposit Money")  # Deposit option.
        print("4. Withdraw Money")  # Withdrawal option.
        print("5. Check Balance")  # Current balance option.
        print("6. Transfer Money")  # Money transfer option.
        print("7. Transaction History")  # Transactions list option.
        print("8. Update Customer")  # Customer data update option.
        print("9. Delete Account")  # Account closure option.
        print("10. Search Account")  # Search option.
        print("11. Display All Accounts")  # All customers accounts option.
        print("12. Exit")  # Save and exit option.
        choice = input("Enter your choice: ").strip()  # User menu choice string ga collect chestham.


        try:  # User input and banking errors valla menu crash kakunda handle chestham.
            if choice == "1":  # Create account select chesthe.
                customer = Customer(str(uuid4()), *read_customer())  # Unique ID and 5 input values tho Customer object create; * tuple unpacking.
                kind = input("Account type (1. Savings / 2. Current): ").strip()  # User desired account type.
                account_type = {"1": "Savings", "2": "Current"}.get(kind, "")  # Choice ni account type text ga map chestham.
                balance = read_amount("Opening balance (whole Rs.): ")  # Initial deposit input.
                account = bank.create_account(customer, account_type, balance)  # Bank method new account create and save chestundi.
                print("Account created successfully:", account.account_number)  # New unique number show chestham.


            elif choice == "2":  # View account option.
                account = bank.find_account(read_number())  # Account number input and lookup.
                account.display_account()  # Account plus customer information show chestham.
                if isinstance(account, SavingsAccount):  # Savings account ayithe matrame.
                    print("Estimated annual interest (whole Rs.):", account.calculate_interest())  # Demo interest estimate display; balance ki credit kaadu.


            elif choice == "3":  # Deposit option.
                number = read_number()  # Account number input.
                amount = read_amount()  # Deposit amount input.
                print("New balance:", bank.deposit_money(number, amount))  # Deposit method call chesi returned balance print chestham.


            elif choice == "4":  # Withdraw option.
                number = read_number()  # Account number input.
                amount = read_amount()  # Withdraw amount input.
                print("New balance:", bank.withdraw_money(number, amount))  # Withdrawal method call and result print.


            elif choice == "5":  # Balance enquiry option.
                account = bank.find_account(read_number())  # Account lookup.
                print("Balance: Rs.", account.check_balance())  # Encapsulated balance method dvara read chestham.


            elif choice == "6":  # Transfer option.
                source = read_number("Sender account: ")  # Sender account number input.
                destination = read_number("Receiver account: ")  # Receiver account number input.
                amount = read_amount()  # Transfer amount input.
                bank.transfer_money(source, destination, amount)  # Bank transfer method execute chestundi.
                print("Transfer successful")  # Success message.


            elif choice == "7":  # Transaction history option.
                bank.show_history(read_number())  # Selected account history display.


            elif choice == "8":  # Customer update option.
                number = read_number()  # Customer associated account number.
                bank.find_account(number)  # Details adige mundu account existence check.
                bank.update_customer(number, *read_customer())  # New details tuple unpack chesi bank method ki pass chestham.
                print("Customer updated")  # Success message.


            elif choice == "9":  # Account deletion option.
                number = read_number()  # Close cheyyalsina account number.
                account = bank.find_account(number)  # Account retrieve chestham.
                print("Current balance: Rs.", account.check_balance())  # Closure mundu payout or due balance show.
                confirm = input("Close account and pay remaining funds? (y/n): ").strip().lower()  # User confirmation input.
                if confirm == "y":  # Yes select chesthe matrame.
                    payout = bank.delete_account(number)  # Closure validations, payout record, save execute.
                    print("Account closed. Simulated payout: Rs.", payout)  # Final simulated payout message.
                else:  # Confirmation yes kaakapothe.
                    print("Closure cancelled")  # Account unchanged ani message.


            elif choice == "10":  # Search account option.
                bank.find_account(read_number()).display_account()  # Lookup successful ayithe details display.


            elif choice == "11":  # All accounts option.
                bank.display_all_accounts()  # Bank method dvara all accounts print.
                print("Total accounts:", len(bank))  # len(bank) automatically Bank.__len__ call chestundi.


            elif choice == "12":  # Exit option.
                bank.save_data()  # Final save before exiting.
                print("Data saved. Thank you!")  # Exit confirmation message.
                break  # while loop stop chestham.


            else:  # 1-12 kakunda input enter chesthe.
                print("Invalid choice. Try again.")  # Error message and next loop.


        except (ValueError, TypeError, AccountNotFoundError, InsufficientBalanceError, InvalidAccountError) as error:  # Expected invalid inputs and bank operation errors catch chestham.
            print("Error:", error)  # Error message show chestham; main menu continue avuthundi.
        except OSError as error:  # Disk write error catch chestham.
            print("Storage error:", error, "- stopping to avoid more changes")  # Save failed ani clear message.
            return  # Storage failure tarvatha further transactions avoid chestham.


if __name__ == "__main__":  # main.py direct ga execute chesinappudu matrame True.
    run()  # Main menu start cheyyadaniki run function call.
