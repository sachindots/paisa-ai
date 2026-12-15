"""Simple account and transaction models."""

from paisa_ai.money import format_inr


class Account:
    def __init__(self, owner, balance=0):
        if balance < 0:
            raise ValueError("Balance cannot be negative")
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient balance")
        self._balance -= amount

    def __str__(self):
        return f"{self.owner}: {format_inr(self.balance)}"


class SavingsAccount(Account):
    def add_interest(self, rate):
        if rate <= 0:
            raise ValueError("Rate must be positive")
        self._balance += self.balance * rate


class Transaction:
    def __init__(self, amount, recipient):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.amount = amount
        self.recipient = recipient

    def describe(self):
        return f"Paid {format_inr(self.amount)} to {self.recipient}"
