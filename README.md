# BankAccount

A small Python class that demonstrates **encapsulation** and **input validation** using
`@property` and `@<name>.setter`. It models a simple bank account that refuses to hold
a negative balance and validates every deposit and withdrawal.

## Features

- `owner` — public attribute holding the account holder's name.
- `balance` — protected via a property; assigning a negative value raises `ValueError`.
- `deposit(amount)` — adds money; rejects zero or negative amounts.
- `withdraw(amount)` — removes money; rejects non-positive amounts and insufficient funds.

## Requirements

- Python 3.8+

No external dependencies.

## Usage

```python
from bank_account import BankAccount

account = BankAccount("Ali", 5000)
print(account.balance)        # 5000

account.deposit(2000)
print(account.balance)        # 7000

account.withdraw(1000)
print(account.balance)        # 6000

# Invalid assignment is rejected by the setter
try:
    account.balance = -500
except ValueError as e:
    print("Caught:", e)       # Caught: Balance can't be negative.