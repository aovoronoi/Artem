class MarkdownEditor:
    def __init__(self):
        # Накопитель для итогового текста
        self.document_text = ""

        # Список поддерживаемых стилей форматирования
        self.formatters = {
            "plain", "bold", "italic", "header", "link",
            "inline-code", "ordered-list", "unordered-list", "new-line"
        }

        # Служебные команды управления
        self.system_commands = {"!help", "!done", "exit"}

    def display_help(self):
        print("Доступные форматы: " + ", ".join(self.formatters))
        print("Команды: !help (справка), !done (сохранить результат)")

    def _get_row_quantity(self):
        while True:
            try:
                row_count = int(input("Введите число строк: > "))
                if row_count > 0:
                    return row_count
                print("Ошибка: требуется число больше нуля.")
            except ValueError:
                print("Ошибка: некорректный ввод, нужно целое число.")

    def run(self):
        print("Редактор Markdown активен.")
        print("Введите !help для списка команд или exit для выхода.")

        while True:
            command = input("Тип разметки или команда:\n> ").strip().lower()

            if command in self.system_commands:
                if command == "!help":
                    self.display_help()

                elif command == "!done":
                    with open("output.md", "w", encoding="utf-8") as file_obj:
                        file_obj.write(self.document_text)

                    print("Файл output.md сохранен. Работа завершена.")
                    break

                elif command == "exit":
                    print("Завершение без сохранения.")
                    break

                continue

            if command not in self.formatters:
                print("Ошибка: такой опции не существует.")
                continue

            if command == "plain":
                text_value = input("Введите текст: > ")
                self.document_text += text_value

            elif command == "bold":
                text_value = input("Текст для жирного выделения: > ")
                self.document_text += f"**{text_value}**"

            elif command == "italic":
                text_value = input("Текст для курсива: > ")
                self.document_text += f"*{text_value}*"

            elif command == "inline-code":
                code_text = input("Код: > ")
                self.document_text += f"`{code_text}`"

            elif command == "header":
                while True:
                    try:
                        header_level = int(input("Уровень (1-6): > "))

                        if 1 <= header_level <= 6:
                            break

                        print("Диапазон уровней: от 1 до 6.")

                    except ValueError:
                        print("Нужна цифра от 1 до 6.")

                header_text = input("Заголовок: > ")
                self.document_text += f"{'#' * header_level} {header_text}\n"

            elif command == "link":
                link_text = input("Текст ссылки: > ")
                link_url = input("URL: > ")
                self.document_text += f"[{link_text}]({link_url})"

            elif command == "new-line":
                if self.document_text.endswith("\n\n"):
                    pass
                elif self.document_text.endswith("\n"):
                    self.document_text += "\n"
                else:
                    self.document_text += "\n\n"

            elif command in ("ordered-list", "unordered-list"):
                total_rows = self._get_row_quantity()

                if self.document_text and not self.document_text.endswith("\n"):
                    self.document_text += "\n"

                for row_index in range(1, total_rows + 1):
                    list_item = input(f"Строка #{row_index}: > ")

                    if command == "ordered-list":
                        self.document_text += f"{row_index}. {list_item}\n"
                    else:
                        self.document_text += f"* {list_item}\n"

                self.document_text += "\n"

            print("--- Предпросмотр ---")
            print(self.document_text)
            print("--------------------")


if __name__ == "__main__":
    editor = MarkdownEditor()
    editor.run()