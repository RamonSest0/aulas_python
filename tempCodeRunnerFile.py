from copy import deepcopy

estoque = {
    "produtos": ["Cloro", "Algicida"],
    "quantidade": 10
}

backup = estoque.copy()
backup_profundo = deepcopy(estoque)

backup["produtos"].append("Decantador")
backup["quantidade"] = 20

backup_profundo["produtos"].append("Barrilha")
backup_profundo["quantidade"] = 30
print(estoque)
print(backup)
print(backup_profundo)