# # Q1 
# class Book:
#   def __init__(self, book_id, title, copies):
#     self.book_id = book_id
#     self.title = title
#     # Q3
#     self.__copies = copies

#   #Q2. create object and display with method
#   def display(self):
#     print("Book ID: ", self.book_id)
#     print("Title: ", self.title)
#     print("Total copies: ", self.__copies)

#   def get_copy(self):
#     return self.__copies

#   def set_copy(self, copies):
#     self.__copies = copies

# b = Book(1, "Alchemist", 5)
# b.display()

# print(b.get_copy())
# b.set_copy(8)
# print(b.get_copy())

# b.display()

# class alphabetError(Exception):
#   pass



class Book:
  def __init__(self, book_id, title, copies):
    self.book_id = book_id
    self.title = title

    # Q3 private const with getter and setter
    self.__copies = copies

  def display(self):
    print("Book ID: ", self.book_id)
    print("Title: ", self.title)
    print("No. of copies: ", self.__copies)

  def get_copy(self):
    return self.__copies


  def set_copy(self, copies):
    
    if copies < 0:
      raise ValueError("Invalid")
      #raise alphabetError("Invalid")
    #return self.__copies = copies

    self.__copies = copies

  def issue_book(self):
    if self.__copies == 0:
      print("Out of stock")
    else:
      self.__copies -= 1
      print("No. of copies left: ", self.__copies)

class Library:
  def __init__(self):
    self.book = []

  def add_book(self, b):
    self.book.append(b)

  def show_all(self):
    for b in self.book:
      b.display()

b = Book(2, "Monk who sold his ferrari", 4)
b.display()

l = Library()
l.add_book(Book(3, "Balbharti", 10))
l.show_all()

print(b.get_copy())

try:
  b.set_copy(-2)
except:
 print(ValueError)
finally:
 print("Execution completed.")

print(b.get_copy())

b.display()

b.issue_book()
b.issue_book()
b.issue_book()
