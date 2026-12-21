# Nesta Cidade 2112-18 — "Um pedaço de bolo só" (texto exato do doc de roteiros do Pietro)
# (falante, texto, pausa_depois[, ritmo])
TITLE = 'UM PEDAÇO DE BOLO SÓ'
WORD = ''
HOOK = 'Ninguém lembrou. Nem eu.'
LINES = [
 ("pipo", "Minha mãe cantou parabéns sozinha na cozinha. Baixinho, pra ninguém acordar.", 0.35),
 ("pipo", "Era o aniversário dela. E eu esqueci.", 0.45, {"rate": "-5%", "pitch": "-2Hz"}),
 ("pipo", "Você pediria desculpa, ou fingiria que era surpresa? Escreve: desculpa, ou surpresa.", 0.4, {"rate": "+3%"}),
 ("pipo", "Nesta cidade, quem é esquecido vai perdendo a cor. Começa pela ponta dos dedos.", 0.4),
 ("pipo", "Naquela manhã, a mão dela já estava cinza. Eu vi. E só perguntei do meu uniforme.", 0.4),
 ("pipo", "No almoço, foi o braço. Ela disse que era o sabão da louça.", 0.4),
 ("pipo", "De noite, ela comprou um pedaço de bolo. Um só. Com uma vela só.", 0.45, {"rate": "-4%"}),
 ("pipo", "Ela sabe o dia da minha vacina, da minha prova, do meu primeiro dente. E eu não sabia o dia dela.", 0.5),
 ("pipo", "Se você lembrou de alguém agora, manda esse vídeo pra essa pessoa.", 0.4),
 ("pipo", "Eu abri a porta da cozinha. Ela apagou a vela correndo e escondeu o bolo.", 0.35, "rapido"),
 ("mae",  "Acordou, filho? Quer água?", 0.5),
 ("pipo", "Ela estava quase toda cinza. E ainda perguntou se eu precisava de alguma coisa.", 0.55, "lento"),
 ("pipo", "Eu acendi a vela de novo. E cantei. Alto. Desafinado.", 0.4),
 ("pipo", "A vizinha acordou e cantou da janela. Depois o prédio. Depois, a rua inteira.", 0.4, "rapido"),
 ("pipo", "E a cor foi voltando. Primeiro o vestido. Depois o rosto. Por último, o sorriso.", 0.5, "lento"),
 ("mae",  "Não precisava, filho.", 0.45, "lento"),
 ("pipo", "Precisava, mãe.", 0.65, "lento"),
 ("pipo", "Aqui fora, quem é esquecido não fica cinza. Só fica quieto. Então pergunta o dia. Anota. E canta alto.", 0.5, "lento"),
 ("pipo", "Porque ainda tem mãe cantando parabéns sozinha na cozinha.", 0.45, "lento"),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "mae":  ("pt-BR-FranciscaNeural", "+0%", "+0Hz"),
}
KEYWORDS = ['mãe', 'parabéns', 'sozinha', 'cozinha', 'baixinho', 'aniversário', 'esqueci', 'desculpa', 'surpresa', 'esquecido',
            'cor', 'dedos', 'mão', 'cinza', 'vi', 'uniforme', 'braço', 'sabão', 'bolo', 'só', 'vela', 'vacina', 'prova', 'dente', 'dela',
            'alguém', 'manda', 'porta', 'correndo', 'escondeu', 'água', 'alguma', 'acendi', 'cantei', 'alto', 'desafinado', 'vizinha',
            'janela', 'prédio', 'rua', 'inteira', 'voltando', 'vestido', 'rosto', 'sorriso', 'precisava', 'quieto', 'pergunta', 'anota', 'canta']
