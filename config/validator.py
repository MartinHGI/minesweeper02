import os

def validate_config(config_dict, saves_dir):
    """
    Zkontroluje vstupní konfiguraci.
    - Rozměry nesmí být záporné nebo příliš malé.
    - Max min: (šířka * výška) - 9.
    Pokud jsou data vadná, použijí se defaulty (10x10, 10 min).
    Taktéž se ověřuje validita load_game z /saves.
    """
    valid_config = config_dict.copy()
    
    # 1. Kontrola rozměrů a min
    try:
        width = int(valid_config.get("width", 10))
        height = int(valid_config.get("height", 10))
        mines = int(valid_config.get("mines", 10))
    except (ValueError, TypeError):
        width, height, mines = 10, 10, 10
        
    invalid = False
    
    if width < 4 or height < 4:
        invalid = True
        
    if not invalid:
        max_mines = (width * height) - 9
        if mines <= 0 or mines > max_mines:
            invalid = True
            
    if invalid:
        print("Varování: Neplatná konfigurace (buď rozměry nebo miny). Použity defaultní hodnoty 10x10, 10 min.")
        width, height, mines = 10, 10, 10
        
    valid_config["width"] = width
    valid_config["height"] = height
    valid_config["mines"] = mines
    
    # 2. Kontrola uložení (load_game)
    load_game = valid_config.get("load_game", "")
    if load_game:
        if not load_game.endswith('.json'):
            save_filename = load_game + '.json'
        else:
            save_filename = load_game
            
        save_path = os.path.join(saves_dir, save_filename)
        if not os.path.exists(save_path):
            print(f"Varování: Uložená hra {save_filename} neexistuje. Generuji novou hru.")
            valid_config["load_game"] = ""
        else:
            valid_config["load_game"] = save_path
            
    return valid_config
