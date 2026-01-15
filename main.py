# To design a bank class, we would have a main Bank class, and a parent account calss with child classes of svaings accoutns and checking accounts
#  each bank account will also have an id, where it would have methods for depositing money and withdrawing money
# To prevent invalid deposists, and withdrawals, for depists they cannot deposit negative money and for withdraws they cannot withdraw more than their balance

class Account:
    def __init__(self, account_id: str, initial_balance: float = 0.0):
        self._account_id = account_id
        self._balance = initial_balance

    def deposit(self, amount: float) -> bool:
        if amount <= 0:
            return False
        self._balance += amount
        return True

    def withdraw(self, amount: float) -> bool:
        if amount > self._balance or amount <= 0:
            return False
        self._balance -= amount
        return True
    
class SavingsAccount(Account):
    def __init__(self, account_id: str, initial_balance: float = 0.0, interest_rate: float = 0.01):
        super().__init__(account_id, initial_balance)
        self._interest_rate = interest_rate

    def apply_interest(self):
        interest = self._balance * self._interest_rate
        self.deposit(interest)

class CheckingAccount(Account):
    def __init__(self, account_id: str, initial_balance: float = 0.0, overdraft_limit: float = 0.0):
        super().__init__(account_id, initial_balance)
        self._overdraft_limit = overdraft_limit

    def withdraw(self, amount: float) -> bool:
        if amount <= 0:
            return False
        if amount > self._balance + self._overdraft_limit:
            return False
        
        self._balance -= amount
        return True

# We will create the main Bank Class that will manage multiple accounts
# It will have the following methods, create`_account, get_account, deposit_to_account, withdraw_from_account
# To transfer from accounts, we will implement a method called transfer_between_accounts, it will take in the from_account_id, to_account_id and amount to transfer
# But first, we will make a map that contains the accounts, with the key being the account id and the value being the account object for O(1) access time, but will have extra space complexity


# We can improvce the bank class by adding a factor method to create accounts based on account type

class Bank:
    def __init__(self):
        self._accounts = {}
        self.account_types = {
            "savings": SavingsAccount,
            "checking": CheckingAccount
        }
    
    def add_account_type(self, account_type: str, account_class):
        self.account_types[account_type] = account_class

    def create_account(self, account_type: str, account_id: str, initial_balance: float = 0.0, **kwargs) -> bool:
        if account_id in self._accounts:
            return False
        
        account_class = self.account_types.get(account_type)
        if not account_class:
            return False
        
        self._accounts[account_id] = account_class(account_id, initial_balance, **kwargs)
        return True

    def get_account(self, account_id: str) -> Account:
        return self._accounts.get(account_id)

    def deposit_to_account(self, account_id: str, amount: float) -> bool:
        account = self.get_account(account_id)
        if account:
            return account.deposit(amount)
        return False

    def withdraw_from_account(self, account_id: str, amount: float) -> bool:
        account = self.get_account(account_id)
        if account:
            return account.withdraw(amount)
        return False

    def transfer_between_accounts(self, from_account_id: str, to_account_id: str, amount: float) -> bool:
        from_account = self.get_account(from_account_id)
        to_account = self.get_account(to_account_id)

        if from_account and to_account and from_account.withdraw(amount):
            to_account.deposit(amount)
            return True
        return False



