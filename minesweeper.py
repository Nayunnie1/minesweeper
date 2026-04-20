import tkinter as tk
from tkinter import messagebox
import random

class Minesweeper:
    def __init__(self, master):
        self.master = master
        self.master.title("Minesweeper")
        self.master.resizable(False, False)
        
        # Game settings
        self.rows = 9
        self.cols = 9
        self.mines = 10
        self.buttons = []
        self.mines_positions = []
        self.game_over = False
        self.first_click = True
        
        # Number colors with better visibility
        self.number_colors = {
            1: '#0000FF',  # Bright Blue
            2: '#008000',  # Green
            3: '#FF0000',  # Red
            4: '#000080',  # Navy
            5: '#800000',  # Maroon
            6: '#008080',  # Teal
            7: '#000000',  # Black
            8: '#808080'   # Gray
        }
        
        # Create menu
        self.create_menu()
        
        # Create game board
        self.create_board()
        
        # Create instructions
        self.create_instructions()
        
    def create_menu(self):
        menubar = tk.Menu(self.master)
        game_menu = tk.Menu(menubar, tearoff=0)
        game_menu.add_command(label="New Game", command=self.reset_game)
        game_menu.add_separator()
        game_menu.add_command(label="Exit", command=self.master.quit)
        menubar.add_cascade(label="Game", menu=game_menu)
        self.master.config(menu=menubar)
        
    def create_board(self):
        # Create frame for the game board
        self.board_frame = tk.Frame(self.master, bg='#f0f0f0')
        self.board_frame.pack(padx=10, pady=10)
        
        # Create buttons grid
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                button = tk.Button(
                    self.board_frame,
                    width=2,
                    height=1,
                    font=('Arial', 10, 'bold'),
                    bg='#e0e0e0',
                    activebackground='#d0d0d0'
                )
                button.grid(row=i, column=j, padx=1, pady=1)
                button.bind('<Button-1>', lambda e, row=i, col=j: self.click(row, col))
                button.bind('<Button-3>', lambda e, row=i, col=j: self.right_click(row, col))
                row.append(button)
            self.buttons.append(row)
            
    def create_instructions(self):
        instructions = """
        How to Play Minesweeper:
        
        1. Left-click to reveal a cell
        2. Right-click to flag a potential mine
        3. Numbers show how many mines are adjacent
        4. Avoid clicking on mines!
        5. Flag all mines to win
        
        First click is always safe!
        """
        
        instruction_frame = tk.Frame(self.master, bg='#f0f0f0')
        instruction_frame.pack(padx=10, pady=10)
        
        instruction_label = tk.Label(
            instruction_frame,
            text=instructions,
            justify=tk.LEFT,
            bg='#f0f0f0',
            font=('Arial', 9)
        )
        instruction_label.pack()
        
    def place_mines(self, first_row, first_col):
        positions = [(i, j) for i in range(self.rows) for j in range(self.cols)
                    if (i, j) != (first_row, first_col)]
        self.mines_positions = random.sample(positions, self.mines)
        
    def count_adjacent_mines(self, row, col):
        count = 0
        for i in range(max(0, row-1), min(self.rows, row+2)):
            for j in range(max(0, col-1), min(self.cols, col+2)):
                if (i, j) in self.mines_positions:
                    count += 1
        return count
        
    def click(self, row, col):
        if self.game_over:
            return
            
        if self.first_click:
            self.place_mines(row, col)
            self.first_click = False
            
        button = self.buttons[row][col]
        
        # If button is flagged, do nothing
        if button['text'] == '🚩':
            return
            
        # If clicked on mine
        if (row, col) in self.mines_positions:
            button.config(text='💣', bg='#ff0000', fg='black')
            self.game_over = True
            self.reveal_all_mines()
            self.show_game_over_dialog("You hit a mine! Game Over!")
            return
            
        # Count adjacent mines
        adjacent_mines = self.count_adjacent_mines(row, col)
        
        # Reveal the cell
        button.config(
            relief=tk.SUNKEN,
            state=tk.DISABLED,
            bg='#ffffff',
            disabledforeground=self.number_colors.get(adjacent_mines, 'black')
        )
        
        if adjacent_mines > 0:
            button.config(text=str(adjacent_mines))
        else:
            # If no adjacent mines, reveal surrounding cells
            for i in range(max(0, row-1), min(self.rows, row+2)):
                for j in range(max(0, col-1), min(self.cols, col+2)):
                    if self.buttons[i][j]['state'] != tk.DISABLED:
                        self.click(i, j)
                        
        # Check for win
        self.check_win()
        
    def right_click(self, row, col):
        if self.game_over:
            return
            
        button = self.buttons[row][col]
        
        if button['state'] == tk.DISABLED:
            return
            
        if button['text'] == '🚩':
            button.config(text='', bg='#e0e0e0')
        else:
            button.config(text='🚩', bg='#ffd700')  # Gold color for flags
            
        # Check for win
        self.check_win()
        
    def reveal_all_mines(self):
        for row, col in self.mines_positions:
            self.buttons[row][col].config(
                text='💣',
                bg='#ff0000',
                fg='black'
            )
            
    def check_win(self):
        # Check if all non-mine cells are revealed
        for i in range(self.rows):
            for j in range(self.cols):
                button = self.buttons[i][j]
                if (i, j) not in self.mines_positions and button['state'] != tk.DISABLED:
                    return
                    
        # Check if all mines are flagged
        for row, col in self.mines_positions:
            if self.buttons[row][col]['text'] != '🚩':
                return
                
        self.game_over = True
        self.show_game_over_dialog("Congratulations! You won!")
        
    def show_game_over_dialog(self, message):
        dialog = tk.Toplevel(self.master)
        dialog.title("Game Over")
        dialog.geometry("300x150")
        dialog.transient(self.master)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        width = dialog.winfo_width()
        height = dialog.winfo_height()
        x = (dialog.winfo_screenwidth() // 2) - (width // 2)
        y = (dialog.winfo_screenheight() // 2) - (height // 2)
        dialog.geometry('{}x{}+{}+{}'.format(width, height, x, y))
        
        # Add message
        msg_label = tk.Label(
            dialog,
            text=message,
            pady=20,
            font=('Arial', 10, 'bold')
        )
        msg_label.pack()
        
        # Add play again button
        play_again_button = tk.Button(
            dialog,
            text="Play Again",
            command=lambda: [self.reset_game(), dialog.destroy()],
            bg='#4CAF50',
            fg='white',
            font=('Arial', 9, 'bold')
        )
        play_again_button.pack(pady=10)
        
        # Add exit button
        exit_button = tk.Button(
            dialog,
            text="Exit",
            command=self.master.quit,
            bg='#f44336',
            fg='white',
            font=('Arial', 9, 'bold')
        )
        exit_button.pack(pady=5)
        
    def reset_game(self):
        # Reset game state
        self.mines_positions = []
        self.game_over = False
        self.first_click = True
        
        # Reset buttons
        for i in range(self.rows):
            for j in range(self.cols):
                button = self.buttons[i][j]
                button.config(
                    text='',
                    relief=tk.RAISED,
                    state=tk.NORMAL,
                    bg='#e0e0e0',
                    fg='black'
                )

if __name__ == '__main__':
    root = tk.Tk()
    game = Minesweeper(root)
    root.mainloop() 