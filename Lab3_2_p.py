class Taggable:
    """Интерфейс для создания тегов[cite: 50]."""
    def tag(self):
        raise NotImplementedError("Метод tag() должен быть реализован")
class Book(Taggable):
    def __init__(self, author, title):
        if not title:
            raise ValueError("Название книги не может быть пустым")
        self.author = author
        self.title = title
        self.code = None  
    def tag(self):
        """Разбивает название на слова и возвращает те, что с большой буквы."""
        return [word.strip(',.!?') for word in self.title.split() if word[0].isupper()]
    def __str__(self):
        """Форматированный вывод книги[cite: 57, 59]."""
        first_name_initial = self.author.split()[0][0]
        last_name = self.author.split()[-1]
        return f"[{self.code} {first_name_initial}. {last_name} '{self.title}']"
class Library:
    _last_code = 0
    def __init__(self, number, address):
        self.number = number
        self.address = address
        self.books = []

    def __iadd__(self, other):
        """Перегрузка оператора += для добавления книги[cite: 54]."""
        if isinstance(other, Book):
            Library._last_code += 1
            other.code = Library._last_code
            self.books.append(other)
        return self
    def __iter__(self):
        """Позволяет итерироваться по книгам в библиотеке[cite: 56]."""
        return iter(self.books)
# Проверочный код 
try:
    lib = Library(1, '51 Some str., NY')
    lib += Book('Leo Tolstoi', 'War and Peace')
    lib += Book('Charles Dickens', 'David Copperfield')

    for book in lib:
        print(book)
        print(book.tag())
except ValueError as e:
    print(f"Ошибка: {e}")
