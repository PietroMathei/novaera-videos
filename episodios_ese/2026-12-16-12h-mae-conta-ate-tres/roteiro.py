# "E se...?" — 16/12 12h (roteiro 1612-12 do doc do Pietro): "E se a sua mãe contasse até três de verdade?"
# (falante, texto, pausa_depois)
TITLE = 'E SE SUA MÃE CONTASSE ATÉ TRÊS DE VERDADE?'
WORD = 'TRÊS'
LINES = [
 ("narr", "E se a sua mãe contasse até três de verdade?", 0.15),
 ("mae",  "Vou contar até três. Um...", 0.45),
 ("narr", "Dia um: ela chega no dois. Você pula do sofá na hora.", 0.45),
 ("narr", "Dia dois: ela chega no dois e meio. O cachorro arruma a cama sozinho.", 0.3),
 ("mae",  "Dois e três quartos...", 0.5),
 ("narr", "Dia três: ela chega no dois e nove décimos. A vizinha desliga a TV de medo.", 0.5),
 ("narr", "Dia quatro: a rua inteira fica em silêncio. O bairro todo arruma o quarto. Até o pai lava a louça.", 0.15),
 ("pai",  "Mas eu nem fiz nada!", 0.55),
 ("narr", "Dia cinco: pela primeira vez na história, ela chega no três.", 0.7),
 ("mae",  "Três.", 0.6),
 ("narr", "E o três era um abraço.", 0.45),
 ("mae",  "Tava com saudade, ué.", 0.55),
 ("narr", "Comenta três, se a sua mãe nunca chegou no três.", 1.4),
]
VOICES = {  # (voz, rate, pitch)
 "narr": ("pt-BR-AntonioNeural", "+10%", "-4Hz"),
 "mae":  ("pt-BR-FranciscaNeural", "+0%", "+0Hz"),
 "pai":  ("pt-BR-AntonioNeural", "-6%", "-22Hz"),
}
KEYWORDS = ['mãe', 'três', 'um', 'dois', 'quatro', 'cinco', 'meio', 'quartos', 'décimos', 'sofá', 'cachorro', 'cama', 'vizinha',
            'tv', 'silêncio', 'bairro', 'quarto', 'louça', 'nada', 'história', 'abraço', 'saudade', 'comenta']
