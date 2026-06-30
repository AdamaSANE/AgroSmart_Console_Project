# AgroSmart Console

Application Django pour la gestion de stocks, des ventes et d'un assistant IA Text-to-SQL.

## Fonctionnalites

- Tableau de bord avec ventes, depenses et solde
- Gestion des produits et transactions via l'administration Django
- Assistant IA qui analyse la base SQLite et repond aux questions metier
- Interface web simple avec chat en temps reel

## Stack

- Python 3.13
- Django 6
- SQLite
- OpenAI API
- python-dotenv
- Tailwind CSS via CDN

## Structure

- `manage.py` : point d'entree Django
- `agrosmart_project/` : configuration globale du projet
- `core/` : application metier
- `core/models.py` : produits, transactions, historique IA
- `core/views.py` : dashboard et API chat
- `core/ai_service.py` : logique Text-to-SQL
- `core/templates/agro/dashboard.html` : interface principale

## Installation

1. Creez et activez votre environnement virtuel si besoin.
2. Installez les dependances :

```bash
pip install -r requirements.txt
```

3. Verifiez le fichier `.env` a la racine :

```env
DEBUG=True
SECRET_KEY=django-secure-p@ssword-key-12345
OPENAI_API_KEY=votre_vraie_cle_openai
```

4. Appliquez les migrations :

```bash
python manage.py makemigrations
python manage.py migrate
```

5. Creez un super-utilisateur :

```bash
python manage.py createsuperuser
```

## Lancement

Demarrez le serveur local :

```bash
python manage.py runserver
```

Ouvrez ensuite :

- Application : http://127.0.0.1:8000/
- Administration : http://127.0.0.1:8000/admin/

## Utilisation

1. Connectez-vous sur `/admin/` avec le super-utilisateur.
2. Ajoutez des produits et des transactions.
3. Revenez sur la page d'accueil pour voir le tableau de bord.
4. Posez une question dans le chat IA pour obtenir une analyse.

## Notes

- La base de donnees utilise SQLite en local.
- Le fichier `.env` ne doit pas etre commit.
- Si `OPENAI_API_KEY` est absent ou invalide, l'assistant IA retourne un message explicite au lieu d'appeler OpenAI.

## Controle rapide

```bash
python manage.py check
```
