import tkinter as tk
from tkinter import messagebox
import numpy as np
# Assuming GenerateGrid() provides .m, .n, .create(), and .solvedGrid()
from Generator import GenerateGrid

class SlidingPuzzle:
    def __init__(self, root):
        self.root = root
        self.root.title("Sliding Puzzle")
        self.root.geometry("800x700")
        self.root.configure(bg="#F8FAFC") # Light Pearl Background

        # --- Game Logic Setup ---
        self.obj = GenerateGrid()
        self.game_grid = self.obj.create()
        self.solved_grid = self.obj.solvedGrid()
        self.rows = self.obj.m
        self.cols = self.obj.n
        
        self.moves = tk.IntVar(value=0)
        self.buttons = [] # Store button objects to avoid flickering

        self.setup_ui()

    def setup_ui(self):
        """Creates a clean, centered layout using Frames."""
        # --- Header ---
        header = tk.Frame(self.root, bg="#F8FAFC", pady=30)
        header.pack(fill="x")

        tk.Label(header, text="Sliding Puzzle", font=("Helvetica", 32, "bold"), 
                 bg="#F8FAFC", fg="#1E293B").pack()
        
        self.moves_label = tk.Label(header, text=f"Moves: {self.moves.get()}", 
                                    font=("Verdana", 18), bg="#F8FAFC", fg="#64748B")
        self.moves_label.pack(pady=10)

        # --- Game Board ---
        # Container to keep the grid perfectly centered
        self.board_frame = tk.Frame(self.root, bg="#CBD5E1", bd=2, relief="solid")
        self.board_frame.pack(pady=20, padx=20)

        for r in range(self.rows):
            row_btns = []
            for c in range(self.cols):
                btn = tk.Button(
                    self.board_frame, 
                    text="", 
                    font=("Verdana", 20, "bold"),
                    width=6, 
                    height=3,
                    relief="flat",
                    cursor="hand2",
                    command=lambda i=r, j=c: self.swap_box(i, j)
                )
                btn.grid(row=r, column=c, padx=2, pady=2)
                row_btns.append(btn)
            self.buttons.append(row_btns)
        
        self.update_ui_grid()

    def update_ui_grid(self, disabled=False):
        """Updates the text and color of existing buttons based on the game_grid."""
        for r in range(self.rows):
            for c in range(self.cols):
                val = self.game_grid[r][c]
                btn = self.buttons[r][c]
                
                if val == "" or val == 0: # The empty slot
                    btn.config(text="", bg="#F1F5F9", state="disabled")
                else:
                    color = "#10B981" if disabled else "#FFFFFF"
                    text_color = "white" if disabled else "#1E293B"
                    btn.config(
                        text=val, 
                        bg=color, 
                        fg=text_color, 
                        state="normal",
                        disabledforeground=text_color
                    )

    def swap_box(self, r, c):
        """Finds if a move is possible and swaps data values."""
        if not self.game_grid[r][c]:
            return

        # Check neighbors for the empty slot (0 or "")
        target = None
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                if not self.game_grid[nr][nc]:
                    target = (nr, nc)
                    break
        
        if target:
            nr, nc = target
            # Swap data
            self.game_grid[r][c], self.game_grid[nr][nc] = self.game_grid[nr][nc], self.game_grid[r][c]
            
            # Update moves
            self.moves.set(self.moves.get() + 1)
            self.moves_label.config(text=f"Moves: {self.moves.get()}")
            
            # Refresh UI
            self.update_ui_grid()
            
            # Check Win
            if self.is_complete():
                self.handle_win()

    def is_complete(self):
        # Flatten and compare as strings
        current = np.array(self.game_grid).astype(str).tolist()
        return current == self.solved_grid

    def handle_win(self):
        self.update_ui_grid(disabled=True)
        messagebox.showinfo("Congratulations!", f"Puzzle solved in {self.moves.get()} moves!")

if __name__ == "__main__":
    root = tk.Tk()
    # Center the window on screen
    root.eval('tk::PlaceWindow . center')
    app = SlidingPuzzle(root)
    root.mainloop()