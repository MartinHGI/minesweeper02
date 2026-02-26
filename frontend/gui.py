import tkinter as tk
from tkinter import messagebox
import os

from backend.board import create_board
from backend.engine import *
from logic.saveload import save_game, load_game

class MinesweeperGUI:
    def __init__(self, root, config, saves_dir):
        self.root = root
        self.config = config
        self.saves_dir = saves_dir
        
        # na49t8n9 atribů z configu
        self.width = config["width"]
        self.height = config["height"]
        self.total_mines = config["mines"]
        self.key_reveal = config["key_reveal"]
        self.key_flag = config["key_flag"]
        self.load_path = config["load_game"]
        
        self.board = {}
        self.buttons = {}
        
        self.first_click_done = False
        self.game_over = False
        
        self.init_game()
        self.setup_ui()
        # self.init_game()
        
    def setup_ui(self):
        self.root.title("Minesweeper02")
        self.root.resizable(False, False)
        
        top_frame = tk.Frame(self.root)
        top_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=5)
        
        self.status_label = tk.Label(top_frame, text=f"Mines: {self.total_mines}", font=("Arial", 12, "bold"))
        self.status_label.pack(side=tk.LEFT)
        
        self.save_btn = tk.Button(top_frame, text="SAVE", command=self.save_current_game, bg="light blue")
        self.save_btn.pack(side=tk.RIGHT)
        
        self.grid_frame = tk.Frame(self.root, bg="gray")
        self.grid_frame.pack(padx=10, pady=10)
        
        for y in range(1, self.height + 1):
            for x in range(1, self.width + 1):
                btn = tk.Button(self.grid_frame, width=3, height=1, font=("Consolas", 10, "bold"))
                btn.grid(row=y, column=x, padx=1, pady=1)
                
                # Vazby událostí pro levé a pravé tlačítko myši
                btn.bind(self.key_reveal, lambda e, cx=x, cy=y: self.on_reveal_click(cx, cy))
                btn.bind(self.key_flag, lambda e, cx=x, cy=y: self.on_flag_click(cx, cy))
                
                self.buttons[(x, y)] = btn

        self.update_all_buttons()
        self.check_end_condition()
                
    def init_game(self):
        if self.load_path and os.path.exists(self.load_path):
            try:
                self.board, self.width, self.height = load_game(self.load_path)
                # Pokud hru načítáme, první kliknutí už bylo provedeno dříve
                self.first_click_done = True
                print("Hra úspěšně načtena.")
            except Exception as e:
                print(f"Chyba při načítání: {e}")
                self.board = create_board(self.width, self.height)
        else:
            self.board = create_board(self.width, self.height)



    def on_reveal_click(self, x, y):

        if self.game_over: return
        cell = self.board[(x, y)]
        
        if cell["is_flagged"] or cell["is_revealed"]: 
            return
        
        if not self.first_click_done:
            process_first_click(self.board, x, y, self.width, self.height, self.total_mines)
            self.first_click_done = True
        else:
            on_click(self.board, x, y, self.width, self.height, self.total_mines)
                
        self.update_all_buttons()
        self.check_end_condition()
        
    def on_flag_click(self, x, y):
        if self.game_over: return

        on_flag(self.board, x, y)

        self.update_all_buttons()
        self.check_end_condition()



    def get_color_for_mines(self, count):
        colors = ["", "blue", "green", "red", "purple", "maroon", "turquoise", "black", "gray"]
        return colors[count] if 0 < count < len(colors) else "black"
        
    def update_all_buttons(self):
        for (x, y), cell in self.board.items():
            btn = self.buttons[(x, y)]
            if cell["is_revealed"]:
                btn.config(relief=tk.SUNKEN, bg="#e0e0e0")
                if cell["has_mine"]:
                    btn.config(text="*", fg="black", bg="red")
                else:
                    mines = cell["neighbor_mines"]
                    if mines > 0:
                        btn.config(text=str(mines), fg=self.get_color_for_mines(mines))
                    else:
                        btn.config(text="")
            else:
                btn.config(relief=tk.RAISED, bg="SystemButtonFace")
                if cell["is_flagged"]:
                    btn.config(text="F", fg="red")
                else:
                    btn.config(text="", fg="black")
                    
    def check_end_condition(self):
        state = check_game_state(self.board, self.width, self.height, self.total_mines)
        if state == "loss":
            self.game_over = True
            self.status_label.config(text="PROHRA!", fg="red")
            self.reveal_all_mines()
        elif state == "win":
            self.game_over = True
            self.status_label.config(text="VÝHRA!", fg="green")
            
    def reveal_all_mines(self):
        for (x, y), cell in self.board.items():
            if cell["has_mine"]:
                cell["is_revealed"] = True
        self.update_all_buttons()
        
    def save_current_game(self):
        if not self.first_click_done:
            messagebox.showwarning("Upozornění", "Nelze uložit hru před prvním kliknutím.")
            return
        if self.game_over:
            messagebox.showwarning("Upozornění", "Nelze uložit dohranou hru.")
            return
            
        save_path = os.path.join(self.saves_dir, "save_1.json")
        try:
            save_game(self.board, save_path)
            messagebox.showinfo("Uloženo", f"Hra úspěšně uložena do: {save_path}")
        except Exception as e:
            messagebox.showerror("Chyba", f"Nepodařilo se uložit hru: {e}")
