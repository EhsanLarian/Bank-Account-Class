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


if __name__ == "__main__":
    account = BankAccount("Ali", 5000)
    print(account.balance)          # 5000
    account.deposit(2000)
    print(account.balance)          # 7000
    account.withdraw(1000)
    print(account.balance)          # 6000

    try:
        account.balance = -500
    except ValueError as e:
        print("Caught:", e)         # Caught: Balance can't be negative.