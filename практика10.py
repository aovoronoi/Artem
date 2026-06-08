class CoffeeMachine:
    """
    Класс, имитирующий работу кофемашины.
    Управляется через состояние (state).
    """

    def __init__(self):
        self.water = 400
        self.milk = 540
        self.beans = 120
        self.cups = 9
        self.cash = 550
        self.current_state = "action"

    def _safe_int_conversion(self, input_text):
        """Вспомогательный метод: пробует превратить текст в число."""
        try:
            return int(input_text)
        except ValueError:
            print("Пожалуйста, введите корректное число!")
            return None

    def handle_input(self, entered_value):
        """
        Главный распределитель команд.
        В зависимости от текущего состояния вызывает нужный метод.
        """
        if self.current_state == "action":
            self.main_menu_handler(entered_value)
        elif self.current_state == "buy":
            self.buy_coffee(entered_value)
        elif self.current_state.startswith("fill"):
            self.fill_resources(entered_value)

    def main_menu_handler(self, selected_action):
        """Обрабатывает основные команды главного меню."""
        if selected_action == "buy":
            self.current_state = "buy"
            print("Что хотите купить? 1 - эспрессо, 2 - латте, 3 - капучино, back – назад:")

        elif selected_action == "fill":
            self.current_state = "fill_water"
            print("Сколько мл воды вы хотите добавить:")

        elif selected_action == "take":
            print(f"Я выдала вам ${self.cash}")
            self.cash = 0

        elif selected_action == "remaining":
            self.display_status()

        elif selected_action == "exit":
            self.current_state = "exit"

        else:
            print("Неизвестная команда. Выберите: buy, fill, take, remaining, exit.")

    def buy_coffee(self, selected_drink):
        """Логика покупки и приготовления кофе."""
        if selected_drink == "back":
            self.current_state = "action"
            return

        coffee_recipes = {
            "1": {"water": 250, "milk": 0, "beans": 16, "cost": 4},
            "2": {"water": 350, "milk": 75, "beans": 20, "cost": 7},
            "3": {"water": 200, "milk": 100, "beans": 12, "cost": 6},
        }

        recipe = coffee_recipes.get(selected_drink)

        if not recipe:
            print("Нет такого варианта.")
            self.current_state = "action"
            return

        if self.water < recipe["water"]:
            print("Извините, не хватает воды!")
        elif self.milk < recipe["milk"]:
            print("Извините, не хватает молока!")
        elif self.beans < recipe["beans"]:
            print("Извините, не хватает зерен!")
        elif self.cups < 1:
            print("Извините, закончились стаканчики!")
        else:
            self.water -= recipe["water"]
            self.milk -= recipe["milk"]
            self.beans -= recipe["beans"]
            self.cups -= 1
            self.cash += recipe["cost"]
            print("Ресурсов достаточно, готовлю ваш кофе!")

        self.current_state = "action"

    def fill_resources(self, entered_amount):
        """
        Пошаговое пополнение запасов.
        """
        amount_value = self._safe_int_conversion(entered_amount)

        if amount_value is None:
            return

        if self.current_state == "fill_water":
            self.water += amount_value
            self.current_state = "fill_milk"
            print("Сколько мл молока добавить:")

        elif self.current_state == "fill_milk":
            self.milk += amount_value
            self.current_state = "fill_beans"
            print("Сколько грамм зерен добавить:")

        elif self.current_state == "fill_beans":
            self.beans += amount_value
            self.current_state = "fill_cups"
            print("Сколько стаканчиков добавить:")

        elif self.current_state == "fill_cups":
            self.cups += amount_value
            self.current_state = "action"

    def display_status(self):
        """Вывод текущих запасов машины."""
        print("\nСостояние кофемашины:")
        print(f"{self.water} мл воды")
        print(f"{self.milk} мл молока")
        print(f"{self.beans} г кофейных зерен")
        print(f"{self.cups} одноразовых стаканчиков")
        print(f"${self.cash} денег внутри\n")


# --- Запуск программы ---
coffee_machine = CoffeeMachine()

while coffee_machine.current_state != "exit":
    if coffee_machine.current_state == "action":
        print("Выберите действие (buy, fill, take, remaining, exit):")

    user_command = input("> ")
    coffee_machine.handle_input(user_command)