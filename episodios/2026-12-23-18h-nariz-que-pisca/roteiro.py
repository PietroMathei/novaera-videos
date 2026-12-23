# Nesta Cidade 2312-18 — "O nariz que pisca" (roteiro novo, fórmula de 21/12)
# (falante, texto, pausa_depois[, ritmo])
TITLE = 'O NARIZ QUE PISCA'
WORD = ''
HOOK = 'Ele mentiu pra mim a vida inteira. Por amor.'
LINES = [
 ("pipo", "Meu pai disse que não tava com fome. E o nariz dele piscou, vermelho, igual luz de Natal.", 0.4),
 ("pipo", "Ele empurrou o prato pra mim, e sorriu.", 0.45, {"rate": "-4%"}),
 ("pipo", "Se o seu pai te desse um presente que ele não pode pagar, você aceitaria, ou devolveria? Escreve: aceito, ou devolvo.", 0.4, {"rate": "+3%"}),
 ("pipo", "Nesta cidade, quando alguém mente pra cuidar de você, o nariz acende, igual pisca-pisca.", 0.35),
 ("pipo", "E o do meu pai vivia aceso.", 0.4),
 ("pai",  "Já jantei no serviço, filho.", 0.35),
 ("pipo", "Piscou. O sapato dele tinha um furo na sola, e ele disse que tava ótimo. Piscou de novo.", 0.35, "rapido"),
 ("pai",  "Cansado? Eu? Nada.", 0.35),
 ("pipo", "Piscou tanto, que iluminou o corredor.", 0.45),
 ("pipo", "Se na sua casa tem alguém assim, manda esse vídeo pra quem sempre diz que já comeu.", 0.45),
 ("pipo", "Aí, no Natal, ele me deu o tênis que eu queria. Aquele, da vitrine.", 0.35),
 ("pai",  "Tava na promoção. Sobrou dinheiro.", 0.4),
 ("pipo", "O nariz dele brilhou mais que a árvore inteira.", 0.6, "lento"),
 ("pipo", "Eu calcei o tênis, andei até ele, e falei: pai, ficou apertado. Vamos trocar por um sapato pra você?", 0.45),
 ("pipo", "E o meu nariz acendeu.", 0.7, "lento"),
 ("pai",  "Ah, filho. Você aprendeu comigo, né?", 0.6, "lento"),
 ("pipo", "A gente riu, com o nariz piscando, os dois. E trocou. Na noite de Natal, ele abriu um sapato novo, sem furo.", 0.5),
 ("pipo", "Aqui fora, o nariz não acende. Então repara. No prato vazio. No sapato gasto. E cuida de volta.", 0.5, "lento"),
 ("pipo", "Hoje, quando o meu pai diz que não tá com fome, eu nem espero o nariz piscar. Divido o prato no meio.", 0.45, "lento"),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "pai":  ("pt-BR-AntonioNeural", "-6%", "-22Hz"),
}
KEYWORDS = ['pai', 'fome', 'nariz', 'piscou', 'vermelho', 'natal', 'prato', 'sorriu', 'presente', 'pagar', 'aceitaria', 'devolveria',
            'aceito', 'devolvo', 'mente', 'cuidar', 'acende', 'pisca-pisca', 'aceso', 'jantei', 'serviço', 'sapato', 'furo', 'sola',
            'ótimo', 'cansado', 'nada', 'iluminou', 'corredor', 'manda', 'comeu', 'tênis', 'vitrine', 'promoção', 'dinheiro',
            'brilhou', 'árvore', 'apertado', 'trocar', 'acendeu', 'aprendeu', 'riu', 'novo', 'repara', 'vazio', 'gasto', 'cuida',
            'hoje', 'divido', 'meio']
