# "E se...?" — 19/12 12h (roteiro 1912-12 do doc do Pietro): "E se o seu tio do pavê virasse comediante?"
# (falante, texto, pausa_depois, ritmo opcional)
TITLE = 'E SE O SEU TIO DO PAVÊ VIRASSE COMEDIANTE?'
WORD = 'PAVÊ'
HOOK = ''  # o ese_title já é o gancho
LINES = [
 ("narr", "E se o seu tio do pavê virasse comediante?", 0.6, {"rate": "-5%"}),
 ("tio",  "É pavê ou pa comê?", 0.6, "rapido"),
 ("narr", "Dia um: ele conta a piada no almoço de domingo. Só ele ri.", 0.6, {"rate": "-5%"}),
 ("narr", "Dia dois: ele conta no casamento da prima. Até o padre ri.", 0.6, "rapido"),
 ("narr", "Dia três: ele faz show na padaria. Fila até a esquina.", 0.6, "rapido"),
 ("narr", "Dia quatro: ele vai pra televisão. E o Brasil inteiro responde junto.", 0.6, "rapido"),
 ("narr", "Dia cinco: ele ganha um prêmio internacional. E agradece em inglês.", 0.5, {"rate": "-5%"}),
 ("tio",  "Thank you very much. Is it pavê or pa eat?", 0.7, "rapido"),
 ("narr", "Aí chega o Natal. Ele volta famoso, senta na mesa, olha a sobremesa... e não fala nada.", 0.7, "lento"),
 ("vo",   "Fala, meu filho. A gente sentiu falta.", 0.7, "lento"),
 ("narr", "Comenta pavê, se na sua família também tem um tio assim.", 2.4),
]
VOICES = {  # (voz, rate, pitch)
 "narr": ("pt-BR-AntonioNeural", "+10%", "-4Hz"),
 "tio":  ("pt-BR-AntonioNeural", "-6%", "-22Hz"),             # PAI / HOMEM
 "vo":   ("pt-BR-FranciscaNeural", "-8%", "-12Hz"),           # VÓ / VÔ (a vó)
}
KEYWORDS = ['tio', 'pavê', 'comediante', 'comê', 'um', 'dois', 'três', 'quatro', 'cinco', 'domingo', 'ele', 'padre', 'padaria',
            'esquina', 'televisão', 'brasil', 'prêmio', 'inglês', 'eat', 'natal', 'famoso', 'sobremesa', 'nada', 'falta', 'comenta', 'tio']
