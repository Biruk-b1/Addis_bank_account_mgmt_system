"""
bank.py — SOLID-refactored account system with AccountFactory (Factory
pattern) and account alerts (Observer pattern).

Sections:
  1. Account hierarchy (Account, SavingsAccount, CurrentAccount)
  2. Alerts (AlertObserver, SMSAlert, EmailAlert)
  3. AccountFactory
  4. Demo / main
"""

from abc import ABC, abstractmethod


# ---------------------------------------------------------------------------
# 1. Account hierarchy
# ---------------------------------------------------------------------------

class Account(ABC):
    def __init__(self, owner, account_number, balance=0):
        self._balance = balance
        self.owner = owner
        self.account_number = account_number
        self._observers = []

    @abstractmethod
    def calculate_interest(self):
        """Every account type must define its own interest rule."""
        pass

    @property
    def balance(self):
        return self._balance

    # --- Observer subject side -------------------------------------------
    def subscribe(self, observer):
        """Register an AlertObserver to be notified of account events."""
        self._observers.append(observer)

    def unsubscribe(self, observer):
        self._observers.remove(observer)

    def _notify(self, event: str, **details):
        for observer in self._observers:
            observer.update(self, event, **details)

    # --- Core operations ----------------------------------------------------
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self._notify("deposit", amount=amount)
        return self._balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._notify("withdraw", amount=amount)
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
        self._notify("withdraw", amount=amount)
        return self._balance

    def statement(self):
        print(f"[Current] {self.owner} ({self.account_number}): "
              f"{self.balance} ETB (overdraft {self.overdraft})")


# ---------------------------------------------------------------------------
# 2. Alerts (Observer pattern)
# ---------------------------------------------------------------------------

class AlertObserver(ABC):
    """Base class for anything that wants to react to account events."""

    @abstractmethod
    def update(self, account, event: str, **details):
        """Called by an Account when something noteworthy happens."""
        pass


class SMSAlert(AlertObserver):
    """Sends a (simulated) SMS whenever an account event fires."""

    def update(self, account, event: str, **details):
        message = self._build_message(account, event, details)
        self._send_sms(account.owner, message)

    def _build_message(self, account, event, details):
        if event == "withdraw":
            return (f"ALERT: {details['amount']} ETB withdrawn from "
                    f"{account.account_number}. Balance: {account.balance} ETB")
        if event == "deposit":
            return (f"ALERT: {details['amount']} ETB deposited to "
                    f"{account.account_number}. Balance: {account.balance} ETB")
        return f"ALERT: {event} on {account.account_number}"

    def _send_sms(self, owner, message):
        # Simulated send — swap this out for a real SMS gateway later.
        print(f"[SMS to {owner}] {message}")


class EmailAlert(AlertObserver):
    """A second observer type, to prove the pattern is genuinely pluggable."""

    def update(self, account, event: str, **details):
        print(f"[Email to {account.owner}] Event '{event}' on "
              f"{account.account_number} — new balance {account.balance} ETB")


# ---------------------------------------------------------------------------
# 3. AccountFactory
# ---------------------------------------------------------------------------

class AccountFactory:
    """
    Creates accounts by kind, so callers never need to import or know
    about concrete Account subclasses. Adding a new account type later
    means adding an entry to the registry, not rewriting every place
    accounts get created (Open/Closed Principle).
    """

    _registry = {
        "savings": SavingsAccount,
        "current": CurrentAccount,
    }

    @classmethod
    def create(cls, kind: str, owner, account_number, balance=0, **kwargs):
        kind_key = kind.strip().lower()
        if kind_key not in cls._registry:
            valid = ", ".join(cls._registry)
            raise ValueError(f"Unknown account kind '{kind}'. Valid kinds: {valid}")

        account_class = cls._registry[kind_key]
        return account_class(owner, account_number, balance, **kwargs)


# ---------------------------------------------------------------------------
# 4. Demo
# ---------------------------------------------------------------------------

def main():
    # Open accounts via the factory — no direct SavingsAccount/CurrentAccount
    # instantiation here.
    savings = AccountFactory.create(
        "savings", "Almaz Bekele", "CBE-1001", balance=1500, rate=0.05
    )
    current = AccountFactory.create(
        "current", "Dawit Tesfaye", "CBE-1002", balance=800, overdraft=1000
    )

    # Attach observers. Savings gets SMS only; current gets SMS + email,
    # to show alerts are pluggable per account.
    sms = SMSAlert()
    email = EmailAlert()

    savings.subscribe(sms)
    current.subscribe(sms)
    current.subscribe(email)

    print("--- Running transactions ---")
    savings.add_interest()      # triggers deposit -> notifies sms
    savings.deposit(100)        # notifies sms
    current.deposit(200)        # notifies sms + email
    current.withdraw(900)       # goes into overdraft, notifies sms + email

    print("\n--- Statements ---")
    for acc in (savings, current):
        acc.statement()
        print(f"  → Interest: {acc.calculate_interest()}")

    print("\n--- Factory rejects unknown kinds ---")
    try:
        AccountFactory.create("crypto", "Test", "X-0001")
    except ValueError as e:
        print(f"  Caught expected error: {e}")


if __name__ == "__main__":
    main()
