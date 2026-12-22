# Nesta Cidade 2212-12 — "As letras que fogem" (texto exato do doc de roteiros do Pietro)
# (falante, texto, pausa_depois[, ritmo])
TITLE = 'AS LETRAS QUE FOGEM'
WORD = ''
HOOK = 'Meu pai escondeu isso a vida inteira.'
LINES = [
 ("pipo", "O meu pai pediu pra eu ler a placa do ônibus. Disse que tinha esquecido os óculos.", 0.35),
 ("pipo", "O meu pai não usa óculos.", 0.5, {"rate": "-6%", "pitch": "-2Hz"}),
 ("pipo", "Você contaria que descobriu, ou fingiria que não percebeu? Escreve: conto, ou finjo.", 0.4, {"rate": "+3%"}),
 ("pipo", "Nesta cidade, as letras fogem de quem nunca teve a chance de estudar.", 0.4),
 ("pipo", "Elas fugiam do cardápio. E ele dizia: quero o mesmo que o menino.", 0.35),
 ("pipo", "Fugiam do bilhete da escola. E ele dizia: lê você, que eu gosto da sua voz.", 0.4),
 ("pipo", "Eu achava bonito. Não sabia que era vergonha.", 0.5, "lento"),
 ("pipo", "Com oito anos, ele já trabalhava na roça. Pros irmãos menores poderem estudar.", 0.45, {"rate": "-4%"}),
 ("pipo", "Se alguém trabalhou cedo pra você poder estudar, manda esse vídeo pra essa pessoa.", 0.4),
 ("pipo", "Naquela noite, eu abri a lição e falei: pai, não entendi. Me ajuda?", 0.35),
 ("pai",  "Eu? Ajudar você?", 0.45, {"rate": "-4%"}),
 ("pipo", "Eu lia em voz alta, bem devagar, com o dedo embaixo de cada letra. Toda noite.", 0.4),
 ("pipo", "Na primeira semana, ficou só o A. Depois, o P. Depois, o I.", 0.45),
 ("pai",  "Pa... pai. Aqui tá escrito pai?", 0.55, "lento"),
 ("pipo", "Ele ficou olhando aquela palavra um tempão. E as letras não fugiram mais.", 0.55, "lento"),
 ("pipo", "Um dia, acordei e tinha um bilhete na mesa. Com a letra toda torta.", 0.4),
 ("pai",  "Filho, eu sabia que você sabia. Obrigado por sentar do meu lado.", 0.6, "lento"),
 ("pipo", "Aqui fora, as letras não fogem. Mas muita gente grande ainda esconde que não aprendeu. Não ri. Senta do lado.", 0.5, "lento"),
 ("pipo", "Hoje, no ponto, foi o meu pai que leu a placa do ônibus. Pra mim.", 0.45, "lento"),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "pai":  ("pt-BR-AntonioNeural", "-6%", "-22Hz"),
}
KEYWORDS = ['pai', 'placa', 'ônibus', 'esquecido', 'óculos', 'usa', 'conto', 'finjo', 'descobriu', 'percebeu', 'letras', 'fogem',
            'chance', 'estudar', 'cardápio', 'mesmo', 'menino', 'bilhete', 'escola', 'voz', 'bonito', 'vergonha', 'oito', 'roça',
            'irmãos', 'trabalhou', 'cedo', 'manda', 'pessoa', 'lição', 'ajuda', 'ajudar', 'devagar', 'dedo', 'letra', 'noite',
            'semana', 'escrito', 'palavra', 'tempão', 'fugiram', 'mais', 'mesa', 'torta', 'sabia', 'obrigado', 'lado',
            'gente', 'grande', 'esconde', 'aprendeu', 'ri', 'senta', 'leu', 'mim']
