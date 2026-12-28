class InsufficientBalanceError(Exception):
  pass

def format_money(amount):
  return "Rs. " + str(amount)