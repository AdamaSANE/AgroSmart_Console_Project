import os

from django.db import connection
from openai import OpenAI

from .models import AIChatSession

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "").strip()
client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY and OPENAI_API_KEY != "votre_cle_api_openai_ici" else None

SCHEMA_CONTEXT = """
Tu es l'analyste financier expert de l'application AgroSmart Console. Tu dois analyser la base de données SQL SQLite et répondre aux questions.
Voici les structures des tables :

1. core_product :
   - id (INT)
   - name (VARCHAR)
   - quantity_in_stock (NUMERIC)
   - unit (VARCHAR)
   - purchase_price_unit (NUMERIC)
   - selling_price_unit (NUMERIC)

2. core_transaction :
   - id (INT)
   - transaction_type (VARCHAR: 'SALE' ou 'EXPENSE')
   - quantity (NUMERIC)
   - total_amount (NUMERIC)
   - date (TIMESTAMP)
   - product_id (INT)

CONSIGNES :
1. Génère UNIQUEMENT une requête SQL SELECT valide. Pas de syntaxe markdown (pas de ```sql).
2. Si la demande ne demande pas de calculs ou de données, réponds 'NO_SQL'.
"""


def ask_agro_copilot(user_prompt):
    try:
        if client is None:
            response_text = (
                "La clé OpenAI n'est pas configurée. Ajoutez une vraie valeur dans OPENAI_API_KEY dans le fichier .env "
                "pour activer l'analyse IA."
            )
            AIChatSession.objects.create(
                user_query=user_prompt,
                ai_response=response_text,
                sql_generated="",
            )
            return response_text, ""

        sql_completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": SCHEMA_CONTEXT},
                {"role": "user", "content": f"Traduis en SQL : {user_prompt}"},
            ],
            temperature=0.1,
        )
        generated_sql = sql_completion.choices[0].message.content.strip()
        db_results = "Aucune donnée."

        if generated_sql != "NO_SQL" and "SELECT" in generated_sql.upper():
            with connection.cursor() as cursor:
                cursor.execute(generated_sql)
                columns = [col[0] for col in cursor.description]
                rows = cursor.fetchall()
                db_results = [dict(zip(columns, row)) for row in rows]

        interpretation_context = (
            f"L'utilisateur demande : '{user_prompt}'. Les données trouvées en base SQL sont : {db_results}. "
            "Fais une réponse claire, polie et professionnelle axée sur la gestion d'entreprise, cite les chiffres importants."
        )

        final_completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Tu es un conseiller financier pour commerçants."},
                {"role": "user", "content": interpretation_context},
            ],
            temperature=0.7,
        )
        response_text = final_completion.choices[0].message.content.strip()

        AIChatSession.objects.create(
            user_query=user_prompt,
            ai_response=response_text,
            sql_generated=generated_sql if generated_sql != "NO_SQL" else "",
        )
        return response_text, generated_sql
    except Exception as e:
        return f"Erreur lors de l'analyse : {str(e)}", ""
