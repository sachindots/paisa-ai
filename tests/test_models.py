import pytest

from paisa_ai.models import Account, SavingsAccount, Transaction


def test_account_starts_with_default_or_given_balance():
    assert Account("Meena").balance == 0
    assert Account("Meena", 500).balance == 500
    with pytest.raises(ValueError):
        Account("Meena", -1)


def test_balance_is_read_only():
    account = Account("Meena", 500)
    with pytest.raises(AttributeError):
        account.balance = 1000


def test_deposit_and_withdraw():
    account = Account("Meena", 500)
    account.deposit(100)
    account.withdraw(200)
    assert account.balance == 400


@pytest.mark.parametrize("amount", [0, -10])
@pytest.mark.parametrize("method", ["deposit", "withdraw"])
def test_account_rejects_nonpositive_amounts(method, amount):
    account = Account("Meena", 500)
    with pytest.raises(ValueError):
        getattr(account, method)(amount)
    assert account.balance == 500


def test_cannot_overdraw():
    account = Account("Meena Kirana", 500)
    with pytest.raises(ValueError):
        account.withdraw(800)
    assert account.balance == 500


def test_can_withdraw_entire_balance():
    account = Account("Meena", 500)
    account.withdraw(500)
    assert account.balance == 0


def test_account_string_uses_indian_currency_format():
    assert str(Account("Meena Kirana", 500)) == "Meena Kirana: ₹500"
    assert str(Account("Meena", 123456)) == "Meena: ₹1,23,456"


def test_savings_account_adds_interest():
    account = SavingsAccount("Meena", 500)
    assert isinstance(account, Account)
    account.add_interest(0.1)
    assert account.balance == 550
    account.deposit(50)
    assert account.balance == 600


@pytest.mark.parametrize("rate", [0, -0.1])
def test_savings_account_rejects_nonpositive_interest(rate):
    account = SavingsAccount("Meena", 500)
    with pytest.raises(ValueError):
        account.add_interest(rate)
    assert account.balance == 500


def test_transaction_description():
    assert Transaction(40, "Sharma Chai Stall").describe() == "Paid ₹40 to Sharma Chai Stall"
    assert Transaction(123456, "Shop").describe() == "Paid ₹1,23,456 to Shop"


@pytest.mark.parametrize("amount", [0, -40])
def test_transaction_rejects_nonpositive_amounts(amount):
    with pytest.raises(ValueError):
        Transaction(amount, "Shop")
