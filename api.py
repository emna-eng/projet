# api.py : chercher la météo d'une ville (Open-Meteo)
import requests


def chercher_meteo(ville):
    try:
        # 1) trouver la position de la ville
        url = "https://geocoding-api.open-meteo.com/v1/search"
        reponse = requests.get(url, params={"name": ville, "count": 1}, timeout=10)
        if reponse.status_code != 200:
            print("Erreur serveur.")
            return None
        lieu = reponse.json()["results"][0]

        # 2) demander la météo à cette position
        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": lieu["latitude"],
            "longitude": lieu["longitude"],
            "current": "temperature_2m,relative_humidity_2m",
        }
        reponse = requests.get(url, params=params, timeout=10)
        if reponse.status_code != 200:
            print("Erreur serveur.")
            return None
        meteo = reponse.json()["current"]

    except requests.exceptions.RequestException:
        print("Pas de connexion au réseau.")
        return None
    except KeyError:
        print("Ville introuvable.")
        return None

    return {
        "ville": lieu["name"],
        "temperature": meteo["temperature_2m"],
        "humidite": meteo["relative_humidity_2m"],
    }


if __name__ == "__main__":
    print(chercher_meteo("Tunis"))