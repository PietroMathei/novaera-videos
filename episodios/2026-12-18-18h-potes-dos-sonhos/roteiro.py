# Nesta Cidade 1812-18 — "Os potes dos sonhos" (texto exato do doc de roteiros do Pietro)
# (falante, texto, pausa_depois[, ritmo])
TITLE = 'OS POTES DOS SONHOS'
WORD = ''
HOOK = 'Ela parou no meio da música... e nunca mais tocou.'
LINES = [
 ("pipo", "Nesta cidade, quando alguém desiste de um sonho por medo, o sonho vai pra um pote na prateleira da prefeitura.", 0.3),
 ("pipo", "São milhares de potes. Com etiqueta e tudo.", 0.3),
 ("pipo", "O Seu Ari guardou o pote “avião”. Ele nunca visitou o filho que mora em Manaus.", 0.35),
 ("pipo", "A Dona Neusa guardou “carteira de motorista”. Faz trinta anos que ela vai de ônibus.", 0.35),
 ("pipo", "O Bruno, da minha rua, guardou “palco”. Ele canta lindo. No chuveiro.", 0.4),
 ("pipo", "E os potes vão pegando poeira. Todo mundo diz que um dia volta pra buscar. Ninguém volta.", 0.45),
 ("pipo", "Lá em casa tem um violão encostado atrás da porta. Ninguém toca.", 0.4),
 ("pipo", "Mãe, de quem é esse violão?", 0.3),
 ("mae",  "Era meu. Faz tempo.", 0.45),
 ("pipo", "Ela disse “era” de um jeito que doeu.", 0.5, "lento"),
 ("pipo", "No sábado, fui escondido até a prefeitura. Andei pelo corredor dos potes até achar: “violão. Solange.”", 0.45, "rapido"),
 ("pipo", "Lá dentro tinha uma menina de doze anos, tocando numa festa, com as mãos tremendo. Parada no meio da música.", 0.45),
 ("pipo", "Eu entendi. Ela parou porque alguém riu. E nunca mais começou.", 0.5),
 ("pipo", "Tentei tirar o pote da prateleira. Não saía. Só quem guardou pode buscar.", 0.45),
 ("pipo", "Então eu fiz a coisa mais difícil da minha vida. Contei pra ela.", 0.4),
 ("pipo", "Mãe, eu achei o seu pote.", 0.55, "lento"),
 ("pipo", "Ela ficou quieta muito tempo. Depois pegou o casaco.", 0.45),
 ("pipo", "Na prefeitura, as mãos dela tremiam igualzinho às da menina do pote. Mas ela pegou.", 0.5),
 ("pipo", "Quando a tampa abriu, a música continuou exatamente de onde tinha parado.", 0.55, "lento"),
 ("pipo", "E aí foi um atrás do outro. O Seu Ari pegou o avião. A Dona Neusa pegou a carteira. O Bruno pegou o palco.", 0.35, "rapido"),
 ("pipo", "Naquela noite teve show na praça. O Bruno cantando. A minha mãe no violão, errando um acorde a cada três. Ninguém ligou.", 0.4),
 ("pipo", "E a prateleira da prefeitura ganhou um espaço vazio. O primeiro em cem anos.", 0.5),
 ("pipo", "Aqui fora não tem prateleira. Mas tem sonho guardado. E sonho não tem validade. Ainda dá tempo de buscar.", 0.4, "lento"),
 ("pipo", "E você? Que sonho você guardou porque teve medo?", 0.3),
 ("pipo", "Porque nesta cidade, coragem é voltar pra buscar.", 0.5, "lento"),
]
VOICES = {  # (voz, rate, pitch)
 "pipo": ("pt-BR-AntonioNeural", "+5%", "+0Hz"),
 "mae":  ("pt-BR-FranciscaNeural", "+0%", "+0Hz"),
}
KEYWORDS = ['sonho', 'medo', 'pote', 'potes', 'prateleira', 'prefeitura', 'milhares', 'etiqueta', 'ari', 'avião', 'filho',
            'manaus', 'neusa', 'carteira', 'motorista', 'trinta', 'ônibus', 'bruno', 'palco', 'lindo', 'chuveiro', 'poeira',
            'ninguém', 'violão', 'porta', 'era', 'doeu', 'sábado', 'escondido', 'solange', 'menina', 'doze', 'festa',
            'tremendo', 'música', 'riu', 'nunca', 'saía', 'guardou', 'difícil', 'contei', 'achei', 'quieta', 'casaco',
            'tremiam', 'pegou', 'tampa', 'continuou', 'show', 'praça', 'acorde', 'três', 'vazio', 'cem', 'validade',
            'tempo', 'buscar', 'coragem', 'cidade']
