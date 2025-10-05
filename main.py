from library import Library
from book import Book
def main():
    library = Library()
    while True:
        print("\n Library Management System")
        print("1. Add Book")
        print("2. List All Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Books")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")
        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            isbn = input("Enter book ISBN: ")
            category = input("Enter category: ")
            new_book = Book(title, author, isbn, category)
            library.add_book(new_book)
            print(f"✅ Book '{title}' added successfully!")
        elif choice == "2":
            print("\n--- All Books ---")
            library.list_books()
        elif choice == "3":
            isbn = input("Enter ISBN of the book to borrow: ")
            library.borrow_book(isbn)
        elif choice == "4":
            isbn = input("Enter ISBN of the book to return: ")
            library.return_book(isbn)
        elif choice == "5":
            keyword = input("Enter keyword to search (title/author/category): ")
            library.search_books(keyword)
        elif choice == "6":
            print(" Exiting Library Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
