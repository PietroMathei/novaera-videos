# Métricas e testes do Nova Era

## Base (13/11 a 17/12/2026, dados do Buffer em 17/12)
| canal | views por post (Buffer, dez) | tempo médio assistido | comentários |
| --- | --- | --- | --- |
| YouTube | 1.100–1.400 (quase sempre igual) | sem dado | 3 em 19 posts |
| Instagram | Nesta Cidade 1.170–1.500 · E se 139 / 870 / 142 | Nesta 49–77 s (de ~150 s) · E se 15–21 s (de ~46 s) | 0 em 23 posts |
| TikTok | Nesta Cidade 370–640 · E se 466 / 386 | Nesta 20–40 s · E se 10–14 s | 6 em 22 posts |

Melhores de todos: YouTube 4.630 ("a sua sombra mostra o que você sente", 20/11) e 3.978 ("quem mente encolhe", 22/11).
Os dois foram postados direto no app e o texto do post começava pela regra + reticências ("Nesta cidade, quem mente encolhe… mas o meu pai não parava de crescer.").

### O que os números dizem
1. **Comentário quase zero.** "Comenta [PALAVRA]" e perguntas de reflexão ("Qual muro você ainda pode derrubar?") não renderam comentário.
   Os únicos posts com comentários pediam **um nome ou um número**: "Quantas horas você já deu pra ele hoje?" (8 no IG), "Escreve o nome de quem você pensou hoje" (4 no TikTok), "Quem faz chover em você?" (7 no IG).
2. **0 seguidores novos no Instagram.** Quem assiste não segue.
3. **YouTube travado em ~1.200–1.400.** É o público de teste de cada Short; nenhum vídeo recente passou disso.
4. **"E se" rende menos que "Nesta Cidade" no Instagram e no TikTok** (poucos dados: 4 vídeos). Teste até 24/12 combinado com o Pietro.
5. **4 posts não foram ao YouTube** ("daily posting limit for this channel has been reached"): 11/12 18h, 15/12 12h, 15/12 18h e 17/12 12h.

## Teste de 18/12 a 24/12 (mesma voz grátis, mesmos 2 formatos, roteiros do doc)
Mudanças:
- **Texto-gancho na tela** nos 2,6 s iniciais (HOOK no roteiro.py, desenhado pelo render.py e repetido no quadro final, pra manter o loop).
- **Ritmo por fala** na voz grátis (4º campo "lento" / "rapido" no LINES).
- **Texto do post:** 1ª linha = o gancho da história (não "Todo mundo..."), pergunta que se responde com **um nome, um número ou um emoji**.
- **Título do YouTube:** o gancho de curiosidade (até ~60 caracteres) + " #shorts", em vez do nome do episódio.
- **Registro:** toda execução atualiza a tabela abaixo com os posts de 48 h atrás.

Comparar no dia 25/12 com a base acima: views por post, tempo médio assistido, comentários e seguidores.

## Fórmula nova (a partir de 21/12 18h; encerra o teste de 18 a 24/12)
Decisão do Pietro em 21/12: sem a comédia "E se...?", só emoção em família. 22/12 ainda tem 2 vídeos (12h e 18h); de 23/12 em diante, 1 por dia às 18h.
- 90 a 110 s; abre na cena mais forte; escolha de dois lados entre 5 e 12 s; regra mágica em uma frase; "manda pra quem..." perto dos 45 s; loop.
- Voz CapCut nos 3 primeiros (se o áudio chegar): 2112-18, 2212-12, 2212-18.
- Base de comparação (Instagram, mediana): Nesta Cidade 1.307 views (20 vídeos, 07 a 20/12); E se 344 views (6 vídeos).
- Metas: 3 comentários por vídeo e mais de 2 compartilhamentos. Balanços: 24/12 (3 vídeos) e 29/12 (7 dias).

### Mudança de 24/12 (decisão do Pietro)
Todo vídeo volta a abrir por **"Nesta cidade, [regra]"** (vale a partir de 25/12). Os 4 que abriram pela cena, medidos em 24/12, fizeram no Instagram 213, 552, 140 e 133 views, contra ~1.300 dos Nesta Cidade de 07 a 20/12, que eram mais longos (~150 s).
Junto com a abertura mudaram a duração e a escolha aos 5–12 s, então a causa não está provada.

## Posts (atualizado a cada execução; números de ~48 h depois)
| data | formato | título | YT views | IG views | IG tempo médio (s) | TT views | TT tempo médio (s) | comentários (soma) | IG compart. / salvos | voz |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-12-14 12h | Nesta Cidade | (mesa de jantar) | 1136 | 1217 | 57 | 468 | 34 | 5 |
| 2026-12-14 18h | Nesta Cidade | (o fio esticado) | 1061 | 1353 | 71 | 449 | 28 | 0 |
| 2026-12-15 12h | E se | E se a sua vó virasse gamer? | erro (limite) | 139 | 16 | 466 | 10 | 0 |
| 2026-12-15 18h | Nesta Cidade | A mochila que pesa | erro (limite) | 1329 | 55 | 427 | 27 | 0 |
| 2026-12-16 12h | E se | E se a sua mãe contasse até três de verdade? | 1665 | 873 | 21 | 389 | 14 | 0 |
| 2026-12-16 18h | Nesta Cidade | As pegadas de luz | sem post no Buffer | 1269 | 60 | 388 | 21 | 0 |
| 2026-12-17 12h | E se | E se o monstro de baixo da cama tivesse medo de você? | erro (limite) | 148 | 15 | 244 | 7 | 0 |
| 2026-12-17 18h | Nesta Cidade | As árvores do vô | 1149 | 840 | 52 | 405 | 20 | 0 |
| 2026-12-18 12h | E se | E se o gato da casa fosse o chefe da família? | erro (limite) | 410 | 17 | 458 | 10 | 0 |
| 2026-12-18 18h | Nesta Cidade | Os potes dos sonhos | erro (limite) | 174 | 33 | 116 | 11 | 0 |
| 2026-12-19 12h | E se | E se o seu tio do pavê virasse comediante? | 1258 | 275 | 18 | 206 | 9 | 0 | 1 / 0 | grátis |
| 2026-12-19 18h | Nesta Cidade | A campainha que toca sozinha | não agendado (limite 1/dia do Buffer no YouTube) | 1304 | 75 | 309 | 19 | 0 | 0 / 0 | grátis |
| 2026-12-21 12h | E se | E se a geladeira da sua casa falasse? | erro (limite) | 202 | 17 | 674 | 9 | 0 | 0 / 0 | grátis |
| 2026-12-20 12h | E se | E se o seu pai voltasse a ter dez anos? | erro (limite) | 1198 | 20 | 503 | 10 | 0 | 1 / 0 | grátis |
| 2026-12-20 18h | Nesta Cidade | Os abraços no casaco | 1079 | 1322 | 50 | 435 | 17 | 1 | 0 / 1 | grátis |
| 2026-12-21 18h | Nesta Cidade (fórmula nova) | Um pedaço de bolo só | 1243 | 213 | 41 | 436 | 13 | 0 | 0 / 0 | grátis |
| 2026-12-22 12h | Nesta Cidade (fórmula nova) | As letras que fogem | erro (limite) | 552 | 30 | 821 | 17 | 0 | 0 / 1 | grátis |
| 2026-12-22 18h | Nesta Cidade (fórmula nova) | O varal da vó | 1089 | 140 | 19 | 411 | 9 | 1 | 0 / 0 | grátis |
| 2026-12-23 18h | Nesta Cidade (fórmula nova) | O nariz que pisca | 1035 | 135 | 18 | 388 | 10 | 1 | 0 / 0 | grátis |
| 2026-12-24 18h | Nesta Cidade (fórmula nova) | A mãe que sumia das fotos | 1046 | 285 | 22 | 455 | 14 | 0 | 0 / 1 | grátis |
| 2026-12-25 12h | Nesta Cidade 3D (1min33) | A luz da varanda | só TT/IG | 1968 | 38 | 389 | 19 | 0 | 2 / 7 | CapCut +15% |
| 2026-12-25 18h | Nesta Cidade 3D (1min23) | A última vez no colo | 7747 | 2209 | 38 | 440 | 22 | 2 | 0 / 4 | CapCut +15% |
| 2026-12-26 12h | Nesta Cidade 3D 2 partes (2min00) | A chave que não abria nada (parte 1) | 8317 (postado à mão pelo Pietro) | 22000 | 81 | 453 | 33 | 5 | 15 / 62 | Pietro natural |
| 2026-12-26 18h | Nesta Cidade 3D única (2min57) | O empurrador do sol | 27600 | 4410 | 69 | 486 | 36 | 1 | 3 / 6 | Pietro natural |
| 2026-12-27 12h | Nesta Cidade 3D 2 partes (2min35) | A chave que não abria nada (parte 2) | 1175 (YouTube, 27/12 18:05) | 3900 | 64 | 189 | 16 | 2 | 6 / 13 | Pietro natural |
| 2026-12-28 12h | Nesta Cidade 3D 2 partes (1min58) | O espelho atrasado (parte 1) | só TT/IG | 22441 | 73 | 3223 | 42 | 7 | 89 / 106 | Pietro natural |
| 2026-12-28 18h | Nesta Cidade 3D única (2min13) | A mão no meio da praça | erro (limite) | 3246 | 53 | 174 | 26 | 1 | 3 / 6 | Pietro natural |
| 2026-12-29 12h | Nesta Cidade 3D 2 partes (2min15) | O espelho atrasado (parte 2) | bloqueado (plano grátis) | 2569 | 70 | 900 | 21 | 0 | 4 / 6 | grátis |
| 2026-12-29 18h | Nesta Cidade 3D única (2min23) | O espirro que volta o tempo | bloqueado (plano grátis) | 1983 | 70 | 608 | 33 | 0 | 0 / 5 | grátis |
| 2026-12-30 12h | Nesta Cidade 3D 2 partes (2min28) | A chuva pra cima (parte 1) | bloqueado (plano grátis) | 2461 | 75 | 567 | 33 | 0 | 3 / 6 | grátis |
| 2026-12-30 18h | Nesta Cidade 3D única (2min26) | A corrida das sombras | bloqueado (plano grátis) | 2193 | 78 | 459 | 38 | 0 | 0 / 4 | grátis |
| 2026-12-30 21h | Corte do sol 1/9 (1min08) | E se o sol nunca mais nascesse? (corte 1) | — | 1856 | 31 | 396 | 18 | 1 | 1 / 1 (TT: 20 compart.) | Pietro (Eleven) |

## Balanço de 29/12: 3D (desde 25/12) contra os anteriores (Buffer, 29/12 à noite)
Tempo médio dividido pela duração do vídeo = quanto do vídeo a pessoa vê, em média.
| grupo | IG views | IG tempo/duração | TT views | TT tempo/duração | IG compart. |
| --- | --- | --- | --- | --- | --- |
| Antigos 2D, 07 a 20/12 (~150 s) | ~1.300 (mediana) | ~0,35 a 0,47 | 300 a 470 | ~0,15 a 0,23 | 0 ou 1 |
| Fórmula curta 2D, 21 a 24/12 (90–110 s) | 135 a 552 | ~0,20 | 390 a 820 | ~0,10 a 0,15 | 0 |
| 3D, partes 1 (chave 26/12, espelho 28/12) | 22.000 e 22.051 | 0,68 e 0,62 | 453 e 3.211 | 0,28 e 0,35 | 15 e 87 |
| 3D, partes 2 (chave 27/12; espelho 29/12 só com 7 h) | 3.900 (e 2.047) | 0,41 (e 0,50) | 189 (e 194) | 0,10 | 6 (e 3) |
| 3D, únicas e 25/12 (colo, varanda, sol, mão) | 1.968 a 4.410 | 0,39 a 0,46 | 105 a 486 | 0,17 a 0,27 | 0 a 3 |
YouTube 3D: 7.747 (colo), 8.317 (chave p1, postado à mão), 27.600 (sol), contra ~1.100 a 1.400 antes. Parte 2 da chave: 1.175.
