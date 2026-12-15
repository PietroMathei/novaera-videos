# Formato "E se...?" — episódio-teste: "E se a sua vó virasse gamer?"
# (falante, texto, pausa_depois). Pausas curtas: o formato não tem buraco de silêncio.
TITLE = 'E SE SUA VÓ VIRASSE GAMER?'
WORD = 'VÓ'
LINES = [
 ("narr", "E se a sua vó virasse gamer?", 0.15),
 ("vo",   "Ô meu filho, como liga esse rádio?", 0.35),
 ("narr", "Dia um: ela segura o controle de cabeça pra baixo.", 0.6),
 ("vo",   "Por que o boneco tá andando de costas?", 0.6),
 ("narr", "Dia dois: ela passa a fase da lava mexendo o feijão.", 0.7),
 ("narr", "Dia três: o chefão aparece. Ela só olha pra ele.", 0.3),
 ("vo",   "Você já almoçou, menino?", 0.6),
 ("narr", "E o chefão vai embora com vergonha.", 0.6),
 ("narr", "Dia quatro: ela vira a número um do servidor.", 0.7),
 ("narr", "Dia cinco: três da manhã, e ela não larga o controle.", 0.4),
 ("pipo", "Vó, vai dormir!", 0.1),
 ("vo",   "Só mais uma fase, meu filho.", 0.6),
 ("narr", "E agora quem esconde o controle é ela. No pote de sorvete.", 0.5),
 ("narr", "Comenta vó, pra ela te emprestar o controle.", 1.4),
]
VOICES = {  # (voz, rate, pitch)
 "narr": ("pt-BR-AntonioNeural", "+10%", "-4Hz"),
 "vo":   ("pt-BR-FranciscaNeural", "-6%", "-12Hz"),
 "pipo": ("pt-BR-AntonioNeural", "+12%", "+38Hz"),
}
KEYWORDS = ['vó', 'gamer', 'rádio', 'controle', 'um', 'dois', 'três', 'quatro', 'cinco', 'costas', 'lava', 'feijão', 'chefão',
            'almoçou', 'vergonha', 'servidor', 'manhã', 'dormir', 'fase', 'sorvete', 'comenta']
