import math
import tkinter as tk


class TicTacToe:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Tic Tac Toe AI")
        self.root.resizable(False, False)
        self.root.configure(bg="#f4efe6")

        self.player = "X"
        self.ai = "O"
        self.board = [""] * 9
        self.game_over = False
        self.ai_thinking = False

        self.status_var = tk.StringVar(value="Your turn (X)")

        self.build_ui()
        self.reset_game()

    def build_ui(self) -> None:
        container = tk.Frame(self.root, bg="#f4efe6", padx=18, pady=18)
        container.pack()

        title = tk.Label(
            container,
            text="Tic Tac Toe",
            font=("Helvetica", 22, "bold"),
            bg="#f4efe6",
            fg="#202124",
        )
        title.pack(pady=(0, 8))

        status = tk.Label(
            container,
            textvariable=self.status_var,
            font=("Helvetica", 12),
            bg="#f4efe6",
            fg="#444444",
        )
        status.pack(pady=(0, 12))

        self.board_frame = tk.Frame(container, bg="#f4efe6")
        self.board_frame.pack()

        self.buttons = []
        for index in range(9):
            button = tk.Button(
                self.board_frame,
                text="",
                font=("Helvetica", 24, "bold"),
                width=4,
                height=2,
                bg="#fffaf2",
                fg="#202124",
                activebackground="#e8dcc7",
                relief="raised",
                bd=2,
                command=lambda idx=index: self.handle_player_move(idx),
            )
            button.grid(row=index // 3, column=index % 3, padx=4, pady=4)
            self.buttons.append(button)

        reset_button = tk.Button(
            container,
            text="Reset Game",
            font=("Helvetica", 11, "bold"),
            bg="#d98f5c",
            fg="white",
            activebackground="#bf7649",
            activeforeground="white",
            relief="flat",
            padx=14,
            pady=8,
            command=self.reset_game,
        )
        reset_button.pack(pady=(14, 0), fill="x")

    def reset_game(self) -> None:
        self.board = [""] * 9
        self.game_over = False
        self.ai_thinking = False
        self.status_var.set("Your turn (X)")

        for button in self.buttons:
            button.config(text="", state=tk.NORMAL, bg="#fffaf2")

    def handle_player_move(self, index: int) -> None:
        if self.game_over or self.ai_thinking or self.board[index]:
            return

        self.make_move(index, self.player)

        if self.check_game_state():
            return

        self.ai_thinking = True
        self.status_var.set("AI is thinking...")
        self.set_available_buttons_state(tk.DISABLED)
        self.root.after(250, self.handle_ai_move)

    def handle_ai_move(self) -> None:
        if self.game_over:
            return

        best_move = self.get_best_move()
        if best_move is not None:
            self.make_move(best_move, self.ai)

        self.ai_thinking = False

        if not self.check_game_state():
            self.status_var.set("Your turn (X)")
            self.set_available_buttons_state(tk.NORMAL)

    def make_move(self, index: int, symbol: str) -> None:
        self.board[index] = symbol
        self.buttons[index].config(
            text=symbol,
            fg="#246a73" if symbol == self.player else "#bb3e03",
        )

    def set_available_buttons_state(self, state: str) -> None:
        for index, button in enumerate(self.buttons):
            if not self.board[index]:
                button.config(state=state)

    def check_game_state(self) -> bool:
        winner, winning_line = self.get_winner(self.board)
        if winner:
            self.game_over = True
            self.highlight_winner(winning_line)
            self.set_available_buttons_state(tk.DISABLED)
            self.status_var.set("You win!" if winner == self.player else "AI wins!")
            return True

        if self.is_draw(self.board):
            self.game_over = True
            self.status_var.set("It's a draw!")
            return True

        return False

    def highlight_winner(self, winning_line: tuple[int, int, int] | None) -> None:
        if winning_line is None:
            return

        for index in winning_line:
            self.buttons[index].config(bg="#cdeac0")

    def get_best_move(self) -> int | None:
        best_score = -math.inf
        best_move = None

        for index in range(9):
            if self.board[index]:
                continue

            self.board[index] = self.ai
            score = self.minimax(self.board, 0, False)
            self.board[index] = ""

            if score > best_score:
                best_score = score
                best_move = index

        return best_move

    def minimax(self, board: list[str], depth: int, is_maximizing: bool) -> int:
        winner, _ = self.get_winner(board)
        if winner == self.ai:
            return 10 - depth
        if winner == self.player:
            return depth - 10
        if self.is_draw(board):
            return 0

        if is_maximizing:
            best_score = -math.inf
            for index in range(9):
                if board[index]:
                    continue
                board[index] = self.ai
                score = self.minimax(board, depth + 1, False)
                board[index] = ""
                best_score = max(best_score, score)
            return best_score

        best_score = math.inf
        for index in range(9):
            if board[index]:
                continue
            board[index] = self.player
            score = self.minimax(board, depth + 1, True)
            board[index] = ""
            best_score = min(best_score, score)
        return best_score

    @staticmethod
    def get_winner(board: list[str]) -> tuple[str | None, tuple[int, int, int] | None]:
        winning_lines = (
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6),
        )

        for line in winning_lines:
            first, second, third = line
            if board[first] and board[first] == board[second] == board[third]:
                return board[first], line

        return None, None

    @staticmethod
    def is_draw(board: list[str]) -> bool:
        return all(cell for cell in board)


def main() -> None:
    root = tk.Tk()
    TicTacToe(root)
    root.mainloop()


if __name__ == "__main__":
    main()
