 donnees
import api
villes = donnees.charger()


def afficher(villes):
    for v in villes:
        print("-", v["nom"], v["pays"])


def ajouter(villes):
    nom = input("nom de la ville:")
    ville = api.chercher_ville(nom)
    if ville:
        villes.append(ville)
        donnees.sauvegarder(villes)
        print("ajoute :", ville["nom"])


def chercher(ville, nom):
    for v in villea:
        if v["nom"] == nom:
            return v
    return "ville introuvable"


while True:
    print("\n1) afficher    2) ajouter   3)chercher  4)quitter")
    choix = input(">")
    if choix == "1":
        afficher(ville)
    elif choix == "2":
        ajouter(ville):
    elif choix == "3":
        nom = input("nom:")
        print(chercher(villes, nom))
    elif choix == "4":
        print("AU REVOIR!")
        break
    else:
        print("choix inconnu,reessayer.")
