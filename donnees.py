# donnees.py — tout ce qui touche au fichier
import json

FICHIER = "data.json"

def charger():
    try:
        with open(FICHIER, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []   # 1er lancement : le fichier n'existe pas encore

def sauvegarder(elements):
    with open(FICHIER, "w", encoding="utf-8") as f:
        json.dump(elements, f, ensure_ascii=False, indent=2)