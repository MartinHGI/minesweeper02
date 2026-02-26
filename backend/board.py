def create_board(width, height):
    """
    A. Inicializace: Vytvoř hash mapu se všemi souřadnicemi, 
    kde všechna pole mají has_mine=False a is_revealed=False.
    """
    board = {}
    for x in range(1, width + 1):
        for y in range(1, height + 1):
            board[(x, y)] = {
                "is_revealed": False,
                "has_mine": False,
                "is_flagged": False,
                "neighbor_mines": 0
            }
    return board
