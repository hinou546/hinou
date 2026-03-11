import streamlit as st
import pickle


st.title("Détection de Phishing avec IA")
st.write("Entrez un email ou une URL pour détecter le phishing.")


# Charger modèle et vectorizer
model = pickle.load(open('phishing_model.pkl','rb'))
vectorizer = pickle.load(open('vectorizer.pkl','rb'))


# Saisie utilisateur
email_input = st.text_area("Collez votre email ou URL ici :")


if st.button("Analyser"):
 if email_input.strip() != "":
  vect_input = vectorizer.transform([email_input])
 result = model.predict(vect_input)[0]
 st.write("Résultat :", "Phishing 🚨" if result == 1 else "Légitime ✅")
else:
 st.write("Veuillez entrer un email ou une URL.")