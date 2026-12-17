"""Tic-Tac-Toe using depth-limited Minimax without alpha-beta pruning."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

Board = tuple[tuple[str, ...], ...]
EMPTY = "."
WIN_LINES = (
    ((0, 0), (0, 1), (0, 2)),
    ((1, 0), (1, 1), (1, 2)),
    ((2, 0), (2, 1), (2, 2)),
    ((0, 0), (1, 0), (2, 0)),
    ((0, 1), (1, 1), (2, 1)),
    ((0, 2), (1, 2), (2, 2)),
    ((0, 0), (1, 1), (2, 2)),
    ((0, 2), (1, 1), (2, 0)),
)


def parse_board(lines: Iterable[str]) -> Board:
    rows = tuple(tuple(line.strip().upper()) for line in lines)
    if len(rows) != 3 or any(len(row) != 3 for row in rows):
        raise ValueError("The board must contain exactly three rows of three cells.")
    if any(cell not in {"X", "O", EMPTY} for row in rows for cell in row):
        raise ValueError("Each cell must be X, O, or .")
    return rows


def winner(board: Board) -> str | None:
    for line in WIN_LINES:
        values = [board[row][column] for row, column in line]
        if values[0] != EMPTY and values.count(values[0]) == 3:
            return values[0]
    return None


def moves(board: Board) -> list[tuple[int, int]]:
    return [
        (row, column)
        for row in range(3)
        for column in range(3)
        if board[row][column] == EMPTY
    ]


def play(board: Board, move: tuple[int, int], symbol: str) -> Board:
    row, column = move
    if board[row][column] != EMPTY:
        raise ValueError("That cell is already occupied.")
    result = [list(current_row) for current_row in board]
    result[row][column] = symbol
    return tuple(tuple(current_row) for current_row in result)


def evaluate(board: Board, computer: str, human: str) -> int:
    """Score open lines: two-in-a-row is worth 10, one-in-a-row is worth 1."""
    score = 0
    for line in WIN_LINES:
        values = [board[row][column] for row, column in line]
        if human not in values:
            score += 10 if values.count(computer) == 2 else 1 if values.count(computer) == 1 else 0
        if computer not in values:
            score -= 10 if values.count(human) == 2 else 1 if values.count(human) == 1 else 0
    return score


def minimax(board: Board, turn: str, computer: str, human: str, depth: int) -> int:
    result = winner(board)
    if result == computer:
        return 1000 + depth
    if result == human:
        return -1000 - depth
    if not moves(board) or depth == 0:
        return evaluate(board, computer, human)

    scores = [minimax(play(board, move, turn), human if turn == computer else computer,
                      computer, human, depth - 1) for move in moves(board)]
    return max(scores) if turn == computer else min(scores)


def best_move(board: Board, computer: str, human: str, depth: int = 9) -> tuple[int, int]:
    available = moves(board)
    if not available:
        raise ValueError("There are no legal moves.")
    scored = [(minimax(play(board, move, computer), human, computer, human, depth - 1), move)
              for move in available]
    return max(scored, key=lambda item: item[0])[1]


def display(board: Board) -> None:
    print("\n  1 2 3")
    for number, row in enumerate(board, 1):
        print(f"{number} {' '.join(row)}")


def single_move_mode() -> None:
    print("Enter three board rows (X, O, .), followed by the current player.")
    board = parse_board(input() for _ in range(3))
    current = input().strip().upper()
    if current not in {"X", "O"}:
        raise ValueError("The current player must be X or O.")
    move = best_move(board, current, "O" if current == "X" else "X")
    updated = play(board, move, current)
    print("Best Move:")
    print(f"Row = {move[0] + 1}")
    print(f"Column = {move[1] + 1}")
    print("\nUpdated Board:")
    print("\n".join("".join(row) for row in updated))


def game_mode() -> None:
    human = input("Choose your symbol (X/O): ").strip().upper()
    if human not in {"X", "O"}:
        raise ValueError("Choose X or O.")
    computer = "O" if human == "X" else "X"
    board: Board = ((EMPTY, EMPTY, EMPTY),) * 3
    turn = "X"
    while not winner(board) and moves(board):
        display(board)
        if turn == human:
            raw = input("Enter row and column (1-3 1-3): ").split()
            if len(raw) != 2 or not all(value.isdigit() for value in raw):
                print("Enter two numbers between 1 and 3.")
                continue
            move = (int(raw[0]) - 1, int(raw[1]) - 1)
            if move not in moves(board):
                print("That is not an available cell.")
                continue
        else:
            move = best_move(board, computer, human, depth=5)
            print(f"Computer chooses row {move[0] + 1}, column {move[1] + 1}.")
        board = play(board, move, turn)
        turn = computer if turn == human else human
    display(board)
    print(f"Winner: {winner(board)}" if winner(board) else "Draw.")


if __name__ == "__main__":
    mode = input("Enter 1 for best move or 2 to play: ").strip()
    try:
        single_move_mode() if mode == "1" else game_mode() if mode == "2" else print("Choose 1 or 2.")
    except ValueError as error:
        print(f"Input error: {error}")