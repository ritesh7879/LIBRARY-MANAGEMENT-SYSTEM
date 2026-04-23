from utils import books

def add_book():
    book_name = input("Enter the book to be added: ").strip().upper()
    books.append(book_name)
    print(f"book - {book_name} has been added to the library.")