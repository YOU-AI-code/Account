class Account:
    def __init__(self, name, account_no):
        self.name = name
        self.account_no = account_no


    def display(self):
        print(f"Account Holder: {self.name}, Account Number: {self.account_no}")

    def deposit(self, amount):
        print(f"Deposited {amount} to account {self.account_no}")

    def withdraw(self, amount):
        print(f"Withdrew {amount} from account {self.account_no}")

    def get_balance(self):
        print(f"Balance for account {self.account_no} is $1000")  # Placeholder balance

    def transfer(self, amount, target_account):
        print(f"Transferred {amount} from account {self.account_no} to account {target_account.account_no}")

    #def close_account(self):
        #print(f"Account {self.account_no} closed for account holder {self.name}")

    def update_account_info(self, new_name=None, new_account_no=None):
        if new_name:
            self.name = new_name
        if new_account_no:
            self.account_no = new_account_no
        print(f"Updated account info: Account Holder: {self.name}, Account Number: {self.account_no}")

    


name = input("Enter account holder's name: ")
account_no = input("Enter account number: ")

account1 = Account(name, account_no)
account1.display()  # Output: Account Holder: {name}, Account Number: {account_no}
account1.deposit(500)  # Output: Deposited 500 to account {account_no}
account1.withdraw(200)  # Output: Withdrew 200 from account {account_no}
account1.get_balance()  # Output: Balance for account {account_no} is $1000
account2 = Account("Bob", "987654321")
account1.transfer(300, account2)  # Output: Transferred 300 from account {account_no} to account {account2.account_no}
#account1.close_account()  # Output: Account {account_no} closed for account holder {name}
account1.update_account_info(new_name="Alice Smith", new_account_no="123456789")  # Output: Updated account info

