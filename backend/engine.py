import random
from frontend.gui import *

from logic.saveload import save_game, load_game
from backend.board import create_board

#class Engine:

def get_neighbors(x, y, width, height):
    """
    Vrátí validní souřadnice 3x3 okolí (včetně samotného x, y)
    """
    neighbors = []
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            nx, ny = x + dx, y + dy
            if 1 <= nx <= width and 1 <= ny <= height:
                neighbors.append((nx, ny))
    return neighbors

def place_mines(board, first_x, first_y, width, height, total_mines):
    """
    Položení min Až po prvním kliku zavolej funkci, která položí miny. 
    Minu polož pouze pokud nemá minu a NENÍ to políčko prvního kliku ani jeho 3x3 soused.
    """
    safe_zone = set(get_neighbors(first_x, first_y, width, height))
    mines_to_place = total_mines
    
    while mines_to_place > 0:
        rx = random.randint(1, width)
        ry = random.randint(1, height)
        coord = (rx, ry)
        
        if coord not in safe_zone and not board[coord]["has_mine"]:
            board[coord]["has_mine"] = True
            mines_to_place -= 1

def calculate_neighbors(board, width, height):
    """
    Výpočet sousedů Po položení všech min projdi celou hash mapu a spočítej sousední miny.
    """
    for x in range(1, width + 1):
        for y in range(1, height + 1):
            cell = board[(x, y)]
            if cell["has_mine"]:
                continue
                
            mines_count = 0
            for nx, ny in get_neighbors(x, y, width, height):
                if (nx, ny) != (x, y) and board[(nx, ny)]["has_mine"]:
                    mines_count += 1
            
            cell["neighbor_mines"] = mines_count

def process_first_click(board, x, y, width, height, total_mines):
    """
    První klik Nastav is_revealed=True. Polož miny. Spočítej sousedy.
    Odkryje první buňku a případně i další přes flood fill.
    """
    board[(x, y)]["is_revealed"] = True
    
    place_mines(board, x, y, width, height, total_mines)
    
    calculate_neighbors(board, width, height)
    
    if board[(x, y)]["neighbor_mines"] == 0:
        # Odstraníme reveal, ošetří to flood_fill samo
        board[(x, y)]["is_revealed"] = False
        flood_fill(board, x, y, width, height)

def on_click(board, x, y, width, height, total_mines):
    """
    Odkrřvací kliknutí Nastav is_revealed = True.  
    a případně i další přes flood fill.
    """
    board[(x, y)]["is_revealed"] = True
    
    if board[(x, y)]["neighbor_mines"] == 0:
        # Odstraníme reveal, ošetří to flood_fill samo
        board[(x, y)]["is_revealed"] = False
        flood_fill(board, x, y, width, height)
    # if cell["neighbor_mines"] == 0 and not cell["has_mine"]:
    # flood_fill(self.board, x, y, self.width, self.height)

def on_flag(board, x, y):
    """
    Pokládání vlajky " nastavý is_flagged= True 
    v případě že již is_flagged True již bylo nastavý is_flagged = False
    """
    if board[(x, y)]["is_revealed"] :
        return
    elif board[(x, y)]["is_flagged"] :
        board[(x, y)]["is_flagged"]= False
    else:
        board[(x, y)]["is_flagged"]= True





def flood_fill(board, start_x, start_y, width, height):
    """
    5. FUNKCE ODKRÝVÁNÍ (FLOOD FILL):
    Při odkrytí s neighbor == 0 automaticky odkrej všechna sousední neodkrytá.
    BFS
    """
    queue = [(start_x, start_y)]
    
    while queue:
        cx, cy = queue.pop(0)
        cell = board[(cx, cy)]
        
        if cell["is_revealed"]:
            continue
            
        cell["is_revealed"] = True
        cell["is_flagged"] = False
        
        if cell["neighbor_mines"] == 0 and not cell["has_mine"]:
            # Přidáme sousedy do fronty, pokud ještě nejsou odkriti
            for nx, ny in get_neighbors(cx, cy, width, height):
                if (nx, ny) != (cx, cy):
                    neighbor_cell = board[(nx, ny)]
                    if not neighbor_cell["is_revealed"] and not neighbor_cell["is_flagged"]:
                        # Malá optimalizace: nepřidáváme už to co je ve frontě
                        if (nx, ny) not in queue:
                            queue.append((nx, ny))

def check_game_state(board, width, height, total_mines):
    """
    Zkontroluje stav hry: None (pokračuje), "win" (výhra), "loss" (prohra).
    Prohra: Pokud hráč odkryje políčko s has_mine=True.
    Výhra: Zbydou jen is_revealed=True a všechny has_mine=True mají is_flagged=True.
    Dle pravidel zní podmínka:"zbydou jen políčka is_revealed=True a všechna políčka s has_mine=True mají zároven s_flagged = True".
    """
    revealed_count = 0
    mines_flagged_count = 0
    flagged_wrong_count = 0
    
    for (x, y), cell in board.items():
        if cell["is_revealed"] and cell["has_mine"]:
            return "loss"
            
        if cell["is_revealed"]:
            revealed_count += 1
            
        if cell["has_mine"] and cell["is_flagged"]:
            mines_flagged_count += 1
            
        if not cell["has_mine"] and cell["is_flagged"]:
            flagged_wrong_count += 1
            
    # Pro výhru je třeba, aby vše kromě min bylo odkryto
    total_cells = width * height
    safe_cells = total_cells - total_mines
    
    # Podle striktního zadání:
    # "zbydou jen políčka is_revealed=True a všechna políčka s has_mine=True mají zároven is_flagged = True hr končí výhrou"
    if revealed_count == safe_cells and mines_flagged_count == total_mines and flagged_wrong_count == 0:
        return "win"
        
    return None



