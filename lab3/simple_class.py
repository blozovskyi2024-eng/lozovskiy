# Теорія:
# Клас (class) — це шаблон для створення об'єктів, який об'єднує дані (атрибути) та методи.
# Об'єкт (екземпляр) — конкретна реалізація класу в пам'яті.
# Конструктор (__init__) — спеціальний метод, що автоматично викликається під час створення об'єкта
# і задає його початкові атрибути через посилання на поточний екземпляр (self).


class Book:
    def __init__(self, title: str, author: str, year: int) -> None:
        self.title = title
        self.author = author
        self.year = year

    def info(self) -> str:
        return f"«{self.title}» — {self.author} ({self.year})"


my_book = Book("Кобзар", "Тарас Шевченко", 1840)

print(my_book.info())
print("Назва:", my_book.title)
print("Автор:", my_book.author)
print("Рік:", my_book.year)
