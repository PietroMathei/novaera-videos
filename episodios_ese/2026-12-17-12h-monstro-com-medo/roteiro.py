# "E se...?" — 17/12 12h (roteiro 1712-12 do doc do Pietro): "E se o monstro de baixo da cama tivesse medo de você?"
# (falante, texto, pausa_depois)
TITLE = 'E SE O MONSTRO DE BAIXO DA CAMA TIVESSE MEDO DE VOCÊ?'
WORD = 'MONSTRO'
LINES = [
 ("narr", "E se o monstro de baixo da sua cama tivesse medo de você?", 0.15),
 ("mon",  "Ai! Uma criança! Socorro!", 0.45),
 ("narr", "Dia um: você acende a luz e ele se esconde dentro do chinelo.", 0.4),
 ("narr", "Dia dois: você ronca, e ele vai dormir no armário de tanto medo.", 0.4),
 ("narr", "Dia três: você chama a sua mãe. E ele chama a mãe dele.", 0.15),
 ("maem", "Filho, sai daí! É só uma criança!", 0.5),
 ("narr", "Dia quatro: os monstros da rua inteira fazem uma reunião sobre você.", 0.4),
 ("narr", "Dia cinco: eles colocam uma placa na porta: cuidado, menino acordado.", 0.6),
 ("narr", "E agora quem dorme de luz acesa é o monstro.", 0.3),
 ("mon",  "Pode deixar o abajur ligado? Só hoje?", 0.55),
 ("narr", "Comenta monstro, se você também tinha medo do que morava embaixo da cama.", 1.4),
]
VOICES = {  # (voz, rate, pitch)
 "narr": ("pt-BR-AntonioNeural", "+10%", "-4Hz"),
 "mon":  ("pt-BR-AntonioNeural", "-6%", "-22Hz"),   # papel PAI / HOMEM no doc
 "maem": ("pt-BR-FranciscaNeural", "+0%", "+0Hz"),  # papel MÃE no doc (a mãe do monstro)
}
KEYWORDS = ['monstro', 'monstros', 'cama', 'medo', 'criança', 'socorro', 'um', 'dois', 'três', 'quatro', 'cinco', 'luz', 'chinelo',
            'ronca', 'armário', 'mãe', 'reunião', 'placa', 'cuidado', 'acordado', 'acesa', 'abajur', 'hoje', 'comenta']
