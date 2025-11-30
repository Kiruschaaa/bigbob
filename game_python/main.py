import random
import os
from datetime import datetime


GAME_DIR = "game"
os.makedirs(GAME_DIR, exist_ok=True)

def board_size():
    while True:
        try:
            size = int(input("Выберите размер поля (от 3 до 5): "))
            if 3 <= size <= 5:
                return size
            else:
                print("Размер должен быть от 3 до 5!")
        except ValueError:
            print("Пожалуйста, введите число!")

def create_board(size):
    return list(range(1, size * size + 1))

def draw_board(board, size):
    line = "-----" * size
    print(line)
    for i in range(size):
        row = "|" + "|".join(f" {cell:>2} " for cell in board[i*size : i*size + size]) + "|"
        print(row)
        print(line)

def take_input(board, size, token):
    valid = False
    while not valid:
        answer = input(f"Куда поставим {token}? ")
        try:
            answer = int(answer)
        except ValueError:
            print("Вы ввели не число, повторите попытку!")
            continue
        if 1 <= answer <= size * size:
            idx = answer - 1
            if str(board[idx]) not in "XO":
                board[idx] = token
                valid = True
            else:
                print("Эта клетка уже занята, выбирите другую!")
        else:
            print(f"Введите число от 1 до {size * size}!")

def gen_win_comb(size):
    if size == 3:
        return [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6)
        ]
    elif size == 4:
        return [
            (0, 1, 2, 3), (4, 5, 6, 7), (8, 9, 10, 11), (12, 13, 14, 15),
            (0, 4, 8, 12), (1, 5, 9, 13), (2, 6, 10, 14), (3, 7, 11, 15), 
            (0, 5, 10, 15),
            (3, 6, 9, 12)
        ]
    elif size == 5:
        return [
            (0, 1, 2, 3, 4),
            (5, 6, 7, 8, 9),
            (10, 11, 12, 13, 14),
            (15, 16, 17, 18, 19),
            (20, 21, 22, 23, 24),
    
            (0, 5, 10, 15, 20),
            (1, 6, 11, 16, 21),
            (2, 7, 12, 17, 22),
            (3, 8, 13, 18, 23),
            (4, 9, 14, 19, 24),

            (0, 6, 12, 18, 24),
            (4, 8, 12, 16, 20)
        ]

def check_win(board, win_comb):
    for combo in win_comb:
        first = board[combo[0]]
        if str(first) in "XO":
            if all(board[i] == first for i in combo):
                return first
    return None

def main(board, size, win_comb, first_player, game_number):
    counter = 0
    total_cells = size * size
    while True:
        draw_board(board, size)
        if counter % 2 == 0:
            current = first_player
        else:
            current = "O" if first_player == "X" else "X"
        take_input(board, size, current)
        counter += 1

        winner = check_win(board, win_comb)
        if winner:
            draw_board(board, size)
            print(f"Поздравляем! {winner} выиграл!))))))))))))))))")
            score = os.path.join(GAME_DIR, "Score.txt")
            with open(score, 'a', encoding='utf-8') as f:
                f.write(f"{game_number}. {datetime.now().strftime('%H:%M:%S')} Победа: {winner}\n")
            return

        if counter == total_cells:
            draw_board(board, size)
            print("Ничья!")
            score = os.path.join(GAME_DIR, "Score.txt")
            with open(score, 'a', encoding='utf-8') as f:
                f.write(f"{game_number}. {datetime.now().strftime('%H:%M:%S')} Ничья((((((((((((((((\n")
            return


print("=" * 37)
print("=" * 10, "Крестики-нолики", "=" * 10)
print("=" * 37)

game_number = 1

while True:
    size = board_size()
    board = create_board(size)
    win_comb = gen_win_comb(size)
    first_player = random.choice(["X", "O"])
    print(f"\nИгра началась! Первым ходит: {first_player}\n") 
    main(board, size, win_comb, first_player, game_number)
    game_number += 1

    print("\nХотите сыграть ещё раз? (Да/Нет)")
    answer = input().strip().lower()
    if answer not in ("да", "yes"):
        print("Спасибо за игру! До свидания!")
        break