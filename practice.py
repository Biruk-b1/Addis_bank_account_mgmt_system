# ---------------------------------------------------------
# Exercise 1: Book class
# ---------------------------------------------------------
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def describe(self):
        print(f"'{self.title}' by {self.author} - {self.pages} pages")


book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
book2 = Book("Atomic Habits", "James Clear", 320)

book1.describe()
book2.describe()


# ---------------------------------------------------------
# Exercise 2: Product class
# ---------------------------------------------------------
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price  # in ETB
        self.__quantity = quantity  # private now

    @property
    def quantity(self):
        return self.__quantity

    def restock(self, n):
        self.__quantity += n
        print(f"Restocked {n}. New quantity of {self.name}: {self.__quantity}")

    def sell(self, n):
        if n > self.__quantity:
            print(f"Cannot sell {n}. Only {self.__quantity} left of {self.name}.")
            return
        self.__quantity -= n
        print(f"Sold {n}. New quantity of {self.name}: {self.__quantity}")


product1 = Product("Notebook", 55, 10)
product1.restock(5)
product1.sell(3)
print("Quantity via property:", product1.quantity)

# Try to oversell to test the guard
product1.sell(100)


# ---------------------------------------------------------
# Exercise 5: Prove independence between objects
# ---------------------------------------------------------
pen = Product("Pen", 15, 50)
eraser = Product("Eraser", 10, 30)
ruler = Product("Ruler", 20, 20)

print("\nBefore changing pen:")
print(pen.name, pen.quantity)
print(eraser.name, eraser.quantity)
print(ruler.name, ruler.quantity)

pen.sell(45)  # only touch pen

print("\nAfter selling 45 pens:")
print(pen.name, pen.quantity)      # changed
print(eraser.name, eraser.quantity)  # unaffected
print(ruler.name, ruler.quantity)    # unaffected