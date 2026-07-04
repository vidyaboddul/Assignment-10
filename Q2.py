# Class to store book details
class Book:

    # Constructor to initialize title, author, and price
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    # Method to display book details
    def show_details(self):
        print("Title :", self.title)
        print("Author:", self.author)
        print("Price : ₹", self.price)
        print("------------------------")


# Creating first book object
book1 = Book("Python Programming", "John Smith", 550)

# Creating second book object
book2 = Book("Data Science Basics", "Alice Brown", 750)

# Displaying details of both books
book1.show_details()
book2.show_details()