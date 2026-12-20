# Nesta Cidade 2012-18 — "Os abraços no casaco" (texto exato do doc de roteiros do Pietro)
# (falante, texto, pausa_depois[, ritmo])
TITLE = 'OS ABRAÇOS NO CASACO'
WORD = ''
HOOK = 'Ele não vem pro Natal... mas deixou o casaco.'
LINES = [
 ("pipo", "Nesta cidade, todo abraço que a gente recebe fica guardado no casaco.", 0.3),
 ("pipo", "Por isso os casacos daqui ficam mais pesados com o tempo. E mais quentinhos.", 0.35),
 ("pipo", "O casaco da Dona Rute tem abraço de quarenta netos. Ela nem sente frio no inverno.", 0.35),
 ("pipo", "O do Rafael, que acabou de virar pai, ganhou um abraço tão pequeno que coube no bolso.", 0.35),
 ("pipo", "Já o Seu Lázaro, que mora sozinho no fim da rua, usa um casaco fininho. Leve demais.", 0.45),
 ("pipo", "O meu pai é caminhoneiro. Ele passa vinte dias na estrada e volta por quatro.", 0.4),
 ("pipo", "Esse ano, ele não vem pro Natal. A carga atrasou no Mato Grosso.", 0.4),
 ("pai",  "Filho, desculpa. Ano que vem eu compenso, tá?", 0.45),
 ("pipo", "Tá bom, pai.", 0.5, "lento"),
 ("pipo", "Desliguei e fui pro quarto. Fiquei com raiva. Do caminhão, da estrada, do Natal.", 0.4, "rapido"),
 ("pipo", "Abri o armário pra pegar o meu casaco e achei o dele. O casaco velho de couro que ele deixa em casa.", 0.4),
 ("pipo", "Vesti. Era enorme. E pesado.", 0.45),
 ("pipo", "Aí eu senti. Um abraço no ombro. Do dia que eu aprendi a andar de bicicleta.", 0.4, "lento"),
 ("pipo", "Outro no peito. Do dia que eu tive febre e ele dirigiu a noite inteira pra chegar.", 0.4),
 ("pipo", "Bolso, manga, gola. O casaco estava cheio. E todos os abraços eram meus.", 0.45),
 ("pipo", "Ele não leva o casaco pra estrada. Deixa aqui. Cheio de mim.", 0.55, "lento"),
 ("pipo", "Saí na rua com ele. E passei pela casa do Seu Lázaro. Ele estava na janela, sozinho, olhando as luzinhas dos outros.", 0.4),
 ("pipo", "Eu bati na porta. E dei um abraço nele. Sem motivo.", 0.45),
 ("pipo", "Ele ficou parado um tempão. Depois abraçou de volta. Forte.", 0.5, "lento"),
 ("pipo", "Na noite de Natal, a rua inteira foi lá. Um abraço de cada vez, o casaco do Seu Lázaro ficou pesado de verdade.", 0.45),
 ("pipo", "E à meia-noite, o meu celular tocou. Era o meu pai, num posto de estrada, com outros caminhoneiros.", 0.4, "rapido"),
 ("pipo", "Ele abriu os braços na frente da câmera. E eu juro: eu senti no casaco.", 0.6, "lento"),
 ("pipo", "Aqui fora, abraço não fica guardado no casaco. Fica na gente. Então dá. Hoje. Em quem tá perto e em quem tá longe.", 0.4, "lento"),
 ("pipo", "E você? Quem você abraçaria agora, se pudesse?", 0.3),
 ("pipo", "Porque nesta cidade, ninguém passa frio sozinho.", 0.5, "lento"),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "pai":  ("pt-BR-AntonioNeural", "-6%", "-22Hz"),
}
KEYWORDS = ['abraço', 'abraços', 'casaco', 'casacos', 'pesados', 'quentinhos', 'rute', 'quarenta', 'netos', 'frio', 'rafael', 'pai',
            'pequeno', 'bolso', 'lázaro', 'sozinho', 'fininho', 'leve', 'caminhoneiro', 'vinte', 'quatro', 'natal', 'carga',
            'desculpa', 'compenso', 'raiva', 'caminhão', 'estrada', 'couro', 'enorme', 'pesado', 'senti', 'ombro', 'bicicleta',
            'peito', 'febre', 'noite', 'manga', 'gola', 'cheio', 'meus', 'mim', 'janela', 'luzinhas', 'porta', 'motivo',
            'forte', 'rua', 'inteira', 'verdade', 'meia-noite', 'celular', 'braços', 'juro', 'gente', 'hoje', 'perto', 'longe',
            'cidade', 'ninguém']
