# Station météo

Un programme Python en ligne de commande qui cherche une ville via Internet et enregistre ses informations dans un fichier JSON.

## Fonctionnalités
- Chercher une ville par son nom
- Enregistrer le résultat dans `data.json`
- Afficher la liste des villes enregistrées
- Gérer les erreurs : ville introuvable, pas de connexion, saisie invalide

## API utilisée
Open-Meteo (géocodage et météo) : https://open-meteo.com
Aucune clé n'est nécessaire.

## Structure du projet
- `donnees.py` : lecture et écriture du fichier JSON
- `api.py` : requêtes vers l'API
- `produit.py` : menu principal du programme

## Installation
1. Installer Python 3
2. Installer la bibliothèque :
   `pip install requests`

## Utilisation
`python produit.py`

Exemple :
Nom de la ville : Tunis
Ajouté : Tunis

## Équipe
- fatma: module `donnees`
- nour : module `api`
- emna : menu (`produit.py`)

Projet réalisé dans le cadre du cours ECUEF132 (Atelier de Programmation Python), 1re année EEA.
