import time


class Book:

    def __init__(self, title=None, author=None, year=None):
        self.title = title
        self.author = author
        self.year = year

    def __str__(self):
        return f"Название: {self.title}, Автор: {self.author}, Год: {self.year}"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book: Book):
        self.books.append(book)

    def remove_book(self, title: str) -> str:
        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                return f"Книга: {book.title} убрана из библиотеки"
        return "Такой книги нет в библиотеки"

    def find_book(self, title: str) -> str:
        for book in self.books:
            if book.title == title:
                return f"Информация о книге: {book}."
        return "Такой книги нет в библиотеки"

    def list_books(self):
        if not self.books:
            return "В библиотеке нет книг."
        books_list = f"Список всех книг в библиотеке: "
        for i, book in enumerate(self.books, start=1):
            books_list += f"\n{i}. {book}"

        return books_list

if __name__ == '__main__':
    start_time = time.time()

    library = Library()
    book1 = Book("1984", "Джордж Оруэлл", 1949)
    book2 = Book("Мастер и Маргарита", "Михаил Булгаков", 1967)

    library.add_book(book1)
    library.add_book(book2)

    print(library.remove_book("1984"))
    print(library.find_book("Мастер и Маргарита"))

    end_time = time.time()  # Конец замера времени
    execution_time_ms = (end_time - start_time) * 1000  # Переводим в миллисекунды
    print(f"Результат: {library.list_books()}")
    print(f"Время выполнения: {execution_time_ms:.3f} миллисекунд")
