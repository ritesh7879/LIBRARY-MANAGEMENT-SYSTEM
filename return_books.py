from utils import books,issued_books

def return_books():
    if len(issued_books) == 0:
        print("No books currently issued.")
    else:
        book_name = input("Enter the book to be returned: ").strip().upper()
        if book_name in issued_books:
            issued_books.remove(book_name)
            books.append(book_name)
            print(f"book - {book_name} has been returned to the library.")
        else:
            print("No such book available in the library.")