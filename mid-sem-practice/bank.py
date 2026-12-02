# Q1
class Account:
  def __init__(self, acc_no, holder_name, balance):
    self.acc_no = acc_no
    self.holder_name = holder_name
    #Q3
    self.__balance = balance

  def display(self):
    print("Account no.: ", self.acc_no)
    print("Holder name: ", self.holder_name)
    print("Balance: ", self.__balance)

  def get_balance(self):
    return self.__balance

  def set_balance(self, balance):
    if balance < 0:
      raise ValueError("Invalid")
    self.__balance = balance

#Q2
a1 = Account(123, "xyz", 555)
a2 = Account(456, "abc", 666)

a1.display()
a2.display()

print(a1.get_balance())

try:
  a1.set_balance(-888)
except:
  print(ValueError)
finally:
  print("Execution completed.")

print(a1.get_balance())

a1.display()

# question 1 to 7 have same pattern and topic just a different question
# question 8 to 10 have multiple topic possibilities