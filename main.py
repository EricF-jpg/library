from database import init_db
from services import *


def menu():
    print("\n== Библиотека ==")
    print("1. Добавить книгу")
    print("2. Просмотреть каталог")
    print("3. Выдать книгу")
    print("4. Вернуть книгу")
    print("5. Выданные книги")
    print("6. Удалить книгу")
    print("0. Выход")


def main():
    init_db()

    while True:
        menu()
        choice = input("Выберите действие: ")

        if choice == "1":
            add_book(input("Название: "), input("Автор: "))

        elif choice == "2":
            for book in list_books():
                print(book)

        elif choice == "3":
            borrow_book(int(input("ID: ")), input("Имя: "))

        elif choice == "4":
            return_book(int(input("ID: ")))

        elif choice == "5":
            for b in borrowed_books():
                print(b)

        elif choice == "6":
            delete_book(int(input("ID: ")))

        elif choice == "0":
            break

        else:
            print("Неверный выбор")


if __name__ == "__main__":
    main()


