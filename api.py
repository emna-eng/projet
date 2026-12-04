# api.py : chercher la météo sur Internet (Open-Meteo, sans clé)
import requests

URL_VILLE = "https://geocoding-api.open-meteo.com/v1/search"
URL_METEO = "https://api.open-meteo.com/v1/forecast"


def demander(url, params):
    """Envoie une requête et renvoie le JSON, ou None en cas de problème."""
    try:
        reponse = requests.get(url, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print("  Pas de connexion au réseau.")
        return None
    if reponse.status_code != 200:
        print("  Erreur serveur :", reponse.status_code)
        return None
    return reponse.json()


def chercher_meteo(ville):
    """Renvoie la météo d'une ville (dictionnaire), ou None en cas de problème."""
    ville = ville.strip()
    if not ville:
        print("  Nom de ville vide.")
        return None

    # 1) trouver la latitude et la longitude de la ville
    data = demander(URL_VILLE, {"name": ville, "count": 1, "language": "fr"})
    if data is None:
        return None
    if "results" not in data:
        print("  Ville introuvable.")
        return None
    lieu = data["results"][0]

    # 2) demander la météo à cet endroit
    meteo = demander(URL_METEO, {
        "latitude": lieu["latitude"],
        "longitude": lieu["longitude"],
        "current": "temperature_2m,relative_humidity_2m",
    })
    if meteo is None:
        return None

    return {
        "ville": lieu["name"],
        "temperature": meteo["current"]["temperature_2m"],
        "humidite": meteo["current"]["relative_humidity_2m"],
    }


# Test : s'exécute seulement si on lance ce fichier directement
if __name__ == "__main__":
    print(chercher_meteo("Tunis"))