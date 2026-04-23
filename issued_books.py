from utils import books,issued_books

def issue_books():
    if len(books) == 0:
        print("No books available in the library.")
    else:
        book_name = input("Enter the book to be issued: ").strip().upper()
        if book_name in books:
            books.remove(book_name)
            issued_books.append(book_name)
            print(f"book - {book_name} has been issued from the library.")
        else:
            print("No such book available in the library.")