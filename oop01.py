

#### Method 01

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def info(self):
        return f"{self.title} by {self.author} ({self.year})"

book1 = Book("2024", "Jamil Ahmed", "2025")
print(book1.info())






###Method 02


class Book:

    def info(self):
        return f"{self.title} by {self.author} ({self.year})"

book1 = Book()
book1.title = "2024"
book1.author = "Jamil Ahmed"
book1.year = "2025"

print(book1.info())

