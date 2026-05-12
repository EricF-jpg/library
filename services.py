from database import connect
from models import Book, Borrowing
from datetime import datetime


def add_book(title: str, author: str) -> None:
    if not title.strip() or not author.strip():
        print("Ошибка: название и автор не могут быть пустыми.")
        return
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (title, author) VALUES (?, ?)",
        (title.strip(), author.strip()),
    )
    conn.commit()
    conn.close()
    print(f"Книга «{title}» добавлена.")


def list_books() -> list[Book]:
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, author, is_borrowed FROM books")
    rows = cursor.fetchall()
    conn.close()
    return [Book(*row) for row in rows]


def borrow_book(book_id: int, user_name: str) -> None:
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, author, is_borrowed FROM books WHERE id = ?", (book_id,))
    row = cursor.fetchone()
    if not row:
        print("Книга с таким ID не найдена.")
        conn.close()
        return

    book = Book(*row)
    if book.is_borrowed:
        print("Книга уже выдана.")
        conn.close()
        return

    borrow_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("UPDATE books SET is_borrowed = 1 WHERE id = ?", (book_id,))
    cursor.execute(
        "INSERT INTO borrowings (book_id, user_name, borrow_date) VALUES (?, ?, ?)",
        (book_id, user_name.strip(), borrow_date),
    )
    conn.commit()
    conn.close()
    print(f"Книга «{book.title}» выдана читателю {user_name}.")


def return_book(book_id: int) -> None:
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, author, is_borrowed FROM books WHERE id = ?", (book_id,))
    row = cursor.fetchone()
    if not row:
        print("Книга с таким ID не найдена.")
        conn.close()
        return

    book = Book(*row)
    if not book.is_borrowed:
        print("Эта книга не была выдана.")
        conn.close()
        return

    return_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute("UPDATE books SET is_borrowed = 0 WHERE id = ?", (book_id,))
    cursor.execute(
        """UPDATE borrowings SET return_date = ?
           WHERE book_id = ? AND return_date IS NULL""",
        (return_date, book_id),
    )
    conn.commit()
    conn.close()
    print(f"Книга «{book.title}» возвращена.")


def borrowed_books() -> list[Borrowing]:
    conn = connect()
    cursor = conn.cursor()
    cursor.execute(
        """SELECT b.book_id, bk.title, b.user_name, b.borrow_date
           FROM borrowings b
           JOIN books bk ON bk.id = b.book_id
           WHERE b.return_date IS NULL"""
    )
    rows = cursor.fetchall()
    conn.close()
    return [Borrowing(*row) for row in rows]


def delete_book(book_id: int) -> None:
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, author, is_borrowed FROM books WHERE id = ?", (book_id,))
    row = cursor.fetchone()
    if not row:
        print("Книга с таким ID не найдена.")
        conn.close()
        return

    book = Book(*row)
    if book.is_borrowed:
        print("Нельзя удалить книгу, которая сейчас выдана.")
        conn.close()
        return

    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
    print(f"Книга «{book.title}» удалена.")


    