class Book:
    def __init__(self, title, author, isbn, category, is_borrowed=False):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.category = category
        self.is_borrowed = is_borrowed

    def __repr__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"<Book: {self.title} by {self.author}, {self.category}, {status}>"
