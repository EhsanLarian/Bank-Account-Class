class BankAccount:
    def __init__(self,owner,balance):
        self.owner = owner
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self,value):
        if value < 0:
            raise ValueError("Balance can't be negative.")
        
        self._balance = value

    def deposit(self,amount):
        if amount <= 0 :
            raise ValueError("Deposit amount must be positive.")
        
        self.balance += amount

    def withdraw(self,amount):
        if amount <= 0 :
            raise ValueError("Withdrawal amount must be positive.")
        elif amount > self.balance:
            raise ValueError("You don't have enough money.")
        
        self.balance -= amount