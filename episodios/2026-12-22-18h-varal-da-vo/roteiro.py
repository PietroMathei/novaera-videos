# Nesta Cidade 2212-18 — "O varal da vó" (texto exato do doc de roteiros do Pietro)
# (falante, texto, pausa_depois[, ritmo])
TITLE = 'O VARAL DA VÓ'
WORD = ''
HOOK = 'Ela esqueceu o meu nome. Mas não esqueceu disso.'
LINES = [
 ("pipo", "A minha vó abriu a porta, sorriu, e me chamou pelo nome do meu pai.", 0.4),
 ("pipo", "Foi a terceira vez essa semana.", 0.45, {"rate": "-5%", "pitch": "-2Hz"}),
 ("pipo", "Você corrigiria, ou deixaria ela te chamar assim? Escreve: corrijo, ou deixo.", 0.4, {"rate": "+3%"}),
 ("pipo", "Nesta cidade, cada lembrança é uma foto num varal, em cima da cabeça da gente. E as da minha vó estão caindo.", 0.4),
 ("pipo", "Primeiro caiu a receita do bolo. Depois, o caminho da padaria.", 0.35),
 ("pipo", "Eu corria atrás das fotos e pendurava de volta. Elas caíam de novo.", 0.4, "rapido"),
 ("pipo", "Aí, caiu a minha.", 0.6, "lento"),
 ("vo",   "Menino, você é filho de quem?", 0.6),
 ("pipo", "Eu quis chorar. A minha mãe segurou a minha mão e falou baixinho:", 0.3, {"rate": "-4%"}),
 ("mae",  "Não pergunta se ela lembra. Conta pra ela.", 0.5, {"rate": "-6%"}),
 ("pipo", "Se alguém da sua família também esquece, manda esse vídeo pra quem cuida junto com você.", 0.4),
 ("pipo", "Eu sentei do lado dela e contei. Que ela me ensinou a assobiar. Que ela tirava a casca do meu pão.", 0.4),
 ("pipo", "Ela ouvia como se fosse a história de outra pessoa. E ria.", 0.45),
 ("pipo", "Na hora do lanche, ela pegou o meu pão. E tirou a casca. Sem ninguém pedir.", 0.6, "lento"),
 ("vo",   "Não sei o seu nome, menino. Mas eu sei que gosto de você.", 0.6, "lento"),
 ("pipo", "Olhei pro varal. Tinha sobrado uma foto só. A minha mão na mão dela.", 0.55, "lento"),
 ("pipo", "Aqui fora, a memória às vezes vai embora. O carinho demora muito mais. Então visita. Senta. Conta de novo.", 0.5, "lento"),
 ("pipo", "Amanhã, ela vai abrir a porta e me chamar pelo nome do meu pai. E eu vou responder: oi, vó.", 0.45, "lento"),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "vo":   ("pt-BR-FranciscaNeural", "-8%", "-12Hz"),
 "mae":  ("pt-BR-FranciscaNeural", "+0%", "+0Hz"),
}
KEYWORDS = ['vó', 'porta', 'sorriu', 'nome', 'pai', 'terceira', 'semana', 'corrigiria', 'deixaria', 'corrijo', 'deixo',
            'lembrança', 'foto', 'varal', 'cabeça', 'caindo', 'receita', 'bolo', 'caminho', 'padaria', 'corria', 'pendurava',
            'caíam', 'minha', 'menino', 'filho', 'quem', 'chorar', 'mãe', 'mão', 'baixinho', 'lembra', 'conta', 'esquece',
            'manda', 'cuida', 'sentei', 'assobiar', 'casca', 'pão', 'história', 'ria', 'lanche', 'pedir', 'sei', 'gosto',
            'só', 'memória', 'embora', 'carinho', 'visita', 'senta', 'novo', 'amanhã', 'oi']
