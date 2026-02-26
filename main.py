import os
import tkinter as tk

from config.config import CONFIG
from config.validator import validate_config
from frontend.gui import MinesweeperGUI

def main():
    # Získání absolutní cesty k rootu a vytvoření /saves složky pokud chybí
    root_dir = os.path.dirname(os.path.abspath(__file__))
    saves_dir = os.path.join(root_dir, "saves")
    
    if not os.path.exists(saves_dir):
        os.makedirs(saves_dir)
        
    # Validace konfigurace
    valid_cfg = validate_config(CONFIG, saves_dir)
    
    # Root okno Tkinteru
    root = tk.Tk()
    
    # Inicializace grafického rozhraní
    app = MinesweeperGUI(root, valid_cfg, saves_dir)
    
    # Spuštění hlavní smyčky
    root.mainloop()

if __name__ == "__main__":
    main()
