from bank_utils import InsufficientBalanceError, format_money

class Account:
  bank_name = "IMCC Bank"

  def __init__(self, acc_no, name, balance=0):
    self.acc_no = acc_no
    self.name = name
    self.__balance = balance  #encapsulation

  def get_balance(self):      #getter
    return self.__balance

  def deposit(self, amount):
    if amount <= 0:
      raise ValueError("Deposit must be positive")
    self.__balance += amount

  def withdraw(self, amount):
    if amount > self.__balance:
      raise InsufficientBalanceError("Not enough balance")
    self.__balance -= amount

  def display(self):
    print(self.acc_no, self.name, format_money(self.__balance))

class SavingsAccount(Account):
  def __init__(self, acc_no, name, balance=0, rate=4):
    super().__init__(acc_no, name, balance)
    self.rate = rate

  def add_interest(self):
    self.deposit(self.get_balance() * self.rate / 100)

def find_account(accounts, acc_no):
  for acc in accounts:
    if acc.acc_no == acc_no:
      return acc

  return None


accounts = [Account(101, "Riya", 5000), SavingsAccount(102, "Aman", 8000, 5)]

acc = find_account(accounts, 101)
try:
  acc.withdraw(9000)
  print("Withdrawal done")

except InsufficientBalanceError as e:
  print( "Error: ", e)
except AttributeError:
  print("account not found")
finally:
  print("transaction finished.")