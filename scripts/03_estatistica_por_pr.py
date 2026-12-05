"""Estatísticas do artigo: funil, distribuição de polaridade, tempo de resolução por PR.

Entrada: data/01_comentarios_brutos.csv e data/02_comentarios_classificados.csv
Regra por PR: polaridade mais frequente entre os rótulos RoBERTa dos comentários; empate: Negativo > Positivo > Neutro.
"""
import itertools
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

raw = pd.read_csv("data/01_comentarios_brutos.csv", parse_dates=["pr_created_at", "pr_closed_at"])
raw["tempo_h"] = (raw["pr_closed_at"] - raw["pr_created_at"]).dt.total_seconds() / 3600
r2 = raw[raw["tempo_h"] < 2000]; r3 = r2[~r2["is_bot"]]
print("Funil (PRs/comentários):",
      (raw.pr_number.nunique(), len(raw)), (r2.pr_number.nunique(), len(r2)), (r3.pr_number.nunique(), len(r3)))

d = pd.read_csv("data/02_comentarios_classificados.csv")
print("Analisados:", d.pr_number.nunique(), "PRs;", len(d), "comentários")
print(d.sentimento_vader.value_counts().to_frame().assign(pct=lambda x: (100 * x.iloc[:, 0] / len(d)).round(1)))
print(d.sentimento_roberta.value_counts().to_frame().assign(pct=lambda x: (100 * x.iloc[:, 0] / len(d)).round(1)))
print("kappa VADER x RoBERTa:", round(cohen_kappa_score(d.sentimento_roberta, d.sentimento_vader), 2))
print("Comentários > 512 caracteres:", int((d.comment_body.astype(str).str.len() > 512).sum()))

g = d.groupby("pr_number")
pr = pd.DataFrame({
    "tempo_h": g["lead_time_horas"].first(),
    "neg": g["sentimento_roberta"].apply(lambda s: (s == "Negativo").sum()),
    "pos": g["sentimento_roberta"].apply(lambda s: (s == "Positivo").sum()),
    "neu": g["sentimento_roberta"].apply(lambda s: (s == "Neutro").sum()),
})
def classe(r):
    m = max(r.neg, r.pos, r.neu)
    return "Negativo" if r.neg == m else ("Positivo" if r.pos == m else "Neutro")
pr["classe"] = pr.apply(classe, axis=1)

print(pr.groupby("classe")["tempo_h"].agg(n="count", q1=lambda x: x.quantile(.25), mediana="median", q3=lambda x: x.quantile(.75)).round(1))
grupos = [x.tempo_h.values for _, x in pr.groupby("classe")]
kw = stats.kruskal(*grupos)
print(f"Kruskal-Wallis: H={kw.statistic:.2f}, p={kw.pvalue:.3f}, epsilon2={kw.statistic/(len(pr)-1):.3f}")
for a, b in itertools.combinations(sorted(pr.classe.unique()), 2):
    x, y = pr[pr.classe == a].tempo_h, pr[pr.classe == b].tempo_h
    u = stats.mannwhitneyu(x, y)
    print(f"{a} x {b}: p ajustado (Bonferroni, 3 comparações)={min(1, u.pvalue*3):.3f}; "
          f"correlação bisserial por postos={2*u.statistic/(len(x)*len(y))-1:.2f}")
