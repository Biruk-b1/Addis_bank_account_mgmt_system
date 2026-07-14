from abc import ABC, abstractmethod


class Account(ABC):
    def __init__(self, owner, account_number, balance=0):
        self._balance = balance
        self.owner = owner
        self.account_number = account_number

    @abstractmethod
    def calculate_interest(self):
        """Every account type must define its own interest rule."""
        pass

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        return self._balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        return self._balance

    def statement(self):
        print(f"{self.owner} ({self.account_number}): {self.balance} ETB")


class SavingsAccount(Account):
    def __init__(self, owner, account_number, balance=0, rate=0.05):
        super().__init__(owner, account_number, balance)
        self.rate = rate

    def calculate_interest(self):
        return self._balance * self.rate

    def add_interest(self):
        interest = self.calculate_interest()
        self.deposit(interest)

    def statement(self):
        print(f"[Savings] {self.owner} ({self.account_number}): "
              f"{self.balance} ETB (rate {self.rate:.0%})")


class CurrentAccount(Account):
    def __init__(self, owner, account_number, balance=0, overdraft=1000):
        super().__init__(owner, account_number, balance)
        self.overdraft = overdraft

    def calculate_interest(self):
        # Current accounts earn no interest
        return 0

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance + self.overdraft:
            raise ValueError("Over limit")
        self._balance -= amount
        return self._balance

    def statement(self):
        print(f"[Current] {self.owner} ({self.account_number}): "
              f"{self.balance} ETB (overdraft {self.overdraft})")


if __name__ == "__main__":
    accounts = [
        SavingsAccount("Almaz Bekele", "CBE-1001", 1500, rate=0.05),
        CurrentAccount("Dawit Tesfaye", "CBE-1002", 800, overdraft=1000),
    ]

    accounts[0].add_interest()

    for acc in accounts:
        acc.deposit(100)
        acc.statement()
        print(f"  → Interest: {acc.calculate_interest()}")
