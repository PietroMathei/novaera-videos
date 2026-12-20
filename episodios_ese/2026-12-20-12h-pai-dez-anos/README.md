# Formato "E se...?" — post das 12h do Nova Era

Molde completo e testado: **"E se a sua vó virasse gamer?"** (44,7 s, 33 planos, 15,4 mudanças/10 s, rosto grande 37% do tempo, queda de som máx. 6 dB, loop perfeito).

## Receita (vem do vídeo de 390 mil views em 48 h)
1. **Pergunta "E se...?" = título = 1ª frase.** Porta universal: mãe, pai, vó, vô, irmão, professora, cachorro.
2. **Dia 1 → Dia 5**, cada dia mais absurdo, cada dia com cartão `fx4.dia_card` e cenário novo.
3. **Virada**: os papéis se invertem (ex.: agora quem esconde o controle é ela).
4. **CTA de uma palavra, como piada**: `fx4.comment_panel` com a mão do personagem digitando a PALAVRA. Nunca pedir pra seguir ou se inscrever.
5. **Último quadro = primeiro quadro** (plano `loop_end` redesenha o `s_open` em t=0).

## Números-alvo (o `medir.py` confere tudo e imprime OK ou FALHOU)
| métrica | alvo | por quê |
| --- | --- | --- |
| duração | 45–60 s | vídeo de 49 s teve 97% de duração média |
| mudanças na tela | ≥ 13 a cada 10 s | gringos: 13, nossos antigos: 4 |
| rosto grande | 25–50% do tempo | gringos: até 1/3; nossos antigos: 0% |
| 1º quadro | cabeça ≈ 40% da altura | é no 1º quadro que a pessoa decide |
| queda de som entre falas | < 15 dB (trilha bem baixa, pedido do Pietro) | nossos antigos caíam 10–16 dB (buraco); trilha e efeitos ficam baixos |
| loop | diferença < 6 | o vídeo recomeça sem a pessoa perceber |

## Como fazer um episódio novo
```
cp -r formato_ese episodios_ese/AAAA-MM-DD-slug    # copia o molde (rm vo/ part*.mp4 mix*.wav teste_*.mp4 folha.jpg sel.jpg)
# 1. roteiro.py: TITLE, WORD, LINES (fala, texto, pausa), VOICES, KEYWORDS
python3 gen_voz.py                                 # vozes grátis Edge TTS + tempo de cada palavra
# 2. ep.py: troque os planos (s_*) e o SB (uma lista de planos por fala; 4º campo True = close de rosto)
python3 render.py folha                            # 1 quadro por plano em folha.jpg -> OLHE antes de renderizar
python3 render.py 0 2 & python3 render.py 1 2 & python3 audio.py; wait
printf "file part0.mp4\nfile part1.mp4\n" > parts.txt
ffmpeg -y -f concat -safe 0 -i parts.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 22 -c:a aac -b:a 160k -shortest -movflags +faststart final.mp4
python3 medir.py final.mp4                         # tem que imprimir OK
```
Ajustes que resolvem quando falha: ritmo baixo → mais planos curtos, `fx4.punch`, `fx4.pontos`, `fx4.balao` no meio do plano. Rosto baixo → troque planos médios por `close(...)`. Queda de som → pausa menor ou efeito (`whoosh`, `pop`) no respiro.

## Biblioteca nova usada aqui
- `lib_close` — `close(img,t,char,expr,fill)`: rosto em close com 18 expressões extras (fulminante, furia, panico, chorando_rio, gargalhada, viciado, malandro…), `eyes_only` (olhar de mãe), `two_shot`.
- `lib_game` — Blocolândia (jogo de blocos NOSSO): 6 mundos, `avatar` com 7 parentes, `chefao` com 5 humores, HUD, ranking, game over, `celular`/`tv`/`controle`/`tablet` com 6 telas prontas.
- `lib_sets4` — 16 cenários de casa: sala_tv, quarto_madrugada, sob_cobertor, porta_fresta, carro_dentro, mesa_jantar, festa_aniversario, cozinha_geladeira, varanda_rede…
- `lib_fx4` — dia_card, ese_title, comment_panel, balao, paciencia, circulo, pontos, punch, emoji_burst, rec_frame, texto_impacto, relogio_canto, setinha_olha.
- Catálogo visual: `biblioteca/catalogo_v4.jpg`.

Ideias prontas: `IDEIAS.md` (39 perguntas com os 5 dias, a virada e a palavra). Nunca usar nome, logo ou boneco de jogo real.

## Novidades de 17/12 (valem para os dois formatos)
- `HOOK = '...'` no roteiro.py: texto-gancho de curiosidade (até ~60 caracteres, 2 linhas) que aparece numa caixa clara nos 2,6 s iniciais e no quadro final (o loop continua perfeito). Ele não repete a 1ª fala: promete o que vai acontecer ("Ele parou de ensinar… e a árvore dele começou a morrer."). No "E se", o ese_title já faz esse papel: deixe `HOOK = ''`.
- Ritmo por fala na voz grátis: 4º campo opcional em LINES, `"lento"` (emoção, revelação, lição) ou `"rapido"` (correria, piada, susto).
- O render.py daqui serve para os dois formatos (no Nesta Cidade, copie-o para o episódio). Ele faz reenquadramento duplo em planos acima de 1,9 s e só esconde a legenda da última fala quando há WORD (o CTA do "E se").
- Etiquetas (`label_pop`) sempre inteiras dentro da tela: centro entre x = 300 e 780 para textos longos. No s_open, a etiqueta da regra fica acima de y = 1150, porque a caixa do gancho ocupa y ≈ 1200–1390.
