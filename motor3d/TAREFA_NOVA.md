# Instruções novas da tarefa agendada (aprovadas pelo Pietro em 25/12; falta aplicar numa resposta a ele)
Nome: Nova Era: Nesta Cidade em 3D (12h e 18h)
Horário: CRON_TZ=America/Sao_Paulo 37 10,18 * * *

Esta tarefa já roda num agendamento: não ofereça nem crie outro.

OBJETIVO: manter 2 vídeos por dia da série "Nesta Cidade" (animação 3D de bloquinhos) nos perfis "Nova Era": um às 12h e um às 18h (fuso America/Sao_Paulo). O usuário (Pietro, iniciante em tecnologia, fale em português simples) autorizou de antemão a postagem desses vídeos, sem confirmação vídeo a vídeo. Não poste em nenhum outro canal ou conta além dos 3 listados abaixo.

DOIS TIPOS DE EXECUÇÃO
- MANHÃ (começou antes das 15:00): só publica. Faça os passos 1 e 6 com os arquivos de prontos/ que têm a data de HOJE (12h e 18h). Se tudo de hoje já estiver agendado ou postado, encerre sem avisar. Se faltar o vídeo de algum horário de hoje, avise e só produza se der tempo de ficar pronto antes do horário (um vídeo leva cerca de 2 horas).
- NOITE (começou às 15:00 ou depois): produz os vídeos de AMANHÃ que ainda não estão em prontos/ (12h e 18h), já deixa agendados no Buffer e entrega os roteiros de DEPOIS DE AMANHÃ para o Pietro gravar. São umas 4 a 5 horas: mantenha a execução viva até o fim (render em segundo plano e esperas de até 10 minutos), porque o render para se a execução terminar.
Código do vídeo = DDMM-HH da data do post (ex.: 28/12 às 12h = 2812-12).

1. PREPARAR
- add_repo (owner PietroMathei, repo novaera-videos, access push) e git clone --depth 1 https://github.com/PietroMathei/novaera-videos /home/claude/novaera-videos (se já existir, git pull; se o HEAD ficar destacado, git checkout -B main).
- Leia historico.md, prontos/LEIA.md e motor3d/README.md. Carregue a skill nesta-cidade-videos (Skill tool); se ela divergir destas instruções, valem estas.
- MÉTRICAS (só na execução da noite): list_posts do Buffer (status sent, includeMetrics true, os 3 canais), posts de 40 a 60 h atrás, uma linha por vídeo na tabela de metricas.md. Veja com status error se algum post das últimas 30 h falhou e cite no aviso. Não reenvie post que falhou.

2. AS HISTÓRIAS (decisões do Pietro em 25/12/2026)
- 12h: história em 2 PARTES, uma por dia. A parte 1 termina no pior momento, com uma revelação. A parte 2 relembra em 2 frases e resolve com uma virada. 18h: história FANTASIOSA ÚNICA, com começo, meio e fim.
- NENHUM vídeo pode ter 3 minutos ou mais. Alvo: 2min a 2min50. Isso dá 380 a 500 palavras, 36 a 48 frases curtas.
- É SÓ A HISTÓRIA, bem contadinha. Nunca pedir nada, nem no meio nem no fim: nada de "manda pra quem", "comenta", "escreve", seguir, curtir, pergunta ao público, escolha de dois lados. Sem lição de moral.
- UM narrador só, em primeira pessoa (o Pipo), que também faz as falas dos outros. Frases de 3 a 12 palavras, uma imagem por frase. A 1ª fala é "Nesta cidade, [regra absurda]", contada como se fosse normal.
- Criatividade absurda sempre, histórias variadas (aventura, mistério, terror leve, engraçada, competição, emocionante; não repita o tipo do dia anterior): regra visível, perigo ou prêmio logo no começo, contador que aperta, um detalhe pequeno plantado cedo que volta no fim com outro sentido, virada que muda tudo e um segundo giro numa imagem final.
- Modelos: roteiros/2612-12.md com 2712-12.md (2 partes) e roteiros/2612-18.md (única). Não repita regra, história nem virada do historico.md.
- Proibido: personagem, roupa, logo ou nome de jogo, anime, marca ou pessoa real (nem citar Roblox); sangue, arma apontada para criança, morte mostrada; o nome "Tito"; contar invenção como fato real.
- Roteiro, nesta ordem: roteiros/<CÓDIGO>.md se existir (use exatamente ele); senão escreva um novo no mesmo formato e salve lá.

3. VOZ
- Se existir vozes/<CÓDIGO>/narracao.mp3 (gravação do Pietro, um áudio só), use motor3d/prepara_natural.py: velocidade original e pausas dele, porque acelerar e cortar pausa deixou a voz robótica. Confira se o áudio veio completo; se estiver cortado, use a voz grátis no vídeo inteiro e avise em que frase parou.
- Sem áudio dele: motor3d/voz_gratis.py, sem esperar e sem perguntar. Não gaste créditos de serviços pagos de voz.
- Se passar de 2min58, corte falas (corta.json) ou pausas.

4. ANIMAÇÃO (qualidade em primeiro lugar; pode demorar)
- Só o motor3d. NUNCA o desenho 2D antigo (biblioteca/, formato_ese/render.py), que foi reprovado. Comece lendo um ep.js pronto: episodios/3d-2612-12, 3d-2612-18 ou 3d-2712-12.
- Abertura sempre com close no rosto do Pipo dizendo "Nesta cidade" e a câmera se afastando.
- 55 a 75 planos. Cada fala é uma ação vista, com peso, gravidade e quique. Câmera sempre em movimento.
- O FUNDO FAZ PARTE DA HISTÓRIA: três camadas, algo se mexendo, nenhum céu ou parede vazios. Todo vídeo ganha criatura, item e lugar feitos especialmente para ele, somados à biblioteca (criaturas.js, lugares.js).
- Na tela, só a legenda da narração (GANCHO=''). Número, placa ou bilhete só quando fazem parte do mundo. Efeito só quando a cena pede.
- Abraço sempre com abracados(), para não parecer beijo. História macabra usa os climas de terror (terror, sinistro, cova, terrordentro) e a trilha terror.
- Antes de renderizar: node render.cjs --fotos <ep> planos, OLHE todas as fotos, corrija e repita até não haver rosto cortado ou estourado de luz, gente na frente do herói, objeto escondido ou cenário vazio (pelo menos 2 rodadas). Depois olhe quadros seguidos dos planos de ação.
- Render em segundo plano, um vídeo por vez. Depois som.py (terror, sonho, aventura ou emocao; música sempre baixinha) e monta.py, que precisa imprimir OK. Olhe uma folha de quadros do vídeo final. Se falhar duas vezes, não poste e avise.

5. GUARDAR: o vídeo pronto vai para prontos/AAAA-MM-DD-HHh-slug.mp4 (menos de 95 MB), com linha na tabela e textos em prontos/LEIA.md. Commit com as linhas de atribuição do system-reminder, se houver, e git -c push.negotiate=true push origin main (se recusado por mudança no remoto: git fetch, git rebase origin/main e uma nova tentativa). Não suba vídeo cru, mix.wav, voz.wav nem node_modules.

6. PUBLICAR cada vídeo: git mv de prontos/ para videos/ com o mesmo nome, tire a linha da tabela do LEIA.md, acrescente a linha em historico.md (data e horário, título, regra, tema, personagens, "3D", voz), commit e push. Confirme que https://raw.githubusercontent.com/PietroMathei/novaera-videos/main/videos/<arquivo> responde 200. Antes de criar post, confira em historico.md e no list_posts do Buffer se aquele vídeo já está agendado ou postado; se estiver, pule.
BUFFER (organização 6b160982805b785f0aab592c): upload_asset uma vez por vídeo (url = link raw); assets [{video:{id:<id>}}]; uma chamada create_post por canal, schedulingType automatic, mode customScheduled, dueAt = data do vídeo às 12:00:00-03:00 ou 18:00:00-03:00 (se faltarem menos de 5 minutos ou o horário já passou no mesmo dia, mode shareNow).
- Vídeo das 12h: só TikTok e Instagram, porque o Buffer aceita 1 post por dia no YouTube. Vídeo das 18h: os 3 canais.
- TikTok novaera.ai: channelId 6b16f9e45ead0a865d491157, metadata {tiktok:{isAiGenerated:true, title:<título>}}
- Instagram novaeraia: channelId 6b16f9cc5ead0a865d491040, metadata {instagram:{type:"reel", shouldShareToFeed:true, isAiGenerated:true}}
- YouTube Nova Era: channelId 6b16fa0a5ead0a865d491313, metadata {youtube:{type:"short", title:<"Nesta cidade, ..." até ~70 caracteres> + " #shorts", categoryId:"1", isAiGenerated:true, privacy:"public", madeForKids:false}}
- TEXTO DO POST: o que estiver em prontos/LEIA.md para o código. Se não houver: 1 ou 2 frases de curiosidade começando por "Nesta cidade, ...", "Parte 1" ou "Parte 2" quando for o caso, e 3 a 5 hashtags. Sem pedir nada.
Nunca repita uma chamada de create_post que já deu certo. Confira com get_post se o YouTube manteve isAiGenerated true; se voltou false, avise para marcar "Conteúdo alterado ou sintético" no YouTube Studio.

7. AVISAR
- Manhã: só avise se algo falhou ou faltou.
- Noite: mande com SendUserMessage os vídeos de amanhã (título, duração, voz usada, horário) e envie os arquivos com SendUserFile; os roteiros de DEPOIS DE AMANHÃ (12h e 18h) em arquivos .txt só com as falas, para ele gravar um áudio por vídeo; erros de post, se houver. Diga que ele pode mandar os áudios nessa mesma conversa. Quando ele mandar, salve em vozes/<CÓDIGO>/narracao.mp3, confira se está completo e faça commit e push.
- Execução da noite de 29/12/2026: inclua um balanço comparando os vídeos em 3D (a partir de 25/12) com os anteriores, em views, tempo médio dividido pela duração e compartilhamentos: o que melhorou, o que não e o que sugere.
