# Nesta Cidade 1912-18 — "A campainha que toca sozinha" (texto exato do doc de roteiros do Pietro)
# (falante, texto, pausa_depois[, ritmo])
TITLE = 'A CAMPAINHA QUE TOCA SOZINHA'
WORD = ''
HOOK = 'A nossa campainha nunca tocou... ela tinha arrancado o fio.'
LINES = [
 ("pipo", "Nesta cidade, toda casa tem uma campainha que toca sozinha quando alguém lá dentro precisa de ajuda.", 0.3),
 ("pipo", "Ela toca alto. Dá pra ouvir da esquina.", 0.3, "rapido"),
 ("pipo", "Quando a Dona Telma quebrou o braço, a campainha dela tocou e três vizinhos apareceram com sopa.", 0.35),
 ("pipo", "Quando o Juninho do terceiro andar ficou sem luz, tocou, e o Seu Geraldo apareceu com a lanterna.", 0.35),
 ("pipo", "Mas com o tempo, a cidade ficou ocupada. E a campainha virou barulho de fundo.", 0.4),
 ("pipo", "A do Seu Osmar, viúvo da casa azul, toca há meses. Todo mundo passa de fone de ouvido.", 0.45),
 ("pipo", "Lá em casa, somos só eu e a minha mãe. Ela trabalha de dia e estuda de noite. E nunca reclama.", 0.4),
 ("pipo", "A nossa campainha nunca tocou. Eu achava que era porque a gente estava bem.", 0.45),
 ("pipo", "Uma noite, acordei com sede e vi a minha mãe na cozinha. Contas espalhadas na mesa. Ela chorando baixinho.", 0.45),
 ("pipo", "Mãe, por que a nossa campainha não toca?", 0.35),
 ("mae",  "Porque eu arranquei o fio, filho. Faz tempo. Eu não queria incomodar ninguém.", 0.55, "lento"),
 ("pipo", "Voltei pra cama e não consegui dormir. Fiquei pensando no Seu Osmar.", 0.4),
 ("pipo", "Talvez ele também quisesse arrancar o fio. Talvez só estivesse esperando alguém tocar por fora.", 0.5, "lento"),
 ("pipo", "De manhã, antes da escola, eu toquei a campainha dele. Eu mesmo.", 0.4, "rapido"),
 ("pipo", "Ele abriu a porta devagar. De pijama. A barba enorme.", 0.35),
 ("vo",   "Ninguém toca essa campainha há dois anos.", 0.4),
 ("pipo", "Eu sei. Por isso.", 0.5, "lento"),
 ("pipo", "Ele me fez café. Me mostrou a foto da esposa. E riu pela primeira vez em muito tempo.", 0.45),
 ("pipo", "À noite, ouvimos um barulho diferente. Era o Seu Osmar. Tocando a nossa campainha. Por fora.", 0.5, "lento"),
 ("pipo", "Atrás dele estavam a Dona Telma, o Juninho, o Seu Geraldo e o cachorro dele, o Pirata.", 0.35, "rapido"),
 ("pipo", "Cada um com alguma coisa na mão. Marmita. Sacola de mercado. Até um caderno pra ajudar a minha mãe a estudar.", 0.4),
 ("pipo", "A minha mãe chorou de novo. Mas era outro choro.", 0.55, "lento"),
 ("pipo", "Aqui fora, ninguém tem campainha mágica. E quem mais precisa quase nunca avisa. Então bate você na porta.", 0.4, "lento"),
 ("pipo", "E você? Tem alguém perto de você que parou de pedir ajuda?", 0.3),
 ("pipo", "Porque nesta cidade, quem toca primeiro é o vizinho.", 0.5, "lento"),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "mae":  ("pt-BR-FranciscaNeural", "+0%", "+0Hz"),
 "vo":   ("pt-BR-AntonioNeural", "-10%", "-30Hz"),
}
KEYWORDS = ['campainha', 'sozinha', 'ajuda', 'alto', 'esquina', 'telma', 'braço', 'três', 'vizinhos', 'sopa', 'juninho',
            'luz', 'geraldo', 'lanterna', 'ocupada', 'barulho', 'osmar', 'viúvo', 'azul', 'meses', 'fone', 'mãe', 'trabalha',
            'estuda', 'reclama', 'nunca', 'bem', 'noite', 'cozinha', 'contas', 'chorando', 'fio', 'incomodar', 'dormir',
            'fora', 'toquei', 'mesmo', 'devagar', 'pijama', 'barba', 'dois', 'anos', 'isso', 'café', 'foto', 'esposa', 'riu',
            'diferente', 'pirata', 'marmita', 'sacola', 'caderno', 'estudar', 'outro', 'choro', 'mágica', 'avisa', 'porta',
            'vizinho', 'primeiro', 'cidade']
