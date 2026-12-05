"""Coleta de PRs fechados e comentários gerais do repositório spring-projects/spring-boot.

Uso:  export GITHUB_TOKEN="<seu token>"   (nunca coloque o token no código)
      python scripts/01_coleta_prs.py
Saída: comentarios_brutos_originais.csv (contém os logins reais; NÃO publicar).
O arquivo data/01_comentarios_brutos.csv deste repositório é a versão anonimizada (autor -> U###, coluna is_bot).
"""
import os
import pandas as pd
from github import Github

NOME_REPOSITORIO = "spring-projects/spring-boot"
LIMIT_PRS = 1000  # número máximo de PRs percorridos

g = Github(os.environ["GITHUB_TOKEN"])
repo = g.get_repo(NOME_REPOSITORIO)
pulls = repo.get_pulls(state="closed", sort="created", direction="desc")

linhas, contador = [], 0
for pr in pulls:
    if contador >= LIMIT_PRS:
        break
    for c in pr.get_issue_comments():  # apenas comentários gerais (não os de revisão em linha)
        linhas.append({
            "pr_number": pr.number,
            "pr_created_at": pr.created_at,
            "pr_closed_at": pr.closed_at,
            "comment_body": c.body,
            "comment_author": c.user.login,
            "comment_date": c.created_at,
        })
    contador += 1

pd.DataFrame(linhas).to_csv("comentarios_brutos_originais.csv", index=False)
print(f"{contador} PRs percorridos; {len(linhas)} comentários coletados.")
