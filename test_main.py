import pytest
from main import SavingsAccount, CheckingAccount, Bank


class TestSavingsAccount:
    """Tests for SavingsAccount creation, deposit, and withdraw."""

    def test_create_savings_account_default_values(self):
        """Test creating a savings account with default values."""
        account = SavingsAccount("SAV001")
        assert account._account_id == "SAV001"
        assert account._balance == 0.0
        assert account._interest_rate == 0.01

    def test_create_savings_account_with_initial_balance(self):
        """Test creating a savings account with an initial balance."""
        account = SavingsAccount("SAV002", initial_balance=500.0)
        assert account._account_id == "SAV002"
        assert account._balance == 500.0

    def test_create_savings_account_with_custom_interest_rate(self):
        """Test creating a savings account with a custom interest rate."""
        account = SavingsAccount("SAV003", initial_balance=1000.0, interest_rate=0.05)
        assert account._interest_rate == 0.05

    def test_deposit_valid_amount(self):
        """Test depositing a valid positive amount."""
        account = SavingsAccount("SAV004", initial_balance=100.0)
        assert account.deposit(50.0) is True
        assert account._balance == 150.0

    def test_deposit_zero_amount(self):
        """Test depositing zero returns False."""
        account = SavingsAccount("SAV005", initial_balance=100.0)
        assert account.deposit(0) is False
        assert account._balance == 100.0

    def test_deposit_negative_amount(self):
        """Test depositing a negative amount returns False."""
        account = SavingsAccount("SAV006", initial_balance=100.0)
        assert account.deposit(-50.0) is False
        assert account._balance == 100.0

    def test_withdraw_valid_amount(self):
        """Test withdrawing a valid amount within balance."""
        account = SavingsAccount("SAV007", initial_balance=200.0)
        assert account.withdraw(100.0) is True
        assert account._balance == 100.0

    def test_withdraw_entire_balance(self):
        """Test withdrawing the entire balance."""
        account = SavingsAccount("SAV008", initial_balance=200.0)
        assert account.withdraw(200.0) is True
        assert account._balance == 0.0

    def test_withdraw_more_than_balance(self):
        """Test withdrawing more than balance returns False."""
        account = SavingsAccount("SAV009", initial_balance=100.0)
        assert account.withdraw(150.0) is False
        assert account._balance == 100.0

    def test_withdraw_zero_amount(self):
        """Test withdrawing zero returns False."""
        account = SavingsAccount("SAV010", initial_balance=100.0)
        assert account.withdraw(0) is False
        assert account._balance == 100.0

    def test_withdraw_negative_amount(self):
        """Test withdrawing a negative amount returns False."""
        account = SavingsAccount("SAV011", initial_balance=100.0)
        assert account.withdraw(-50.0) is False
        assert account._balance == 100.0


class TestCheckingAccount:
    """Tests for CheckingAccount creation, deposit, and withdraw."""

    def test_create_checking_account_default_values(self):
        """Test creating a checking account with default values."""
        account = CheckingAccount("CHK001")
        assert account._account_id == "CHK001"
        assert account._balance == 0.0
        assert account._overdraft_limit == 0.0

    def test_create_checking_account_with_initial_balance(self):
        """Test creating a checking account with an initial balance."""
        account = CheckingAccount("CHK002", initial_balance=500.0)
        assert account._account_id == "CHK002"
        assert account._balance == 500.0

    def test_create_checking_account_with_overdraft_limit(self):
        """Test creating a checking account with an overdraft limit."""
        account = CheckingAccount("CHK003", initial_balance=100.0, overdraft_limit=200.0)
        assert account._overdraft_limit == 200.0

    def test_deposit_valid_amount(self):
        """Test depositing a valid positive amount."""
        account = CheckingAccount("CHK004", initial_balance=100.0)
        assert account.deposit(50.0) is True
        assert account._balance == 150.0

    def test_deposit_zero_amount(self):
        """Test depositing zero returns False."""
        account = CheckingAccount("CHK005", initial_balance=100.0)
        assert account.deposit(0) is False
        assert account._balance == 100.0

    def test_deposit_negative_amount(self):
        """Test depositing a negative amount returns False."""
        account = CheckingAccount("CHK006", initial_balance=100.0)
        assert account.deposit(-50.0) is False
        assert account._balance == 100.0

    def test_withdraw_valid_amount(self):
        """Test withdrawing a valid amount within balance."""
        account = CheckingAccount("CHK007", initial_balance=200.0)
        assert account.withdraw(100.0) is True
        assert account._balance == 100.0

    def test_withdraw_entire_balance(self):
        """Test withdrawing the entire balance."""
        account = CheckingAccount("CHK008", initial_balance=200.0)
        assert account.withdraw(200.0) is True
        assert account._balance == 0.0

    def test_withdraw_more_than_balance_no_overdraft(self):
        """Test withdrawing more than balance with no overdraft returns False."""
        account = CheckingAccount("CHK009", initial_balance=100.0)
        assert account.withdraw(150.0) is False
        assert account._balance == 100.0

    def test_withdraw_zero_amount(self):
        """Test withdrawing zero returns False."""
        account = CheckingAccount("CHK010", initial_balance=100.0)
        assert account.withdraw(0) is False
        assert account._balance == 100.0

    def test_withdraw_negative_amount(self):
        """Test withdrawing a negative amount returns False."""
        account = CheckingAccount("CHK011", initial_balance=100.0)
        assert account.withdraw(-50.0) is False
        assert account._balance == 100.0


class TestSavingsAccountInterest:
    """Tests for SavingsAccount apply_interest method."""

    def test_apply_interest_default_rate(self):
        """Test applying interest with default 1% rate."""
        account = SavingsAccount("SAV100", initial_balance=1000.0)
        account.apply_interest()
        assert account._balance == 1010.0

    def test_apply_interest_custom_rate(self):
        """Test applying interest with custom 5% rate."""
        account = SavingsAccount("SAV101", initial_balance=1000.0, interest_rate=0.05)
        account.apply_interest()
        assert account._balance == 1050.0

    def test_apply_interest_zero_balance(self):
        """Test applying interest on zero balance."""
        account = SavingsAccount("SAV102", initial_balance=0.0)
        account.apply_interest()
        assert account._balance == 0.0

    def test_apply_interest_multiple_times(self):
        """Test applying interest multiple times compounds correctly."""
        account = SavingsAccount("SAV103", initial_balance=1000.0, interest_rate=0.10)
        account.apply_interest()  # 1000 + 100 = 1100
        account.apply_interest()  # 1100 + 110 = 1210
        assert account._balance == 1210.0


class TestCheckingAccountOverdraft:
    """Tests for CheckingAccount overdraft limit functionality."""

    def test_withdraw_within_overdraft_limit(self):
        """Test withdrawing within the overdraft limit succeeds."""
        account = CheckingAccount("CHK100", initial_balance=100.0, overdraft_limit=200.0)
        assert account.withdraw(250.0) is True
        assert account._balance == -150.0

    def test_withdraw_exactly_at_overdraft_limit(self):
        """Test withdrawing exactly at balance + overdraft limit."""
        account = CheckingAccount("CHK101", initial_balance=100.0, overdraft_limit=200.0)
        assert account.withdraw(300.0) is True
        assert account._balance == -200.0

    def test_withdraw_exceeds_overdraft_limit(self):
        """Test withdrawing more than balance + overdraft limit fails."""
        account = CheckingAccount("CHK102", initial_balance=100.0, overdraft_limit=200.0)
        assert account.withdraw(350.0) is False
        assert account._balance == 100.0

    def test_overdraft_with_zero_balance(self):
        """Test overdraft works when balance is zero."""
        account = CheckingAccount("CHK103", initial_balance=0.0, overdraft_limit=500.0)
        assert account.withdraw(300.0) is True
        assert account._balance == -300.0

    def test_deposit_after_overdraft(self):
        """Test depositing after going into overdraft."""
        account = CheckingAccount("CHK104", initial_balance=100.0, overdraft_limit=200.0)
        account.withdraw(200.0)  # Balance now -100
        assert account._balance == -100.0
        account.deposit(150.0)  # Balance now 50
        assert account._balance == 50.0

    def test_multiple_withdrawals_with_overdraft(self):
        """Test multiple withdrawals using overdraft limit."""
        account = CheckingAccount("CHK105", initial_balance=100.0, overdraft_limit=100.0)
        assert account.withdraw(50.0) is True   # Balance: 50
        assert account.withdraw(100.0) is True  # Balance: -50
        assert account.withdraw(60.0) is False  # Would exceed limit
        assert account._balance == -50.0


class TestBankAccountCreation:
    """Tests for Bank account creation (valid and invalid)."""

    def test_create_savings_account_success(self):
        """Test creating a valid savings account."""
        bank = Bank()
        assert bank.create_account("savings", "SAV001", 500.0) is True
        account = bank.get_account("SAV001")
        assert account is not None
        assert isinstance(account, SavingsAccount)
        assert account._balance == 500.0

    def test_create_checking_account_success(self):
        """Test creating a valid checking account."""
        bank = Bank()
        assert bank.create_account("checking", "CHK001", 300.0) is True
        account = bank.get_account("CHK001")
        assert account is not None
        assert isinstance(account, CheckingAccount)
        assert account._balance == 300.0

    def test_create_checking_account_with_overdraft(self):
        """Test creating a checking account with overdraft limit."""
        bank = Bank()
        assert bank.create_account("checking", "CHK002", 100.0, overdraft_limit=200.0) is True
        account = bank.get_account("CHK002")
        assert account._overdraft_limit == 200.0

    def test_create_savings_account_with_interest_rate(self):
        """Test creating a savings account with custom interest rate."""
        bank = Bank()
        assert bank.create_account("savings", "SAV002", 1000.0, interest_rate=0.05) is True
        account = bank.get_account("SAV002")
        assert account._interest_rate == 0.05

    def test_create_account_duplicate_id_fails(self):
        """Test creating an account with duplicate ID fails."""
        bank = Bank()
        assert bank.create_account("savings", "ACC001", 100.0) is True
        assert bank.create_account("checking", "ACC001", 200.0) is False

    def test_create_account_invalid_type_fails(self):
        """Test creating an account with invalid type fails."""
        bank = Bank()
        assert bank.create_account("invalid_type", "ACC002", 100.0) is False

    def test_create_account_default_balance(self):
        """Test creating an account with default zero balance."""
        bank = Bank()
        assert bank.create_account("savings", "SAV003") is True
        account = bank.get_account("SAV003")
        assert account._balance == 0.0


class TestBankGetAccount:
    """Tests for Bank get_account method (valid and invalid)."""

    def test_get_existing_account(self):
        """Test getting an existing account."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 500.0)
        account = bank.get_account("SAV001")
        assert account is not None
        assert account._account_id == "SAV001"

    def test_get_nonexistent_account(self):
        """Test getting a non-existent account returns None."""
        bank = Bank()
        account = bank.get_account("NONEXISTENT")
        assert account is None

    def test_get_account_after_multiple_creations(self):
        """Test getting correct account after multiple creations."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        bank.create_account("checking", "CHK001", 200.0)
        bank.create_account("savings", "SAV002", 300.0)
        
        assert bank.get_account("SAV001")._balance == 100.0
        assert bank.get_account("CHK001")._balance == 200.0
        assert bank.get_account("SAV002")._balance == 300.0

    def test_get_account_empty_bank(self):
        """Test getting an account from an empty bank."""
        bank = Bank()
        assert bank.get_account("ANY_ID") is None


class TestBankDeposit:
    """Tests for Bank deposit_to_account method (valid and invalid)."""

    def test_deposit_valid_amount(self):
        """Test depositing a valid amount to an existing account."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        assert bank.deposit_to_account("SAV001", 50.0) is True
        assert bank.get_account("SAV001")._balance == 150.0

    def test_deposit_to_nonexistent_account(self):
        """Test depositing to a non-existent account fails."""
        bank = Bank()
        assert bank.deposit_to_account("NONEXISTENT", 100.0) is False

    def test_deposit_zero_amount(self):
        """Test depositing zero amount fails."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        assert bank.deposit_to_account("SAV001", 0) is False
        assert bank.get_account("SAV001")._balance == 100.0

    def test_deposit_negative_amount(self):
        """Test depositing negative amount fails."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        assert bank.deposit_to_account("SAV001", -50.0) is False
        assert bank.get_account("SAV001")._balance == 100.0

    def test_deposit_multiple_times(self):
        """Test multiple deposits accumulate correctly."""
        bank = Bank()
        bank.create_account("checking", "CHK001", 0.0)
        bank.deposit_to_account("CHK001", 100.0)
        bank.deposit_to_account("CHK001", 50.0)
        bank.deposit_to_account("CHK001", 25.0)
        assert bank.get_account("CHK001")._balance == 175.0


class TestBankWithdraw:
    """Tests for Bank withdraw_from_account method (valid and invalid)."""

    def test_withdraw_valid_amount(self):
        """Test withdrawing a valid amount from an existing account."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 200.0)
        assert bank.withdraw_from_account("SAV001", 100.0) is True
        assert bank.get_account("SAV001")._balance == 100.0

    def test_withdraw_from_nonexistent_account(self):
        """Test withdrawing from a non-existent account fails."""
        bank = Bank()
        assert bank.withdraw_from_account("NONEXISTENT", 100.0) is False

    def test_withdraw_more_than_balance(self):
        """Test withdrawing more than balance fails for savings account."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        assert bank.withdraw_from_account("SAV001", 150.0) is False
        assert bank.get_account("SAV001")._balance == 100.0

    def test_withdraw_zero_amount(self):
        """Test withdrawing zero amount fails."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        assert bank.withdraw_from_account("SAV001", 0) is False
        assert bank.get_account("SAV001")._balance == 100.0

    def test_withdraw_negative_amount(self):
        """Test withdrawing negative amount fails."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        assert bank.withdraw_from_account("SAV001", -50.0) is False
        assert bank.get_account("SAV001")._balance == 100.0

    def test_withdraw_entire_balance(self):
        """Test withdrawing entire balance succeeds."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        assert bank.withdraw_from_account("SAV001", 100.0) is True
        assert bank.get_account("SAV001")._balance == 0.0

    def test_withdraw_with_overdraft(self):
        """Test withdrawing with overdraft limit on checking account."""
        bank = Bank()
        bank.create_account("checking", "CHK001", 100.0, overdraft_limit=100.0)
        assert bank.withdraw_from_account("CHK001", 150.0) is True
        assert bank.get_account("CHK001")._balance == -50.0


class TestBankTransfer:
    """Tests for Bank transfer_between_accounts method (valid and invalid)."""

    def test_transfer_valid_amount(self):
        """Test transferring a valid amount between accounts."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 500.0)
        bank.create_account("checking", "CHK001", 100.0)
        assert bank.transfer_between_accounts("SAV001", "CHK001", 200.0) is True
        assert bank.get_account("SAV001")._balance == 300.0
        assert bank.get_account("CHK001")._balance == 300.0

    def test_transfer_from_nonexistent_account(self):
        """Test transferring from non-existent account fails."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 500.0)
        assert bank.transfer_between_accounts("NONEXISTENT", "SAV001", 100.0) is False
        assert bank.get_account("SAV001")._balance == 500.0

    def test_transfer_to_nonexistent_account(self):
        """Test transferring to non-existent account fails."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 500.0)
        assert bank.transfer_between_accounts("SAV001", "NONEXISTENT", 100.0) is False
        assert bank.get_account("SAV001")._balance == 500.0

    def test_transfer_insufficient_funds(self):
        """Test transferring more than balance fails."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        bank.create_account("savings", "SAV002", 50.0)
        assert bank.transfer_between_accounts("SAV001", "SAV002", 200.0) is False
        assert bank.get_account("SAV001")._balance == 100.0
        assert bank.get_account("SAV002")._balance == 50.0

    def test_transfer_zero_amount(self):
        """Test transferring zero amount fails."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        bank.create_account("savings", "SAV002", 50.0)
        assert bank.transfer_between_accounts("SAV001", "SAV002", 0) is False

    def test_transfer_negative_amount(self):
        """Test transferring negative amount fails."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        bank.create_account("savings", "SAV002", 50.0)
        assert bank.transfer_between_accounts("SAV001", "SAV002", -50.0) is False

    def test_transfer_entire_balance(self):
        """Test transferring entire balance succeeds."""
        bank = Bank()
        bank.create_account("savings", "SAV001", 100.0)
        bank.create_account("savings", "SAV002", 0.0)
        assert bank.transfer_between_accounts("SAV001", "SAV002", 100.0) is True
        assert bank.get_account("SAV001")._balance == 0.0
        assert bank.get_account("SAV002")._balance == 100.0

    def test_transfer_with_overdraft(self):
        """Test transfer using overdraft on checking account."""
        bank = Bank()
        bank.create_account("checking", "CHK001", 100.0, overdraft_limit=100.0)
        bank.create_account("savings", "SAV001", 0.0)
        assert bank.transfer_between_accounts("CHK001", "SAV001", 150.0) is True
        assert bank.get_account("CHK001")._balance == -50.0
        assert bank.get_account("SAV001")._balance == 150.0

    def test_transfer_both_accounts_nonexistent(self):
        """Test transferring when both accounts don't exist fails."""
        bank = Bank()
        assert bank.transfer_between_accounts("FAKE1", "FAKE2", 100.0) is False
