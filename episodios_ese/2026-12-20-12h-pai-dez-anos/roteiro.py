# "E se...?" — 20/12 12h (roteiro 2012-12 do doc do Pietro): "E se o seu pai voltasse a ter dez anos?"
# (falante, texto, pausa_depois, ritmo opcional)
TITLE = 'E SE O SEU PAI VOLTASSE A TER DEZ ANOS?'
WORD = 'DEZ'
HOOK = ''  # o ese_title já é o gancho
LINES = [
 ("narr", "E se o seu pai voltasse a ter dez anos por uma semana?", 0.5, {"rate": "-5%"}),
 ("kid",  "Oba! Agora não tem mais boleto!", 0.6, "rapido"),
 ("narr", "Dia um: ele sobe na árvore do quintal. E não consegue descer.", 0.5, "rapido"),
 ("narr", "Dia dois: ele almoça só a sobremesa. E paga o mercado com figurinha.", 0.5, "rapido"),
 ("narr", "Dia três: ele vai pra escola com você. E senta no fundão.", 0.4, "rapido"),
 ("kid",  "Professora, posso ir no banheiro?", 0.6, "rapido"),
 ("narr", "Dia quatro: ele perde no futebol, chora, e a sua mãe dá colo.", 0.5, {"rate": "+3%"}),
 ("narr", "Dia cinco: ele vê você fazendo a lição sozinho, cansado. E fica quieto.", 0.6, "lento"),
 ("kid",  "Nossa... ser criança também é difícil, né?", 0.7, "lento"),
 ("narr", "No dia seguinte, ele voltou a ser adulto. E sentou no chão pra brincar com você.", 0.7, "lento"),
 ("narr", "Comenta dez, se você queria conhecer o seu pai criança.", 2.4),
]
VOICES = {  # (voz, rate, pitch)
 "narr": ("pt-BR-AntonioNeural", "+10%", "-4Hz"),
 "kid":  ("pt-BR-ThalitaMultilingualNeural", "+0%", "+0Hz"),   # MENINA / CRIANÇA (o pai com dez anos)
}
KEYWORDS = ['pai', 'dez', 'semana', 'oba', 'boleto', 'um', 'dois', 'três', 'quatro', 'cinco', 'árvore', 'descer', 'sobremesa',
            'figurinha', 'escola', 'fundão', 'professora', 'banheiro', 'futebol', 'chora', 'colo', 'lição', 'sozinho', 'quieto',
            'difícil', 'adulto', 'chão', 'brincar', 'comenta', 'criança']
