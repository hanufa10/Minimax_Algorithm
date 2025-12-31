## This is the minimax Algorithm for the Tic-Tac-Toe game.
# # The code defines the game board, checks for terminal states,
# # evaluates the board, and implements the minimax algorithm to find the optimal move.
# Group Members:
# - Member 1: Eden Awoke UGR/2222/15
# - Member 2: Hana Hilekiros UGR/5655/15
# - Member 3: Hanan Abdulshikur  UGR/6257/15
# - Member 4: Hanan Fatih UGR/6009/15
import math

# Represents the board as a 3x3 list of lists
# Empty cells are None, 'X' is the maximizer, 'O' is the minimizer
board = [[None, None, None],
         [None, None, None],
         [None, None, None]]

player_x = 'X'
player_o = 'O'

def check_winner(board):
    """Checks if a player has won and returns their symbol or None."""
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] is not None:
            return row[0]
    # Check columns
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] is not None:
            return board[0][col]
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] is not None:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] is not None:
        return board[0][2]
    return None

def is_terminal(board):
    """Returns True if the game is over (win or draw), False otherwise."""
    return check_winner(board) is not None or all(all(cell for cell in row) for row in board)

def get_empty_cells(board):
    """Returns a list of all possible empty cell coordinates (row, col)."""
    cells = []
    for row in range(3):
        for col in range(3):
            if board[row][col] is None:
                cells.append((row, col))
    return cells

def evaluate(board):
    """Returns a score for a terminal state: +1 for X win, -1 for O win, 0 for draw."""
    winner = check_winner(board)
    if winner == player_x:
        return 1
    elif winner == player_o:
        return -1
    else:
        return 0

def minimax(board, depth, is_maximizing_player):
    """
    Implements the minimax algorithm to find the optimal move's value.
    """
    if is_terminal(board):
        return evaluate(board)

    if is_maximizing_player:
        max_eval = -math.inf
        for row, col in get_empty_cells(board):
            board[row][col] = player_x
            eval = minimax(board, depth + 1, False)
            board[row][col] = None # Undo the move
            max_eval = max(max_eval, eval)
        return max_eval
    else:
        min_eval = math.inf
        for row, col in get_empty_cells(board):
            board[row][col] = player_o
            eval = minimax(board, depth + 1, True)
            board[row][col] = None # Undo the move
            min_eval = min(min_eval, eval)
        return min_eval

def find_best_move(board, player):
    """Finds the optimal row and column for the current player."""
    best_move = None
    if player == player_x: # Maximizer
        best_eval = -math.inf
        for row, col in get_empty_cells(board):
            board[row][col] = player
            eval = minimax(board, 0, False)
            board[row][col] = None
            if eval > best_eval:
                best_eval = eval
                best_move = (row, col)
    else: # Minimizer
        best_eval = math.inf
        for row, col in get_empty_cells(board):
            board[row][col] = player
            eval = minimax(board, 0, True)
            board[row][col] = None
            if eval < best_eval:
                best_eval = eval
                best_move = (row, col)
    return best_move

# Example of how to use it (e.g., for X's turn):
# best_row, best_col = find_best_move(board, player_x)
# print(f"Best move for X is: ({best_row}, {best_col})")

# ----------------- TEST BLOCK -----------------

# Example board state (X to move)
# X | O | .
# . | O | .
# X | . | .

# board = [
#     ['X', 'O', 'X'],
#     [None, 'O', None],
#     ['O', 'X', 'X']
# ]

# best_row, best_col = find_best_move(board, player_x)
# print("Best move for X is:", (best_row, best_col))

## Code for playing the game with the AI ##
def print_board(board):
    """Displays the board in a readable format."""
    for row in board:
        print([' ' if cell is None else cell for cell in row])
    print()


def play_game():
    print("Tic-Tac-Toe: You (O) vs AI (X)")
    print("Enter your move as: row col (0, 1, or 2)\n")

    current_player = player_o  # Human starts

    while True:
        print_board(board)

        # Check terminal state
        winner = check_winner(board)
        if winner:
            print(f"Player {winner} wins!")
            break
        if is_terminal(board):
            print("It's a draw!")
            break

        if current_player == player_o:
            # Human move
            while True:
                try:
                    row, col = map(int, input("Your move: ").split())
                    if board[row][col] is None:
                        board[row][col] = player_o
                        break
                    else:
                        print("Cell already occupied. Try again.")
                except (ValueError, IndexError):
                    print("Invalid input. Enter row and column between 0 and 2.")
            current_player = player_x
        else:
            # AI move
            print("AI is thinking...")
            row, col = find_best_move(board, player_x)
            board[row][col] = player_x
            current_player = player_o


# -------- START THE GAME --------
play_game()
