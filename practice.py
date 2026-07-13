class Account:
    def init(self, owner, account_number, balance=0):
        self.owner = owner
        self.account_number = account_number
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.__balance:
            raise ValueError("Insufficient funds")
        self.__balance -= amount

    def statement(self):
        print(f"{self.owner} ({self.account_number}): {self.balance} ETB")


# Create two accounts and test them
account1 = Account("Almaz Bekele", "CBE-1001", 1500)
account2 = Account("Dawit Tesfaye", "CBE-1002", 800)

account1.deposit(500)
account1.withdraw(200)
account1.statement()

account2.deposit(300)
account2.statement()