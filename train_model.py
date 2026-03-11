from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score
import pickle
import pandas as pd


# Charger les données préparées
data = pd.read_csv("phishing_dataset.csv")
data = data.drop_duplicates().dropna()
X = data['text']
Y = data['label']


# Prétraitement du texte
vectorizer = TfidfVectorizer(stop_words='english')
X_vect = vectorizer.fit_transform(X)


# Séparation train/test
X_train, X_test, Y_train, Y_test = train_test_split(X_vect, Y, test_size=0.2, random_state=42)


# Entraîner le modèle
model = MultinomialNB()
model.fit(X_train, Y_train)


# Tester la précision
y_pred = model.predict(X_test)
print("Précision du modèle :", accuracy_score(Y_test, y_pred))


# Sauvegarder le modèle et le vectorizer
pickle.dump(model, open('phishing_model.pkl','wb'))
pickle.dump(vectorizer, open('vectorizer.pkl','wb'))