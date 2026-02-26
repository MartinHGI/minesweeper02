# Minesweaper02


## Použité technologie

**tkinter** 
- uživatelské prostředí

---

## Použité složité datové struktury


**hashmap**
- používá se pro reprezentaci herního pole kde každý prvek jako klíč použ9vá souřadnice políčka (x,y) a tento klíč ukazuje na dictionary 

---
## Ukládání

**JSON**

- použit pro ukládání a následné načítání herního pole


---

## Použité návrhové vzory


### multitier 

celý program je strukturovaný jako 2 tier (2 vrstvi které spolu komunikují) použií monolitu je neefektivní pro budoucí upravy a doplnování dalších funkcí 



```mermaid
block-beta
columns 1

 block:01
    D["/save"]
  end
  space
  D --> /backend

  /backend --> D
  space
  /backend -->/frontend
  /frontend ---> /backend
  space
  block:02
    A["------user input------"]
  end
  A --> /frontend

```

---

## Adresářová struktura

### struktura 

```
student-hornycma
│
├── backend/ 
│   ├── board.py        (generuje prázdnou mapu o rozměrech z configu)
│   └── engine.py       (logika hry + generace obj)
├── config/
│   ├── config.py       (nastevení)
│   └── validator.py    (vstupy z configu)
├── frontend/
│   └── gui.py          (vykreslování UI)
├── logic/
│   └── saveloads.py    (stara8 se o ukládání/načítání )
├── saves/
├── main.py             (inicializace programu)
└── run.bat             (pro spouštění )
```

 rdwwddw
