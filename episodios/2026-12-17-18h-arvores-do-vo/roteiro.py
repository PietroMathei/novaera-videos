# Nesta Cidade 1712-18 — "As árvores do vô" (texto exato do doc de roteiros do Pietro)
# (falante, texto, pausa_depois)
TITLE = 'AS ÁRVORES DO VÔ'
WORD = ''
LINES = [
 ("pipo", "Nesta cidade, toda vez que um avô ensina alguma coisa pra alguém, nasce uma árvore no quintal dele.", 0.3),
 ("pipo", "O vô Dito ensinou meio bairro a nadar no rio. O quintal dele virou uma floresta.", 0.3),
 ("pipo", "A vó Nair ensinou três gerações a fazer pão de queijo. Tem pé de goiaba até no telhado.", 0.3),
 ("pipo", "O Seu Kenji ensinou a consertar bicicleta. Nasceu um ipê roxo no meio da garagem.", 0.4),
 ("pipo", "O meu vô Zé tinha uma árvore só. Uma mangueira velha.", 0.35),
 ("pipo", "Ele mora sozinho. E ninguém mais pede pra ele ensinar nada. Agora tem vídeo pra tudo.", 0.4),
 ("vo",   "Pipo, quer aprender a fazer pipa? A pipa do Pipo!", 0.3),
 ("pipo", "Ah, vô... pipa já vem pronta na loja.", 0.45),
 ("pipo", "Ele riu. Mas a mangueira perdeu uma folha.", 0.5),
 ("pipo", "Domingo após domingo, eu inventava uma desculpa. E a mangueira ia secando.", 0.45),
 ("pipo", "Um dia, a minha mãe chegou com o telefone na mão e os olhos vermelhos. O vô tinha ido pro hospital.", 0.5),
 ("pipo", "Corri pro quintal dele. A mangueira estava quase sem folhas.", 0.45),
 ("pipo", "Na gaveta, achei o caderno de pipas dele. Tinha desenho, medida, até o nome dos ventos.", 0.4),
 ("pipo", "Sentei no chão da varanda e tentei fazer uma sozinho. Errei a vareta. Rasguei o papel. Colei torto.", 0.4),
 ("pipo", "E quando eu levantei a pipa, aconteceu uma coisa.", 0.5),
 ("pipo", "Na mangueira, nasceu um broto. Verdinho. Do tamanho de uma unha.", 0.5),
 ("pipo", "A árvore não nasce quando o avô ensina. Nasce quando alguém aprende.", 0.55),
 ("pipo", "Na semana seguinte, o vô voltou pra casa. Fraquinho, na cadeira de rodas.", 0.4),
 ("pipo", "E o quintal dele estava cheio. O Seu Kenji, a vó Nair, os netos de todo mundo. Cada um com papel de seda na mão.", 0.35),
 ("vo",   "Primeiro a vareta, depois a linha. Devagar.", 0.4),
 ("pipo", "Naquele dia, a mangueira floriu inteira. E o céu da cidade ficou cheio de pipa.", 0.5),
 ("pipo", "Aqui fora não nasce árvore. Mas a pergunta faz bem do mesmo jeito. Pergunta como ele fazia. Senta e aprende.", 0.4),
 ("pipo", "E você? O que o seu avô ou a sua avó sabe fazer que você nunca pediu pra aprender?", 0.3),
 ("pipo", "Porque nesta cidade, quem aprende planta.", 0.5),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "vo":   ("pt-BR-AntonioNeural", "-10%", "-30Hz"),
}
KEYWORDS = ['avô', 'vô', 'ensina', 'ensinou', 'árvore', 'quintal', 'dito', 'nadar', 'rio', 'floresta', 'nair', 'três',
            'pão', 'queijo', 'goiaba', 'telhado', 'kenji', 'bicicleta', 'ipê', 'roxo', 'zé', 'mangueira', 'sozinho',
            'ninguém', 'vídeo', 'pipa', 'loja', 'folha', 'domingo', 'desculpa', 'secando', 'telefone', 'vermelhos',
            'hospital', 'folhas', 'gaveta', 'ventos', 'vareta', 'papel', 'torto', 'broto', 'verdinho', 'unha',
            'aprende', 'cadeira', 'cheio', 'seda', 'devagar', 'floriu', 'céu', 'pergunta', 'planta', 'cidade']
