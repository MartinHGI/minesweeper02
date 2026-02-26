import json

def save_game(board, filepath):
    """
    Uloží kompletní stav hash mapy do JSON souboru.
    Jelikož JSON nepodporuje tuple klíče, převedeme (x, y) na "x,y" string.
    """
    board_to_save = {}
    for (x, y), cell_data in board.items():
        key_str = f"{x},{y}"
        board_to_save[key_str] = cell_data
        
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(board_to_save, f, indent=4)


def load_game(filepath):
    """
    Načte JSON ze zadané cesty a převede string klíče zpět na tuple (x, y).
    """
    with open(filepath, "r", encoding="utf-8") as f:
        loaded_data = json.load(f)
        
    board = {}
    size_x = 0
    size_y = 0
    for key_str, cell_data in loaded_data.items():
        x_str, y_str = key_str.split(",")
        x = int(x_str)
        y = int(y_str)
        size_x = max(size_x, x)
        size_y = max(size_y, y)
        board[(x, y)] = cell_data
    return board, size_x, size_y
