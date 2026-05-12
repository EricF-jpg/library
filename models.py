class Book:
    def __init__(self, id, title, author, is_borrowed):
        self.id = id
        self.title = title
        self.author = author
        self.is_borrowed = bool(is_borrowed)

    def __str__(self):
        status = "Выдана" if self.is_borrowed else "Доступна"
        return f"{self.id} | {self.title} | {self.author} | {status}"


class Borrowing:
    def __init__(self, book_id, title, user_name, borrow_date):
        self.book_id = book_id
        self.title = title
        self.user_name = user_name
        self.borrow_date = borrow_date

    def __str__(self):
        return f"{self.book_id} | {self.title} | {self.user_name} | {self.borrow_date}"
    

    