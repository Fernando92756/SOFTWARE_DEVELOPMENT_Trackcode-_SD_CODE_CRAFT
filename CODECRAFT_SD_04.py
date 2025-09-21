def print_board(board):
    for i in range(9):
        row = ""
        for j in range(9):
            if j % 3 == 0 and j != 0:
                row += " | "
            row += str(board[i][j]) if board[i][j] != 0 else "."
            row += " "
        print(row)
        if (i + 1) % 3 == 0 and i != 8:
            print("-" * 21)

def find_empty_location(board):
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return i, j
    return None

def is_safe(board, row, col, num):
    # Verifica linha
    if num in board[row]:
        return False
    # Verifica coluna
    for i in range(9):
        if board[i][col] == num:
            return False
    # Verifica 3x3 bloco
    start_row = row - row % 3
    start_col = col - col % 3
    for i in range(3):
        for j in range(3):
            if board[start_row+i][start_col+j] == num:
                return False
    return True

def solve_sudoku(board):
    empty = find_empty_location(board)
    if not empty:
        return True  # Puzzle resolvido
    row, col = empty
    for num in range(1, 10):
        if is_safe(board, row, col, num):
            board[row][col] = num
            if solve_sudoku(board):
                return True
            board[row][col] = 0  # backtrack
    return False

def main():
    # Exemplo de puzzle Sudoku incompleto (0 = vazio)
    puzzle = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]

    print("Puzzle Sudoku original:")
    print_board(puzzle)

    if solve_sudoku(puzzle):
        print("\nPuzzle Sudoku resolvido:")
        print_board(puzzle)
    else:
        print("Este puzzle Sudoku não tem solução.")

if __name__ == "__main__":
    main()
