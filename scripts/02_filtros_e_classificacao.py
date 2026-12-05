"""Filtros, amostragem e classificação (VADER e RoBERTa).

Entrada : data/01_comentarios_brutos.csv  (autores anonimizados; a coluna is_bot substitui o filtro por "bot" no login)
Saída   : data/02_comentarios_classificados.csv (recriado; pode diferir ligeiramente se o modelo do Hugging Face mudou)
Passos  : (1) lead time em horas; (2) exclui PRs com lead time >= 2000 h; (3) exclui comentários de contas bot;
          (4) primeiros 500 PRs na ordem do arquivo (criação decrescente), máx. 100 comentários por PR;
          (5) VADER (compound >= 0,05 positivo; <= -0,05 negativo); (6) RoBERTa, sem pré-processamento,
          texto truncado nos primeiros 512 caracteres; falhas de inferência são registradas como "Neutro".
"""
import pandas as pd
import torch
from transformers import pipeline
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

df = pd.read_csv("data/01_comentarios_brutos.csv")
df["pr_created_at"] = pd.to_datetime(df["pr_created_at"])
df["pr_closed_at"] = pd.to_datetime(df["pr_closed_at"])
df["lead_time_horas"] = (df["pr_closed_at"] - df["pr_created_at"]).dt.total_seconds() / 3600

df = df[df["lead_time_horas"] < 2000]
df = df[~df["is_bot"]]
prs = df["pr_number"].unique()[:500]
amostra = df[df["pr_number"].isin(prs)].groupby("pr_number").head(100).copy()

device = 0 if torch.cuda.is_available() else -1
roberta = pipeline("sentiment-analysis", model="Cloudy1225/stackoverflow-roberta-base-sentiment", device=device)

def classificar_roberta(texto):
    if not isinstance(texto, str) or not texto.strip():
        return "Neutro"
    try:
        label = roberta(texto[:512])[0]["label"].lower()
        if "0" in label or "negative" in label: return "Negativo"
        if "2" in label or "positive" in label: return "Positivo"
        return "Neutro"
    except Exception:
        return "Neutro"

vader = SentimentIntensityAnalyzer()

def classificar_vader(texto):
    if not isinstance(texto, str) or not texto.strip():
        return "Neutro"
    c = vader.polarity_scores(texto)["compound"]
    return "Positivo" if c >= 0.05 else ("Negativo" if c <= -0.05 else "Neutro")

amostra["sentimento_roberta"] = amostra["comment_body"].apply(classificar_roberta)
amostra["sentimento_vader"] = amostra["comment_body"].apply(classificar_vader)
amostra.to_csv("data/02_comentarios_classificados.csv", index=False)
print(len(amostra), "comentários;", amostra["pr_number"].nunique(), "PRs")
