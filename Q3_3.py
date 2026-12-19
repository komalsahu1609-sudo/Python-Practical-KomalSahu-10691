# Name: Komal Sahu
# Erp: RU-25-10691
# Unit: 3
# Question No: 3.3

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    def display_books(self):
        print("\n--- Library Books ---")
        if not self.books:
            print("No books available.")
        else:
            for book in self.books:
                status = "Available" if book.available else "Issued"
                print(book.book_id, book.title,
                      book.author, status)

    def search_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                print("Book Found:", book.title)
                return
        print("Book not found!")

    def issue_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.available:
                    book.available = False
                    print("Book issued successfully!")
                else:
                    print("Book already issued.")
                return
        print("Book not found!")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.available:
                    book.available = True
                    print("Book returned successfully!")
                else:
                    print("Book was not issued.")
                return
        print("Book not found!")


# Main Program
library = Library()

while True:
    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        book = Book(book_id, title, author)
        library.add_book(book)

    elif choice == "2":
        library.display_books()

    elif choice == "3":
        book_id = int(input("Enter Book ID: "))
        library.search_book(book_id)

    elif choice == "4":
        book_id = int(input("Enter Book ID: "))
        library.issue_book(book_id)

    elif choice == "5":
        book_id = int(input("Enter Book ID: "))
        library.return_book(book_id)

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")