# "E se...?" — 18/12 12h (roteiro 1812-12 do doc do Pietro): "E se o gato da casa fosse o chefe da família?"
# (falante, texto, pausa_depois, ritmo opcional)
TITLE = 'E SE O GATO DA CASA FOSSE O CHEFE DA FAMÍLIA?'
WORD = 'MIAU'
HOOK = ''  # o ese_title já é o gancho
LINES = [
 ("narr", "E se o gato da casa fosse o chefe da família?", 0.7, {"rate": "-5%"}),
 ("narr", "Dia um: ele escolhe o melhor lugar do sofá. E ninguém discute.", 0.7, {"rate": "-5%"}),
 ("narr", "Dia dois: ele empurra o controle da mesa. Acabou a novela.", 0.5, "rapido"),
 ("mae",  "Mas eu tava vendo!", 0.7, "rapido"),
 ("narr", "Dia três: ele decide o jantar. Sachê pra todo mundo.", 0.7, {"rate": "-5%"}),
 ("pai",  "Até que é gostosinho...", 0.7, "rapido"),
 ("narr", "Dia quatro: ele marca reunião às três da manhã. Em cima da sua cara.", 0.7, "rapido"),
 ("narr", "Dia cinco: ele assina os documentos da casa. Com a pata.", 0.7, {"rate": "-5%"}),
 ("narr", "E depois de mandar em todo mundo, ele só pediu uma coisa.", 0.7, "lento"),
 ("gato", "Faz carinho aqui, ó.", 0.7, "lento"),
 ("narr", "Comenta miau, se na sua casa quem manda é o gato.", 2.4),
]
VOICES = {  # (voz, rate, pitch)
 "narr": ("pt-BR-AntonioNeural", "+10%", "-4Hz"),
 "mae":  ("pt-BR-FranciscaNeural", "+0%", "+0Hz"),            # MÃE
 "pai":  ("pt-BR-AntonioNeural", "-6%", "-22Hz"),             # PAI / HOMEM
 "gato": ("pt-BR-ThalitaMultilingualNeural", "+0%", "+0Hz"),  # MENINA / CRIANÇA (a voz do gato)
}
KEYWORDS = ['gato', 'chefe', 'família', 'um', 'dois', 'três', 'quatro', 'cinco', 'sofá', 'discute', 'controle', 'novela', 'vendo',
            'jantar', 'sachê', 'gostosinho', 'reunião', 'manhã', 'cara', 'documentos', 'pata', 'uma', 'carinho', 'comenta', 'miau']
