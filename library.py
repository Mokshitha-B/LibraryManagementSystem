import csv
from book import Book
class Library:
    def __init__(self, file_path="books.csv"):
        self.file_path = file_path
        self.books = self.load_books()
    def load_books(self):
        books = []
        try:
            with open(self.file_path, mode="r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row:  # avoid empty lines
                        title, author, isbn, category, is_borrowed = row
                        books.append(Book(title, author, isbn, category, is_borrowed == "True"))
        except FileNotFoundError:
            pass
        return books
    def save_books(self):
        with open(self.file_path, mode="w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            for book in self.books:
                writer.writerow([book.title, book.author, book.isbn, book.category, book.is_borrowed])
    def add_book(self, book: Book):
        self.books.append(book)
        self.save_books()
    def list_books(self):
        if not self.books:
            print(" No books available in the library.")
            return
        for book in self.books:
            status = "Borrowed" if book.is_borrowed else "Available"
            print(f"{book.title} | {book.author} | {book.category} | {status}")

    def borrow_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn and not book.is_borrowed:
                book.is_borrowed = True
                self.save_books()
                print(f" You borrowed '{book.title}'")
                return
        print(" Book not available or already borrowed.")

    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn and book.is_borrowed:
                book.is_borrowed = False
                self.save_books()
                print(f"🔄 You returned '{book.title}'")
                return
        print(" Invalid return request.")

    def search_books(self, keyword):
        found = [book for book in self.books if keyword.lower() in book.title.lower() or keyword.lower() in book.author.lower() or keyword.lower() in book.category.lower()]
        if not found:
            print("🔍 No books found.")
        else:
            for book in found:
                status = "Borrowed" if book.is_borrowed else "Available"
                print(f"{book.title} | {book.author} | {book.category} | {status}")
