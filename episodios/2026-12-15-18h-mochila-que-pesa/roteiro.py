# Nesta Cidade 1512-18 — "A mochila que pesa" (texto exato do doc de roteiros do Pietro)
# (falante, texto, pausa_depois)
TITLE = 'A MOCHILA QUE PESA'
WORD = ''
LINES = [
 ("pipo", "Nesta cidade, toda vez que alguém ri de você, a sua mochila fica mais pesada.", 0.3),
 ("pipo", "Não é rir junto. É rir de você.", 0.35),
 ("pipo", "O Kauê tropeçou no recreio e a escola inteira riu. A mochila dele ganhou um tijolo.", 0.3),
 ("pipo", "A Lara errou a conta no quadro. Mais um tijolo.", 0.3),
 ("pipo", "A Dona Rosa, da merenda, deixou a bandeja cair. Até os professores riram. A mochila dela arrastou no chão a semana inteira.", 0.35),
 ("pipo", "Ninguém achava estranho. Toda tarde, metade da cidade voltava pra casa curvada.", 0.45),
 ("pipo", "Aí chegou o Téo. Aluno novo, da minha sala. O Téo gaguejava.", 0.25),
 ("teo",  "Me... meu nome é T... Téo.", 0.3),
 ("pipo", "A sala explodiu de rir. E eu ri também. Só um pouquinho.", 0.45),
 ("pipo", "No primeiro dia, a mochila do Téo virou um saco de cimento.", 0.25),
 ("pipo", "No segundo, ele precisou de um carrinho de feira pra levar.", 0.3),
 ("pipo", "No décimo, o Téo parou de falar. Com todo mundo.", 0.5),
 ("pipo", "Na quinta-feira, ele não conseguiu subir a escada da escola. Ficou sentado no primeiro degrau, abraçado na mochila.", 0.4),
 ("pipo", "Fui ajudar a puxar. E foi aí que eu vi.", 0.3),
 ("pipo", "Lá dentro, no meio dos tijolos, tinha um com o meu nome escrito.", 0.55),
 ("pipo", "Era pequeno. Mas era meu. Eu nunca tinha pensado que um riso pequeno também pesa.", 0.5),
 ("pipo", "Tirei o meu tijolo e coloquei na minha mochila.", 0.3),
 ("teo",  "Por que você fez isso?", 0.25),
 ("pipo", "Porque era meu.", 0.5),
 ("pipo", "Aí o Kauê olhou pra mochila do Téo. A Lara também. Um por um, a sala inteira foi tirando os tijolos que tinham o próprio nome.", 0.35),
 ("pipo", "E no fim da tarde, aconteceu uma coisa que ninguém nesta cidade tinha visto.", 0.4),
 ("pipo", "O Téo contou uma piada. Devagar. Travando. E todo mundo riu. Com ele.", 0.4),
 ("pipo", "A mochila dele saiu voando. Leve como um balão.", 0.55),
 ("pipo", "Aqui fora, a mochila não pesa quando riem da gente. Mas quem ouve, pesa por dentro. Ri junto. Nunca ri de.", 0.4),
 ("pipo", "E você? Já riu de alguém só pra não ficar de fora?", 0.3),
 ("pipo", "Porque nesta cidade, todo riso tem peso.", 0.5),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "teo":  ("pt-BR-AntonioNeural", "+8%", "+45Hz"),
}
KEYWORDS = ['mochila', 'pesada', 'tijolo', 'tijolos', 'você', 'junto', 'riu', 'riram', 'rir', 'kauê', 'lara', 'rosa', 'téo',
            'gaguejava', 'cimento', 'carrinho', 'décimo', 'falar', 'escada', 'nome', 'meu', 'riso', 'pesa', 'piada',
            'voando', 'balão', 'leve', 'dentro', 'nunca', 'fora', 'peso', 'cidade', 'curvada', 'pouquinho']
