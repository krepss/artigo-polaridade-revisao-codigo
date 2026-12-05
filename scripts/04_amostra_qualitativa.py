"""Amostra qualitativa (91 negativos do RoBERTa + 9 controles) e tradução automática.

Entrada: data/02_comentarios_classificados.csv
Saída  : amostra_qualitativa_100.csv (comentários na ordem usada na conferência; sem a pré-codificação).
A pré-codificação por IA, a categoria confirmada pelo primeiro autor e as observações estão em data/04_amostra_qualitativa_100.csv.
"""
import pandas as pd
from deep_translator import GoogleTranslator

df = pd.read_csv("data/02_comentarios_classificados.csv")
neg = df[df["sentimento_roberta"] == "Negativo"]                              # 91 comentários (censo)
outros = df[df["sentimento_roberta"] != "Negativo"].sample(n=9, random_state=42)  # 9 controles
q = pd.concat([neg, outros]).sample(frac=1, random_state=42).reset_index(drop=True)

tradutor = GoogleTranslator(source="en", target="pt")
def traduzir(t):
    try:
        return tradutor.translate(str(t)[:4999])  # limite de 4.999 caracteres por requisição
    except Exception as e:
        return f"[Erro na tradução: {e}]"

q["comentario_traduzido"] = q["comment_body"].apply(traduzir)
q.to_csv("amostra_qualitativa_100.csv", index=False)
print(len(q), "comentários")
