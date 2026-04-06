import re
class StringFormatter:
    def __init__(self, string, delimiter=" "):
        self.string = string
        self.delimiter = delimiter
    def remove_short_words(self, n):
        """Удаляет слова короче n символов, обновляя self.string"""
        words = self.string.split(self.delimiter)
        self.string = self.delimiter.join([word for word in words if len(word) >= n])
    def replace_digits(self):
        """Заменяет цифры на *, обновляя self.string"""
        self.string = re.sub(r'\d', '*', self.string)
    def insert_spaces(self):
        """Вставляет пробелы между всеми символами, обновляя self.string"""
        self.string = " ".join(list(self.string))
    def sort_by_length(self):
        """Сортирует слова по длине, обновляя self.string"""
        words = self.string.split(self.delimiter)
        self.string = self.delimiter.join(sorted(words, key=len))
    def sort_lexicographically(self):
        """Сортирует слова по алфавиту, обновляя self.string"""
        words = self.string.split(self.delimiter)
        self.string = self.delimiter.join(sorted(words))
# Проверка работы
def run_task_4():
    formatter = StringFormatter("your password Williams30112006 is not safen")
    print(f"Исходная строка: {formatter.string}")
    formatter.remove_short_words(4)
    print("После удаления коротких (<4):", formatter.string)
    formatter.replace_digits()
    print("После замены цифр на *:      ", formatter.string)
    formatter.sort_by_length()
    print("Сортировка по длине:        ", formatter.string)
    formatter.sort_lexicographically()
    print("Сортировка по алфавиту:     ", formatter.string)
    formatter.insert_spaces()
    print("Вставка пробелов:           ", formatter.string)

if __name__ == "__main__":
    run_task_4()