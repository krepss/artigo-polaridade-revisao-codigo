# Material de reprodução — comunicação e polaridade em revisões de código (Spring Boot)

Scripts e dados do estudo de caso único sobre o repositório `spring-projects/spring-boot`.
Os arquivos reproduzem os números do artigo; não há proposta de novo classificador.

## Conteúdo

| Pasta | Arquivo | O que é |
|---|---|---|
| `data/` | `01_comentarios_brutos.csv` | 813 PRs fechados e 2.055 comentários gerais coletados em 26/03/2026. Autores anonimizados (`U###`); `is_bot` indica contas com "bot" no login. |
| | `02_comentarios_classificados.csv` | 500 PRs / 1.226 comentários analisados, com `sentimento_vader`, `sentimento_roberta` e `lead_time_horas`. |
| | `03_prs_nivel.csv` | Uma linha por PR (500), com contagens de rótulos RoBERTa, tempo de resolução e metadados da API (`merged`, `review_comments_api` etc.). |
| | `04_amostra_qualitativa_100.csv` | 91 comentários negativos do RoBERTa + 9 controles: original, tradução automática, rótulos, pré-codificação por IA, categoria confirmada e observação do primeiro autor, e marcadores M1–M6. |
| `scripts/` | `01_coleta_prs.py` | Coleta (PyGithub). Exige a variável de ambiente `GITHUB_TOKEN`; **o token nunca deve ser colocado no código**. |
| | `02_filtros_e_classificacao.py` | Filtros, amostragem, VADER e RoBERTa. |
| | `03_estatistica_por_pr.py` | Funil, distribuições, tempo por PR, Kruskal-Wallis, Mann-Whitney com Bonferroni, kappa entre classificadores. |
| | `04_amostra_qualitativa.py` | Seleção da amostra qualitativa (semente 42) e tradução (`deep-translator`). |
| | `05_triagem_marcadores.py` | Triagem lexical dos marcadores M1–M6. |
| `docs/` | `livro_de_codigos.md` | Nove funções discursivas e regra de decisão. |
| | `regra_selecao_enunciados.md` | Regra de seleção dos oito enunciados do Quadro 3. |

## Como reproduzir

```
pip install -r requirements.txt
python scripts/03_estatistica_por_pr.py      # reproduz as tabelas do artigo a partir dos dados incluídos
python scripts/05_triagem_marcadores.py      # confere os marcadores da amostra qualitativa
python scripts/02_filtros_e_classificacao.py # refaz a classificação (baixa o modelo; pode diferir se o modelo mudou)
```

`03` e `05` rodam apenas com os dados incluídos. `01` exige token e refaz a coleta (os dados do GitHub mudam com o tempo).

## Pontos de atenção

- **Modelo RoBERTa:** `Cloudy1225/stackoverflow-roberta-base-sentiment`, *commit* 9e3090a, consultado em 05/12/2026. Treinado em textos do Stack Overflow, sem métricas publicadas e sem validação em comentários de revisão de código. Os comentários foram truncados nos primeiros 512 caracteres e falhas de inferência eram registradas como "Neutro".
- **Sem validação humana** dos classificadores neste estudo.
- **Pré-codificação qualitativa** assistida por IA (Claude, família Sonnet 5) e conferida pelo primeiro autor (10 alterações em 100; concordância de 90%; kappa 0,88), sem segundo codificador. A pré-codificação foi feita em sessão interativa; as entradas (comentário original, livro de códigos e regra de decisão) e as saídas (categoria por comentário) estão em `data/04`.
- **Tradução automática** (Google Tradutor): usada na conferência; pode alterar sentido e tom.
- **Dados:** são comentários públicos do GitHub, cujo conteúdo pertence aos respectivos autores; o repositório serve só à reprodução da pesquisa. Os logins foram trocados por códigos na coluna de autor, mas o texto dos comentários pode conter menções (`@usuário`), mantidas porque fazem parte do texto classificado.
- **Versões das bibliotecas:** a execução original foi em março de 2026 sem registro das versões; as indicadas em `requirements.txt` são as de dezembro de 2026.
