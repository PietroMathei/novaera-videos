# "E se...?" — 21/12 12h (roteiro 2112-12 do doc do Pietro): "E se a geladeira da sua casa falasse?"
# (falante, texto, pausa_depois, ritmo opcional)
TITLE = 'E SE A GELADEIRA DA SUA CASA FALASSE?'
WORD = 'PUDIM'
HOOK = ''  # o ese_title já é o gancho
LINES = [
 ("narr", "E se a geladeira da sua casa falasse?", 0.6, {"rate": "-5%"}),
 ("gela", "Fecha essa porta! Tá saindo o frio!", 0.7, "rapido"),
 ("narr", "Dia um: ela reclama toda vez que você abre e não pega nada.", 0.7),
 ("narr", "Dia dois: ela conta pra sua mãe quem comeu o pudim.", 0.6),
 ("gela", "Foi ele. Duas colheradas. Direto da travessa.", 0.7),
 ("narr", "Dia três: ela esconde o refrigerante atrás da alface.", 0.7),
 ("narr", "Dia quatro: ela entra em greve. Só gela verdura.", 0.7),
 ("narr", "Dia cinco: ela pede férias. E vai pra praia com o freezer.", 0.7),
 ("narr", "E quando a família perguntou o que ela queria de verdade, ela respondeu:", 0.6, "lento"),
 ("gela", "Só queria ver vocês todos na mesa. Comendo junto.", 0.7, "lento"),
 ("narr", "Comenta pudim, se na sua casa também tem dedo-duro.", 2.4),
]
VOICES = {  # (voz, rate, pitch)
 "narr": ("pt-BR-AntonioNeural", "+10%", "-4Hz"),
 "gela": ("pt-BR-ThalitaMultilingualNeural", "+0%", "+0Hz"),
}
KEYWORDS = ['geladeira', 'falasse', 'fecha', 'porta', 'frio', 'um', 'dois', 'três', 'quatro', 'cinco', 'reclama', 'nada', 'mãe',
            'pudim', 'ele', 'duas', 'colheradas', 'travessa', 'esconde', 'refrigerante', 'alface', 'greve', 'verdura', 'férias', 'praia',
            'freezer', 'família', 'verdade', 'todos', 'mesa', 'junto', 'comenta', 'dedoduro']
