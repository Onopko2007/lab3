import sys
import os
import re
from datetime import datetime

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QListWidget, QAction,
    QFileDialog, QMessageBox, QStatusBar
)
from PyQt5.QtCore import Qt

LOG_NAME = "script18.log"

# тот же шаблон, что и в задании №4
pattern = re.compile(r"[A-Za-z]:\\(?:[^\s\\]+\\)*[^\s\\]+")


def format_bytes(n: int) -> str:
    # форматирование с пробелами между тысячами: 2036231 -> "2 036 231 байт"
    s = f"{n:,}".replace(",", " ")
    return f"{s} байт"


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Поиск путей Windows (вариант 10)")
        self.resize(800, 600)

        # список результатов
        self.list_widget = QListWidget()
        self.setCentralWidget(self.list_widget)

        # статусная строка с двумя полями
        self.status = QStatusBar()
        self.setStatusBar(self.status)
        self.status_left = ""
        self.status_right = ""
        self.update_status()

        # проверка существования лога
        if not os.path.exists(LOG_NAME):
            QMessageBox.information(
                self,
                "Информация",
                "Файл лога не найден. Файл будет создан автоматически"
            )

        # меню
        self.create_menus()

    def create_menus(self):
        menubar = self.menuBar()

        # --- меню Файл ---
        file_menu = menubar.addMenu("Файл")
        open_act = QAction("Открыть...", self)
        open_act.triggered.connect(self.open_file)
        file_menu.addAction(open_act)

        # --- меню Лог ---
        log_menu = menubar.addMenu("Лог")

        export_act = QAction("Экспорт...", self)
        export_act.triggered.connect(self.export_list)
        log_menu.addAction(export_act)

        append_log_act = QAction("Добавить в лог", self)
        append_log_act.triggered.connect(self.append_to_log)
        log_menu.addAction(append_log_act)

        view_log_act = QAction("Просмотр", self)
        view_log_act.triggered.connect(self.view_log)
        log_menu.addAction(view_log_act)

    def update_status(self):
        # формально две части, но QStatusBar один — просто склеиваем
        text = self.status_left
        if self.status_right:
            if text:
                text += " | "
            text += self.status_right
        self.status.showMessage(text)

    def add_results_from_file(self, filename: str):
        """Открыть файл, найти все совпадения и добавить в список."""
        try:
            size = os.path.getsize(filename)
        except OSError:
            size = 0

        try:
            with open(filename, encoding="utf-8") as f:
                for line_num, line in enumerate(f, start=1):
                    for m in pattern.finditer(line):
                        pos = m.start() + 1
                        found = m.group()
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        item_text = (
                            f"[{timestamp}] Строка {line_num}, позиция {pos} : "
                            f"найдено '{found}' (файл: {os.path.abspath(filename)})"
                        )
                        self.list_widget.addItem(item_text)

            # обновляем статус
            self.status_left = f"Обработан файл {os.path.abspath(filename)}"
            self.status_right = format_bytes(size)
            self.update_status()

        except FileNotFoundError:
            QMessageBox.warning(self, "Ошибка", "Файл не найден")

    # --- обработчики меню ---

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Открыть файл для поиска",
            "",
            "Текстовые файлы (*.txt);;Все файлы (*.*)"
        )
        if not path:
            return
        self.add_results_from_file(path)

    def export_list(self):
        if self.list_widget.count() == 0:
            QMessageBox.information(self, "Экспорт", "Список пуст, нечего экспортировать")
            return

        path, _ = QFileDialog.getSaveFileName(
            self,
            "Экспорт списка результатов",
            "",
            "Текстовые файлы (*.txt);;Все файлы (*.*)"
        )
        if not path:
            return

        try:
            with open(path, "w", encoding="utf-8") as f:
                for i in range(self.list_widget.count()):
                    f.write(self.list_widget.item(i).text() + "\n")
        except OSError as e:
            QMessageBox.warning(self, "Ошибка", f"Не удалось сохранить файл:\n{e}")

    def append_to_log(self):
        if self.list_widget.count() == 0:
            QMessageBox.information(self, "Лог", "Список пуст, нечего добавлять в лог")
            return

        try:
            with open(LOG_NAME, "a", encoding="utf-8") as f:
                for i in range(self.list_widget.count()):
                    f.write(self.list_widget.item(i).text() + "\n")
        except OSError as e:
            QMessageBox.warning(self, "Ошибка", f"Не удалось записать в лог:\n{e}")
            return

        self.status_left = "Добавлено в лог"
        self.update_status()

    def view_log(self):
        if not os.path.exists(LOG_NAME):
            QMessageBox.information(self, "Лог", "Файл лога не найден")
            return

        reply = QMessageBox.question(
            self,
            "Открыть лог",
            "Вы действительно хотите открыть лог? "
            "Данные последних поисков будут потеряны!",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        if reply != QMessageBox.Yes:
            return

        self.list_widget.clear()

        try:
            with open(LOG_NAME, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.rstrip("\n")
                    if line:
                        self.list_widget.addItem(line)
        except OSError as e:
            QMessageBox.warning(self, "Ошибка", f"Не удалось прочитать лог:\n{e}")
            return

        size = os.path.getsize(LOG_NAME)
        self.status_left = "Открыт лог"
        self.status_right = format_bytes(size)
        self.update_status()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec_())