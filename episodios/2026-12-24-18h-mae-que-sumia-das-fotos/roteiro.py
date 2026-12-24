# Nesta Cidade 2412-18 — "A mãe que sumia das fotos" (roteiro novo, fórmula de 21/12)
# (falante, texto, pausa_depois[, ritmo])
TITLE = 'A MÃE QUE SUMIA DAS FOTOS'
WORD = ''
HOOK = 'Dez anos atrás da câmera… e ela começou a sumir.'
LINES = [
 ("pipo", "Na foto da ceia, a minha mãe tava se apagando. Igual foto velha.", 0.4),
 ("mae",  "Deixa, filho. Eu tiro. Alguém tem que tirar.", 0.4),
 ("pipo", "Se a sua mãe tivesse de avental, cheia de farinha, você tirava a foto assim mesmo, ou esperava ela se arrumar? Escreve: assim, ou espero.", 0.4, {"rate": "+3%"}),
 ("pipo", "Nesta cidade, quem passa a vida atrás da câmera vai se apagando das fotos da família.", 0.4),
 ("pipo", "No meu aniversário, ela segurava o celular. Na praia, ela segurava o celular.", 0.3, "rapido"),
 ("pipo", "No Natal, ela segurava o celular, e a travessa de arroz.", 0.35),
 ("pipo", "Nas fotos, sobrava só a mão dela. E um pedacinho do avental.", 0.45),
 ("pipo", "Esse ano, ela tava sumindo até da foto do casamento.", 0.45),
 ("pipo", "Manda esse vídeo pra quem tem mil fotos da família, e nenhuma com a mãe.", 0.45),
 ("pipo", "Aí, na hora da ceia, eu peguei o celular da mão dela. E virei a câmera.", 0.35),
 ("mae",  "Pipo, não! Eu tô de avental, toda descabelada!", 0.3, "rapido"),
 ("pipo", "Pai, vó, todo mundo pra cozinha. Agora!", 0.3, "rapido"),
 ("pipo", "Ela tentou fugir. A vó segurou o braço dela. O pai fez cócegas. E eu apertei.", 0.4),
 ("pipo", "Clique. E a cor voltou. No avental, no sorriso, e em todos os porta-retratos da parede.", 0.6, "lento"),
 ("mae",  "Eu nem lembrava da minha cara rindo.", 0.6, "lento"),
 ("pipo", "Era a primeira foto dela em dez anos.", 0.6, "lento"),
 ("pipo", "Aqui fora, ninguém se apaga da foto. Se apaga do álbum. Então vira a câmera. Puxa quem tá atrás.", 0.5, "lento"),
 ("pipo", "E esse ano, na foto da ceia, a minha mãe tá bem no meio. De avental. Rindo.", 0.45, "lento"),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "mae":  ("pt-BR-FranciscaNeural", "+0%", "+0Hz"),
}
KEYWORDS = ['foto', 'ceia', 'mãe', 'apagando', 'velha', 'tiro', 'avental', 'farinha', 'assim', 'espero', 'arrumar', 'câmera',
            'família', 'aniversário', 'celular', 'praia', 'natal', 'travessa', 'mão', 'pedacinho', 'casamento', 'manda', 'mil',
            'nenhuma', 'virei', 'não', 'descabelada', 'cozinha', 'agora', 'fugir', 'vó', 'cócegas', 'apertei', 'clique', 'cor',
            'voltou', 'sorriso', 'porta-retratos', 'rindo', 'primeira', 'dez', 'anos', 'álbum', 'vira', 'puxa', 'atrás', 'meio']
