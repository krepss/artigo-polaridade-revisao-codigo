"""Triagem lexical dos marcadores do Dicionário Dialógico (M1 a M6) por expressões regulares.

Entrada: data/04_amostra_qualitativa_100.csv (coluna comentario_original_en)
Os marcadores servem para ordenar a seleção dos enunciados do Quadro 3; não são medida de conteúdo.
Seleção: dentro de cada função discursiva (categoria confirmada), o comentário com mais marcadores,
restrito a comentários de até 800 caracteres; empates por sorteio com semente 42 (numpy RandomState).
"""
import re
import pandas as pd

M = {
 "M1 Esfera/axiologia": r"breaking change|public api|architectur|module|consisten|maintain|convention|backward|compatib|right (fix|approach|place)|not (something|what) we|team",
 "M2 Contexto extraverbal": r"\bci\b|checkstyle|\bbuild|compil|tests? (fail|pass)|fail(s|ing|ed)?\b|stack ?trace|exception|```|`[^`]+`",
 "M3 Subentendido rompido": r"how dare|upsets|stop\b|several times|more than patient|not aware|you barely|deprived|why did you|tired|(sorry|afraid|unfortunately)",
 "M4 Entonação avaliativa": r"wrong|bad idea|sane|painful|mess|silly|ouch|oh noes|unfortunate|sadly|worth it|weird|overwhelming|blunt|[🤦😭😞👍🙇]|!",
 "M5 Compreensão ativa": r"^\s*>|thanks for the (review|pr|proposal|suggestion)|\bi('ve| have)? (updated|fixed|changed|added|formatted)|my bad|indeed|\bdone\b|you('re| are) right|i missed|i understand",
 "M6 Polifonia/cotejo": r"https?://|#\d{3,5}\b|^\s*>|this comment|documentation|docs|as (described|mentioned|discussed)|already (mentioned|assigned|discussed)",
}
q = pd.read_csv("data/04_amostra_qualitativa_100.csv")
t = q["comentario_original_en"].fillna("").astype(str)
novo = pd.DataFrame({k: t.apply(lambda s, p=p: bool(re.search(p, s, re.I | re.M))) for k, p in M.items()})
print("Comentários com cada marcador:\n", novo.sum().to_string())
print("Coincide com as colunas já salvas no CSV:", all((novo[k] == q[k]).all() for k in M))
