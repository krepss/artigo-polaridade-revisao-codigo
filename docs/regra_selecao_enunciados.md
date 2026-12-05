# Seleção dos enunciados do Quadro 3 (E1 a E8)

1. Triagem lexical (`scripts/05_triagem_marcadores.py`) conta, em cada um dos 100 comentários, os marcadores M1 a M6 do Dicionário Dialógico.
2. Em cada função discursiva (pré-codificação por IA), considera-se o comentário com mais marcadores, restrito a até 800 caracteres. Empates: sorteio com semente 42 (`numpy.random.RandomState(42)`).
3. Funções incluídas: recusa, debate, desculpa, diagnóstico, conflito, encerramento e processual (informativo e agradecimento foram excluídos por terem pouca densidade dialógica).
4. Decisões dos autores: o Q020 (PR da discussão de conflito) foi incluído como segundo enunciado de conflito (E8). Após a conferência, o Q099 foi reclassificado como debate e substituído pelo Q035 (E5), do mesmo PR do Q020.
5. A seleção seguiu a pré-codificação anterior à conferência.

Identificadores do Quadro 3: E1=Q028, E2=Q025, E3=Q050, E4=Q006, E5=Q035, E6=Q052, E7=Q100, E8=Q020 (coluna `id` de `data/04_amostra_qualitativa_100.csv`).
