## DECISÕES DO PIETRO QUE VALEM PARA AS EXECUÇÕES (leia primeiro)
- **NADA DE VÍDEO TRAVADO (31/12, Pietro: "n quero mais videos assim"):** os dois vídeos de 31/12 refeitos "sem música" foram salvos corrompidos (~7 s de quadros quebrados no começo; o das 12h foi ao ar travado). Agora: `python3 motor3d/confere.py ARQUIVO.mp4` tem que imprimir OK **antes de todo commit de vídeo, depois de qualquer troca de som ou remontagem, e de novo no passo 6, antes do upload_asset**. Se der CORROMPIDO, não poste: refaça a montagem a partir do vídeo bom (monta.py agora também falha com erro de decodificação). Para trocar só o som de um vídeo pronto: `ffmpeg -i bom.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart novo.mp4` e confere.py. Os de 31/12 já foram consertados (18h trocado no Buffer antes de sair).
- **TRILHA DE MISTÉRIO (31/12, pedido do Pietro):** em todo vídeo de mistério, suspense ou terror leve, use a trilha dele `trilhas/misterio-numbers.m4a` a 1/3 do volume da narração, só o pedaço SEM VOZ, do 0:00 aos 47 s (a voz da música entra aos 48 s; o Pietro disse "no máximo 0:50, passou disso é loop"): `python3 som.py PASTA sem` e depois `python3 trilha.py PASTA ../trilhas/misterio-numbers.m4a .3` (antes do monta.py). A 1ª versão, misturada em mono, ficou "bugada" para ele: não use som.py com trilha. Nos outros tipos, sem música. Primeiro uso: 0101-12 (O canal que ninguém sabe quem é).
- **SEM MÚSICA (31/12, pedido do Pietro: "tira essa musiquinha podre"):** todo vídeo sai só com a voz e os efeitos. Use `python3 som.py PASTA sem`. Os dois vídeos de 31/12 foram refeitos sem música e reagendados.
- **CORTES DO SOL, TODO DIA ÀS 21h, DE 30/12/2026 A 07/01/2027 (pedido do Pietro em 29/12):** além dos vídeos das 12h e das 18h, posta 1 corte por dia do vídeo longo no TikTok e no Instagram. Os 9 arquivos e textos estão prontos em cortes-sol/LEIA.md. **Em TODA execução, de manhã e à noite, antes de encerrar:** veja no list_posts do Buffer quais cortes já estão agendados ou postados e agende os dos próximos 2 dias que faltarem (mesmo passo 6: upload_asset com o link raw, um create_post por canal, customScheduled às 21:00:00-03:00, isAiGenerated true). O plano aceita 10 posts agendados ao mesmo tempo: se faltar espaço, os das 12h e 18h têm prioridade. Depois da parte 9, acabou: não crie mais cortes.
- **YouTube em 28/12 às 18h: agende às 18:10 (não 18:00).** A parte 2 da chave foi agendada no YouTube para 27/12 às 18:05 (pedido do Pietro, ele já postou a parte 1 lá à mão). O Buffer só deixa 1 post a cada 24 h no YouTube; às 18:00 do dia 28 daria erro. TikTok e Instagram continuam às 18:00.
- **27/12 às 18h: SEM VÍDEO.** Em 26/12 à noite ele disse: "Se eu te mandei narração, pode gerar o das 18h do 27/12, se não, não crie e nem poste. Deixa pra outro dia." Ele não tinha mandado. **Não produza, não poste e não avise que faltou.** O das 12h de 27/12 já está agendado no Buffer.
- **28/12 (12h e 18h): FEITOS E AGENDADOS no Buffer em 27/12** (12h TikTok+Instagram; 18h TikTok+Instagram às 18:00 e YouTube às 18:10). Não agende de novo.
- **29/12 (12h e 18h): FEITOS E AGENDADOS no Buffer em 28/12** com voz grátis (sem gravação do Pietro): 12h TikTok+Instagram, 18h TikTok+Instagram. Não agende de novo.
- **YouTube no Buffer travado (28/12):** o post de 28/12 18:10 falhou por limite diário e o de 29/12 18h foi recusado ("máximo de posts por dia: 0"). Não insista no mesmo dia; tente de novo no próximo e avise se continuar.
- **YouTube bloqueado no plano grátis (29/12, manhã):** ao tentar agendar o de 29/12 18h, o Buffer respondeu "Automatic publishing to YouTube is not available on the Free plan right now". Não tente de novo até o Pietro resolver (mudar de plano ou postar à mão). TikTok e Instagram seguem normais.
- **30/12 (12h e 18h): FEITOS em 29/12 à noite** com voz grátis (o Pietro não mandou áudio) e agendados no Buffer: 12h TikTok+Instagram, 18h TikTok+Instagram (YouTube bloqueado no plano grátis). Não agende de novo.
- **01/01 (12h e 18h): FEITOS em 31/12 à noite** com voz grátis (o Pietro não mandou áudio) e agendados no Buffer (TikTok+Instagram; YouTube segue bloqueado no plano grátis): 12h "O canal que ninguém sabe quem é" parte 1, 18h "Todo mundo grava Nesta cidade". Não agende de novo.
- **02/01 (12h e 18h): FEITOS em 01/01 à noite** com voz grátis (o Pietro não mandou áudio) e agendados no Buffer (TikTok+Instagram; YouTube segue bloqueado no plano grátis): 12h "O canal que ninguém sabe quem é" parte 2 (com a trilha de mistério), 18h "Quem ri fica leve" (sem música). Não agende de novo. Corte do sol parte 5 (03/01 21h) também agendado.
- **03/01:** roteiros prontos em roteiros/0301-12.md ("O trem das coisas esquecidas", parte 1, aventura; a parte 2, 0401-12, ainda não foi escrita: o apito do vô plantado na parte 1 tem que voltar e resolver) e roteiros/0301-18.md ("O espantalho sem cara", terror leve). Enviados ao Pietro em .txt para gravar. Use exatamente esses.
- **02/01 (antigo):** roteiros prontos em roteiros/0201-12.md (parte 2: a torre tosse de ferrugem, o Pipo vira quem passa óleo e o novo canal dark; o prêmio vai pra Nina) e roteiros/0201-18.md ("Quem ri fica leve", emocionante). Use exatamente esses.
- **31/12 (12h e 18h): FEITOS em 30/12 à noite** com voz grátis (o Pietro não mandou áudio). 12h "A chuva pra cima" parte 2 agendado no Buffer (TikTok+Instagram); 18h "O saco do ano velho" (ver historico.md). Não agende de novo.
- **IDEIA DO PIETRO (30/12, 19h30):** "nesta cidade, todos gravam 'nesta cidade'": a cidade onde todo mundo grava vídeo de nesta cidade, com vários exemplos (padeiro, prefeito, vó, cachorro, canais dark que ninguém sabe quem é), sempre engraçado, e a cidade vai se criando em volta disso. Usada nos roteiros de 01/01: 12h "O canal que ninguém sabe quem é" (parte 1, mistério engraçado; a parte 2 em 02/01 resolve: a torre do relógio é o canal dark e postou "amanhã, o Pipo some") e 18h "Todo mundo grava Nesta cidade" (comédia). Volte a esse universo de vez em quando.
- **30/12 às 18h:** roteiro pronto, "A corrida das sombras" (roteiros/3012-18.md).
- **Render mais rápido:** duas metades em paralelo (`node render.cjs EP a.mp4 0 72 1080` e `node render.cjs EP b.mp4 72 999 1080`), cerca de 75 min, e juntar com concat.

# Vídeos prontos (feitos à mão) esperando o horário
Nome: AAAA-MM-DD-HHh-slug.mp4. A tarefa agendada, antes de criar um vídeo novo, olha aqui:
se existir um arquivo com a data de hoje e o horário desta execução, ela NÃO cria outro — move o arquivo para videos/,
registra no historico.md e agenda esse no Buffer.

| arquivo | título | formato | palavra do comentário | texto do post |
| --- | --- | --- | --- | --- |

## Textos dos vídeos de 25/12 (os arquivos 3D entram aqui quando o render terminar)
Se o arquivo .mp4 do horário não estiver nesta pasta, NÃO use nada em 2D: os episódios 3D já estão escritos em episodios/3d-2512-12 e episodios/3d-2512-18; é só renderizar (motor3d/README.md) e postar.

### 2512-12 (12h: só TikTok e Instagram) — A luz da varanda — escolha LIGO ou RESPEITO — voz CapCut acelerada 15%
Título TikTok: Nesta cidade, a luz da varanda só apaga quando o último filho chega…
Texto do post:
Nesta cidade, a luz da varanda só apaga quando o último filho chega em casa… e a da minha vó tá acesa há oito anos. 💡
Você ligava pra ele ou respeitava o silêncio? Escreve LIGO ou RESPEITO 👇
Manda pra quem mora longe e tem alguém esperando com a luz acesa.
#nestacidade #historias #animacao #familia #natal

### 2512-18 (18h: TikTok, Instagram e YouTube) — A última vez no colo — escolha USO ou GUARDO — voz CapCut acelerada 15%
Título TikTok: Nesta cidade, todo pai tem um número no braço…
Título YouTube: Nesta cidade, todo pai tem um número no braço… e o do meu era 1 #shorts
Texto do post:
Nesta cidade, todo pai tem um número no braço: quantas vezes ainda vai carregar o filho no colo… e o do meu pai chegou no um. 💛
Você usava logo a última vez ou guardava? Escreve USO ou GUARDO 👇
Manda pra quem já te carregou no colo.
#nestacidade #historias #animacao #familia #pai

## Textos de 26 e 27/12 (modelo novo: só a história, sem pedir nada no vídeo) JÁ AGENDADOS NO BUFFER em 25/12: não agende de novo.
### 2612-12 (12h: só TikTok e Instagram) — A chave que não abria nada, parte 1 — voz do Pietro (um narrador, velocidade original)
Título TikTok: Nesta cidade, cai uma chave do céu quando você faz dez anos (parte 1)
Texto do post:
Nesta cidade, quando você faz dez anos, cai uma chave do céu. E a do Pipo não abria nada… porque ela não era de abrir. 🗝️
Parte 1. A parte 2 sai amanhã, ao meio-dia.
#nestacidade #historias #animacao #misterio #terror

### 2612-18 (18h: TikTok, Instagram e YouTube) — O empurrador do sol — voz do Pietro
Título TikTok: Nesta cidade, o sol não nasce sozinho
Título YouTube: Nesta cidade, o sol não nasce sozinho. Alguém tem que empurrar #shorts
Texto do post:
Nesta cidade, o sol não nasce sozinho: alguém tem que empurrar. E escolheram justo o mais fraco da cidade. ☀️
#nestacidade #historias #animacao #fantasia #sol

### 2712-12 (12h: só TikTok e Instagram) — A chave que não abria nada, parte 2 (final) — voz do Pietro
Título TikTok: Nesta cidade, a minha chave tranca o monstro (parte 2, final)
Texto do post:
Nesta cidade, a chave do Pipo tranca o monstro que mora embaixo da cidade. Só que o pai dele tá do lado de dentro. 🗝️
Parte 2, final.
#nestacidade #historias #animacao #misterio #terror
