# Nesta Cidade 1612-18 — "As pegadas de luz" (texto exato do doc de roteiros do Pietro)
# (falante, texto, pausa_depois)
TITLE = 'AS PEGADAS DE LUZ'
WORD = ''
LINES = [
 ("pipo", "Nesta cidade, quem trabalha com amor deixa pegadas de luz no chão.", 0.3),
 ("pipo", "Dá pra ver de longe. Principalmente à noite.", 0.3),
 ("pipo", "O Seu Nilton, o gari, deixa uma trilha dourada da praça até o mercado.", 0.3),
 ("pipo", "A Dona Ju da padaria acende a calçada inteira às quatro da manhã.", 0.3),
 ("pipo", "Já o doutor Fábio, dono da maior empresa da cidade, anda de sapato brilhando. E não deixa pegada nenhuma.", 0.45),
 ("pipo", "A minha mãe é diarista. Ela limpa três casas por dia.", 0.35),
 ("pipo", "Na semana das profissões, a professora pediu pra gente levar os pais na escola.", 0.3),
 ("pipo", "O pai do Gustavo foi de terno. A mãe da Mel foi de jaleco. E eu... eu não chamei a minha mãe.", 0.4),
 ("mae",  "Filho, o dia das profissões é amanhã, né? Quer que eu vá?", 0.3),
 ("pipo", "Não precisa, mãe. Você vai estar trabalhando.", 0.5),
 ("pipo", "Ela sorriu. Mas eu vi que ela entendeu. Naquela noite, eu tive vergonha da minha vergonha.", 0.55),
 ("pipo", "Aí, de repente, a cidade inteira apagou. Nenhum poste. Nenhuma janela.", 0.3),
 ("pipo", "Só se ouvia gente tropeçando nos móveis e criança chorando no escuro.", 0.25),
 ("homem", "Olha o chão! Olha o chão!", 0.35),
 ("pipo", "No escuro, as calçadas estavam riscadas de luz. Trilhas e mais trilhas, cruzando a cidade.", 0.35),
 ("pipo", "E a mais forte de todas saía da nossa porta.", 0.45),
 ("pipo", "Passava pela casa da Dona Célia, pela casa do doutor Fábio, pela escola. Era a trilha da minha mãe.", 0.5),
 ("pipo", "Quinze anos indo e voltando. Todo santo dia.", 0.45),
 ("pipo", "A cidade inteira seguiu aquela luz até chegar em casa. Até o doutor Fábio.", 0.35),
 ("pipo", "Ele parou na nossa porta, tirou o chapéu, e não disse nada. Só abaixou a cabeça.", 0.5),
 ("pipo", "No dia seguinte, eu levei a minha mãe na escola. Ela foi de uniforme. Eu fui de mão dada.", 0.4),
 ("pipo", "E o chão da sala ficou cheio de pegadas douradas. Todo mundo tinha andado no caminho dela.", 0.5),
 ("pipo", "Aqui fora, ninguém vê a luz que o trabalho deixa. Mas ela tá lá. Agradece quem limpa. Agradece quem varre. Agradece quem serve.", 0.4),
 ("pipo", "E você? Já sentiu vergonha de algo que devia te dar orgulho?", 0.3),
 ("pipo", "Porque nesta cidade, todo caminho de amor acende.", 0.5),
]
VOICES = {  # (voz, rate, pitch)
 "pipo":  ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "mae":   ("pt-BR-FranciscaNeural", "+0%", "+0Hz"),
 "homem": ("pt-BR-AntonioNeural", "-6%", "-22Hz"),
}
KEYWORDS = ['amor', 'pegadas', 'luz', 'noite', 'nilton', 'gari', 'dourada', 'douradas', 'ju', 'padaria', 'quatro', 'fábio',
            'brilhando', 'nenhuma', 'mãe', 'diarista', 'três', 'profissões', 'terno', 'jaleco', 'chamei', 'amanhã',
            'trabalhando', 'entendeu', 'vergonha', 'apagou', 'poste', 'janela', 'escuro', 'chão', 'trilhas', 'forte',
            'porta', 'célia', 'escola', 'quinze', 'santo', 'chapéu', 'cabeça', 'uniforme', 'mão', 'caminho', 'limpa',
            'varre', 'serve', 'orgulho', 'acende', 'cidade', 'trabalho']
