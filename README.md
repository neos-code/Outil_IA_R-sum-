# 📘 Projet : GPT Résumeur + Historique

Ce projet permet d'envoyer un texte à l'API OpenAI via Python et d’obtenir :

- un resumé générée,
- une sauvegarde automatique du prompt et de la réponse (JSON ou CSV).

C’est mon premier mini-projet dans mon parcours d’apprentissage Python + IA.

---

## 🚀 Fonctionnalités

- Envoi d’un prompt à GPT-4.0-mini via l’API OpenAI  
- Gestion de la clé API via fichier `.env`  
- Résumé automatique du texte envoyé  
- Sauvegarde de chaque interaction en :
  - JSON (`historique.json`)
  - CSV (`historique.csv`)

---


## 🛠️ Installation

1. Cloner le projet :

```bash
git clone https://github.com/neos-code/Outil_IA_R-sum.git


2. Installer les dépendances :
pip install -r requirements.txt

3. Ajouter votre clé API dans un fichier .env :
OPENAI_API_KEY="votre_clé_ici"

## Utilisation :
python teste.openai.py

## Structure du projet :
📂 projet-gpt-resumeur
│── teste.openai.py
│── historique.json
│── historique.csv
│── .env
│── README.md
│── requirements.txt

## Auteur :
Projet créé dans le cadre de mon apprentissage Python + IA.

## Licence :
Ce projet est sous licence MIT.




