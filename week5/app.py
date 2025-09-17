# -------------------------------
# Assignment 1: Design Your Own Class 🏗️
# -------------------------------

# Base class
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
    
    def description(self):
        return f"📖 '{self.title}' by {self.author}, {self.pages} pages."


# Child class inheriting from Book
class EBook(Book):
    def __init__(self, title, author, pages, file_size, format_type):
        super().__init__(title, author, pages)   # Call parent constructor
        self.file_size = file_size   # in MB
        self.format_type = format_type   # e.g. PDF, EPUB
    
    def description(self):
        # Example of polymorphism: overriding parent method
        return f"💻 E-Book: '{self.title}' by {self.author}, {self.pages} pages, {self.file_size}MB [{self.format_type}]"
    
    def download(self):
        return f"⬇️ Downloading '{self.title}' in {self.format_type} format..."


# Example usage
print("=== Assignment 1 Output ===")
book1 = Book("The Hobbit", "J.R.R. Tolkien", 310)
ebook1 = EBook("Python Basics", "Jane Doe", 200, 5, "PDF")

print(book1.description())
print(ebook1.description())
print(ebook1.download())


# -------------------------------
# Activity 2: Polymorphism Challenge 🎭
# -------------------------------

class Animal:
    def move(self):
        raise NotImplementedError("Subclass must implement move()")


class Dog(Animal):
    def move(self):
        return "🐕 The dog runs on four legs."


class Bird(Animal):
    def move(self):
        return "🐦 The bird flies in the sky."


class Fish(Animal):
    def move(self):
        return "🐠 The fish swims in the water."


# Example usage
print("\n=== Activity 2 Output ===")
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    print(animal.move())
