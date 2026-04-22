class Book:
    def __init__(self, title, author, book_id):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.is_available = True

    def __str__(self):
        status = "Available" if self.is_available else "Borrowed"
        return f"{self.book_id} | {self.title} by {self.author} | {status}"


class User:
    def __init__(self, name, user_id):
        self.name = name
        self.user_id = user_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if book.is_available:
            book.is_available = False
            self.borrowed_books.append(book)
            print(f"{self.name} borrowed '{book.title}'")
        else:
            print("Book is not available")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.is_available = True
            self.borrowed_books.remove(book)
            print(f"{self.name} returned '{book.title}'")
        else:
            print("This book was not borrowed by user")


class Library:
    def __init__(self):
        self.books = []
        self.users = []

    def add_book(self, title, author, book_id):
        book = Book(title, author, book_id)
        self.books.append(book)
        print("Book added successfully!")

    def register_user(self, name, user_id):
        user = User(name, user_id)
        self.users.append(user)
        print("User registered successfully!")

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def find_user(self, user_id):
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None

    def display_books(self):
        print("\n📚 Library Books:")
        for book in self.books:
            print(book)


# ----------- Main Program -----------
library = Library()

while True:
    print("\n==== Library Menu ====")
    print("1. Add Book")
    print("2. Register User")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Books")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        title = input("Enter title: ")
        author = input("Enter author: ")
        book_id = input("Enter book ID: ")
        library.add_book(title, author, book_id)

    elif choice == "2":
        name = input("Enter user name: ")
        user_id = input("Enter user ID: ")
        library.register_user(name, user_id)

    elif choice == "3":
        user_id = input("Enter user ID: ")
        book_id = input("Enter book ID: ")
        user = library.find_user(user_id)
        book = library.find_book(book_id)

        if user and book:
            user.borrow_book(book)
        else:
            print("Invalid user or book ID")

    elif choice == "4":
        user_id = input("Enter user ID: ")
        book_id = input("Enter book ID: ")
        user = library.find_user(user_id)
        book = library.find_book(book_id)

        if user and book:
            user.return_book(book)
        else:
            print("Invalid user or book ID")

    elif choice == "5":
        library.display_books()

    elif choice == "6":
        print("Exiting program...")
        break

    else:
        print("Invalid choice, try again!")