import random
import sys


def print_board(board):
    print()
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print()


def check_winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]
    for a, b, c in wins:
        if board[a] == board[b] == board[c] and board[a] in ("X", "O"):
            return board[a]
    return None


def is_full(board):
    return all(cell in ("X", "O") for cell in board)


def bot_move(board, bot_symbol, human_symbol):
    # 1) Win if possible
    for i in range(9):
        if board[i] not in ("X", "O"):
            board_copy = board[:]
            board_copy[i] = bot_symbol
            if check_winner(board_copy) == bot_symbol:
                return i

    # 2) Block opponent if they can win next
    for i in range(9):
        if board[i] not in ("X", "O"):
            board_copy = board[:]
            board_copy[i] = human_symbol
            if check_winner(board_copy) == human_symbol:
                return i

    # 3) Take center
    if board[4] not in ("X", "O"):
        return 4

    # 4) Take a corner
    corners = [0, 2, 6, 8]
    random.shuffle(corners)
    for c in corners:
        if board[c] not in ("X", "O"):
            return c

    # 5) Take any side
    sides = [1, 3, 5, 7]
    random.shuffle(sides)
    for s in sides:
        if board[s] not in ("X", "O"):
            return s

    return None


def reset_board():
    # Show positions 1..9 on reset
    return [str(i) for i in range(1, 10)]


def main():
    print("=== Tic-Tac-Toe (X vs Bot) ===")
    print("Masukkan nomor 1-9 untuk memilih kotak. Ketik 'q' untuk keluar.")
    human = "X"
    bot = "O"
    board = reset_board()

    while True:
        print_board(board)
        # Player move
        move = input("Giliranmu (1-9): ").strip().lower()
        if move in ("q", "quit", "exit"):
            print("Keluar. Terima kasih telah bermain!")
            sys.exit(0)
        if not move.isdigit() or not (1 <= int(move) <= 9):
            print("Masukkan tidak valid. Coba lagi.")
            continue
        idx = int(move) - 1
        if board[idx] in ("X", "O"):
            print("Kotak sudah terisi. Pilih kotak lain.")
            continue

        board[idx] = human
        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f"Pemenang: {winner} 🎉")
            print("Mengatur ulang papan...\n")
            board = reset_board()
            continue
        if is_full(board):
            print_board(board)
            print("Hasil: Seri! (Tidak ada yang menang) ⚖️")
            print("Mengatur ulang papan...\n")
            board = reset_board()
            continue

        # Bot move
        b_idx = bot_move(board, bot, human)
        if b_idx is not None:
            board[b_idx] = bot
            print(f"Bot memilih kotak {b_idx + 1}.")
        else:
            # Shouldn't happen, but handle gracefully
            print("Bot tidak menemukan langkah. Seri! Mengatur ulang papan...\n")
            board = reset_board()
            continue

        winner = check_winner(board)
        if winner:
            print_board(board)
            print(f"Pemenang: {winner} 🎉")
            print("Mengatur ulang papan...\n")
            board = reset_board()
            continue
        if is_full(board):
            print_board(board)
            print("Hasil: Seri! (Tidak ada yang menang) ⚖️")
            print("Mengatur ulang papan...\n")
            board = reset_board()
            continue


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nKeluar. Sampai jumpa!")
