import random


def get_pencils_count():
    while True:
        user_input = input("How many pencils would you like to use:\n> ")

        if not user_input.isdigit():
            print("The number of pencils should be numeric")
            continue

        pencils_amount = int(user_input)

        if pencils_amount == 0:
            print("The number of pencils should be positive")
            continue

        return pencils_amount


def get_first_player(first_name, second_name):
    while True:
        current_choice = input(
            f"Who will be the first ({first_name}, {second_name})?\n"
            f"You are {first_name}, and {second_name} is the bot.\n> "
        ).strip()

        if current_choice not in [first_name, second_name]:
            print(f"Choose between '{first_name}' and '{second_name}'")
            continue

        return current_choice


def bot_move(remaining_pencils):
    optimal_move = (remaining_pencils - 1) % 4

    if optimal_move == 0:
        return 1 if remaining_pencils == 1 else random.randint(
            1, min(3, remaining_pencils)
        )

    return optimal_move


def game():
    human_player = "John"
    computer_player = "Jack"

    pencils_left = get_pencils_count()
    current_player = get_first_player(human_player, computer_player)

    while pencils_left > 0:
        print("|" * pencils_left)
        print(f"{current_player}'s turn!")

        if current_player == human_player:
            move_input = input("> ")

            if not move_input.isdigit() or move_input not in ["1", "2", "3"]:
                print("Possible values: '1', '2' or '3'")
                continue

            removed_pencils = int(move_input)

            if removed_pencils > pencils_left:
                print("Too many pencils were taken")
                continue

        else:
            removed_pencils = bot_move(pencils_left)
            print(removed_pencils)

        pencils_left -= removed_pencils

        if pencils_left == 0:
            winner_name = (
                computer_player
                if current_player == human_player
                else human_player
            )
            print(f"{winner_name} won!")
            break

        current_player = (
            computer_player
            if current_player == human_player
            else human_player
        )


if __name__ == "__main__":
    game()