import random

def get_pencils_count():
    while True:
        pencils_input = input("How many pencils would you like to use:\n> ")
        if not pencils_input.isdigit():
            print("The number of pencils should be numeric")
            continue

        pencils_count = int(pencils_input)
        if pencils_count == 0:
            print("The number of pencils should be positive")
            continue

        return pencils_count


def get_first_player(player, bot):
    while True:
        # Изменил имя переменной в input, чтобы не перекрывать аргументы
        choice = input(f"Who will be the first ({player}, {bot})?\nYou are {player}, and {bot} is the bot.\n> ").strip()
        if choice not in [player, bot]:
            print(f"Choose between '{player}' and '{bot}'")
            continue
        return choice


def bot_move(pencils_left):
    # Выигрышная стратегия: оставить противнику количество олимпиад, кратное 4, плюс 1
    # То есть позицию (4n + 1)
    target = (pencils_left - 1) % 4
    if target == 0:
        # Если бот в проигрышной позиции (уже 4n+1), берем 1 или рандом
        return 1 if pencils_left == 1 else random.randint(1, min(3, pencils_left))
    return target


def game():
    player_name = "John"
    bot_name = "Jack"

    total_pencils = get_pencils_count()
    active_player = get_first_player(player_name, bot_name)

    while total_pencils > 0:
        print("|" * total_pencils)
        print(f"{active_player}'s turn!")

        if active_player == player_name:
            user_choice = input("> ")

            if not user_choice.isdigit() or user_choice not in ['1', '2', '3']:
                print("Possible values: '1', '2' or '3'")
                continue

            pencils_taken = int(user_choice)
            if pencils_taken > total_pencils:
                print("Too many pencils were taken")
                continue
        else:
            # Ход бота
            pencils_taken = bot_move(total_pencils)
            print(pencils_taken)

        total_pencils -= pencils_taken

        if total_pencils == 0:
            # Побеждает тот, кто НЕ брал последний карандаш
            winner = bot_name if active_player == player_name else player_name
            print(f"{winner} won!")
            break

        # Смена хода: если был John, станет Jack, и наоборот
        active_player = bot_name if active_player == player_name else player_name

if __name__ == "__main__":

    game()
import random

def get_pencils_count():
    while True:
        pencils_input = input("How many pencils would you like to use:\n> ")
        if not pencils_input.isdigit():
            print("The number of pencils should be numeric")
            continue

        pencils_count = int(pencils_input)
        if pencils_count == 0:
            print("The number of pencils should be positive")
            continue

        return pencils_count


def get_first_player(player, bot):
    while True:
        # Изменил имя переменной в input, чтобы не перекрывать аргументы
        choice = input(f"Who will be the first ({player}, {bot})?\nYou are {player}, and {bot} is the bot.\n> ").strip()
        if choice not in [player, bot]:
            print(f"Choose between '{player}' and '{bot}'")
            continue
        return choice


def bot_move(pencils_left):
    # Выигрышная стратегия: оставить противнику количество олимпиад, кратное 4, плюс 1
    # То есть позицию (4n + 1)
    target = (pencils_left - 1) % 4
    if target == 0:
        # Если бот в проигрышной позиции (уже 4n+1), берем 1 или рандом
        return 1 if pencils_left == 1 else random.randint(1, min(3, pencils_left))
    return target


def game():
    player_name = "John"
    bot_name = "Jack"

    total_pencils = get_pencils_count()
    active_player = get_first_player(player_name, bot_name)

    while total_pencils > 0:
        print("|" * total_pencils)
        print(f"{active_player}'s turn!")

        if active_player == player_name:
            user_choice = input("> ")

            if not user_choice.isdigit() or user_choice not in ['1', '2', '3']:
                print("Possible values: '1', '2' or '3'")
                continue

            pencils_taken = int(user_choice)
            if pencils_taken > total_pencils:
                print("Too many pencils were taken")
                continue
        else:
            # Ход бота
            pencils_taken = bot_move(total_pencils)
            print(pencils_taken)

        total_pencils -= pencils_taken

        if total_pencils == 0:
            # Побеждает тот, кто НЕ брал последний карандаш
            winner = bot_name if active_player == player_name else player_name
            print(f"{winner} won!")
            break

        # Смена хода: если был John, станет Jack, и наоборот
        active_player = bot_name if active_player == player_name else player_name

if __name__ == "__main__":

    game()