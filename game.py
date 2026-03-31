import copy

class TicTacToe5x5:
    def __init__(self):
        # Initialize a 5x5 board with empty spaces.
        # Board cells are indexed (0,0) to (4,4) as per specifications.
        self.board = [[' ' for _ in range(5)] for _ in range(5)]
        self.current_player = 'X' # X always goes first logically, but actual starting player is random per game
        self.empty_cells = 25

    def get_legal_moves(self):
        """Returns a list of (row, col) tuples representing empty cells."""
        moves = []
        for r in range(5):
            for c in range(5):
                if self.board[r][c] == ' ':
                    moves.append((r, c))
        return moves

    def make_move(self, move, player):
        """Applies a move to the board and returns a new game state (useful for search trees)."""
        r, c = move
        if self.board[r][c] != ' ':
            raise ValueError("Invalid move: Cell is already occupied.")
        
        # We return a new instance so the Alpha-Beta search doesn't overwrite the actual game board
        new_state = copy.deepcopy(self)
        new_state.board[r][c] = player
        new_state.empty_cells -= 1
        new_state.current_player = 'O' if player == 'X' else 'X'
        return new_state

    def check_win(self, player):
        """Checks if the specified player has 4 consecutive marks in a row, col, or diagonal."""
        b = self.board
        
        # Check horizontal and vertical
        for i in range(5):
            for j in range(2): # We only need to check starting at col/row 0 and 1 for a length of 4
                # Horizontal
                if b[i][j] == player and b[i][j+1] == player and b[i][j+2] == player and b[i][j+3] == player:
                    return True
                # Vertical
                if b[j][i] == player and b[j+1][i] == player and b[j+2][i] == player and b[j+3][i] == player:
                    return True

        # Check diagonals
        for i in range(2): # Row starting points: 0, 1
            for j in range(2): # Col starting points: 0, 1
                # Top-left to bottom-right
                if b[i][j] == player and b[i+1][j+1] == player and b[i+2][j+2] == player and b[i+3][j+3] == player:
                    return True
                # Top-right to bottom-left (starting from right side: cols 4, 3)
                if b[i][4-j] == player and b[i+1][3-j] == player and b[i+2][2-j] == player and b[i+3][1-j] == player:
                    return True

        return False

    def is_terminal(self):
        """Returns True if the game is over (win or draw), else False."""
        if self.check_win('X') or self.check_win('O'):
            return True
        if self.empty_cells == 0: # Draw condition: all 25 cells filled with no winner
            return True
        return False

    def print_board(self):
        """A simple text-based display to meet the visualization requirement."""
        print("  0 1 2 3 4")
        for i, row in enumerate(self.board):
            print(f"{i} " + "|".join(row))
            if i < 4:
                print("  " + "-" * 9)
        print()