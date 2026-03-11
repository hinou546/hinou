import pandas as pd


# Charger le dataset (à remplacer par ton fichier CSV)
data = pd.read_csv("phishing_dataset.csv")


# Supprimer doublons et valeurs manquantes
data = data.drop_duplicates()
data = data.dropna()


# Séparer features et labels
X = data['text'] # colonne contenant emails ou URLs
Y = data['label'] # colonne 0 = légitime, 1 = phishing


print("Données prêtes !")