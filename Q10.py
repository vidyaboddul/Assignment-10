# ==========================================
#      SIMPLE LIBRARY MANAGEMENT SYSTEM
# ==========================================

# Class to represent a Book
class Book:

    # Constructor
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.status = "Available"

    # Method to issue a book
    def issue_book(self):
        if self.status == "Available":
            self.status = "Issued"
            print(f'"{self.title}" has been issued successfully.')
        else:
            print(f'"{self.title}" is already issued.')

    # Method to return a book
    def return_book(self):
        if self.status == "Issued":
            self.status = "Available"
            print(f'"{self.title}" has been returned successfully.')
        else:
            print(f'"{self.title}" is already available.')

    # Method to display book details
    def show_info(self):
        print("--------------------------------------")
        print("Title  :", self.title)
        print("Author :", self.author)
        print("Status :", self.status)
        print("--------------------------------------")


# List to store all book objects
library = []

# Adding some default books
library.append(Book("Python Programming", "John Smith"))
library.append(Book("Data Science Basics", "Alice Brown"))
library.append(Book("Machine Learning", "Andrew Ng"))


# Menu-Driven Program
while True:

    print("\n========== LIBRARY MENU ==========")
    print("1. Add New Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Show All Books")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    # Add New Book
    if choice == "1":
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        new_book = Book(title, author)
        library.append(new_book)

        print("Book added successfully!")

    # Issue Book
    elif choice == "2":
        title = input("Enter Book Title to Issue: ")

        found = False

        for book in library:
            if book.title.lower() == title.lower():
                book.issue_book()
                found = True
                break

        if not found:
            print("Book not found.")

    # Return Book
    elif choice == "3":
        title = input("Enter Book Title to Return: ")

        found = False

        for book in library:
            if book.title.lower() == title.lower():
                book.return_book()
                found = True
                break

        if not found:
            print("Book not found.")

    # Show All Books
    elif choice == "4":

        if len(library) == 0:
            print("Library is empty.")
        else:
            print("\n------ Library Books ------")
            for book in library:
                book.show_info()

    # Exit
    elif choice == "5":
        print("Thank you for using the Library Management System!")
        break

    # Invalid Choice
    else:
        print("Invalid choice! Please enter a number between 1 and 5.")