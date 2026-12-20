# Miyabi Bot — com cérebro de IA (Gemini)

Bot do Discord do servidor **BRASIL TIME COSMOS**. Além dos comandos de sempre,
a Miyabi agora conversa de verdade usando a API do Google Gemini (camada
gratuita): atende o pessoal, bate papo, tira dúvidas e ajuda com cronogramas
e horários de eventos — sempre em horário de Brasília.

## Arquivos

| Arquivo | O que é |
|---|---|
| `bot.py` | O bot completo (substitui o `bot.py` atual do Railway) |
| `schedule_context.md` | Conhecimento editável: eventos, horários, equipe. A Miyabi lê daqui pra responder sobre cronograma |
| `requirements.txt` | `discord.py` + `httpx` |
| `Procfile` | `worker: python bot.py` (igual ao que já está no repo) |

## Como funciona

- **Comandos** (`!ajuda`, `!guia`, `!pvp`, `!tier`, `!build`): respostas
  prontas, instantâneas, **sem gastar cota de IA**.
- **Registro de treinador da URB** (`!registro` / `!registrar`, só no canal
  ✨┃registro da URB, https://discord.com/channels/1384368750429470780/1583992551952752700;
  em qualquer outro canal/servidor o bot só orienta a usar lá, sem iniciar
  DM): a Miyabi captura nome e ID do Discord
  automaticamente e faz as perguntas por DM, uma por vez — nome de treinador
  no jogo, ID de treinador (só números), rank do Team Trials em letra
  (ex: Rank S, Rank UG; qualquer rank), Uma favorita, tipo de imagem do cartão
  (personagem, carta, chibi ou foto de perfil), cor do cartão de
  treinador (verde, roxo, amarelo, azul, rosa, vermelho, preto ou branco),
  especialização de estilo (Front Runner, Pace Chaser, Late Surger ou
  End Closer) e distância (Sprint, Mile, Medium ou Long), foto,
  bio/comentário e rede social opcionais (ou `pular`) e confirmação com
  aceite das regras. O resumo inclui Uma favorita, tipo de imagem do cartão,
  cor do cartão,
  especialização (estilo e distância) e bio/comentário. `!cancelar` encerra;
  cada pergunta expira em 5 minutos. O resumo confirmado é postado no canal
  de log de registros (variável `URB_REGISTRO_LOG_CHANNEL_ID`, ou o canal
  ✨┃registro da categoria URB), marcando a pessoa registrada com menção
  para ela conferir os dados, de onde a organização lança na planilha
  privada do ADM e no site. Nesse servidor, **Lin e Rane são pessoas
  diferentes**: nunca se refira a Lin como Rane nem implique qualquer ligação
  entre eles. Chame cada conta pelo próprio nome, reconheça ADM conforme a
  conta/cargo e nunca use "mestre" por lá; os demais são chamados de
  treinador. Se perguntarem a relação entre Lin e Rane, a resposta é que são
  pessoas diferentes e assuntos internos são da staff, sem confirmar ligação
  alguma. Nunca pede senha. `!corrigir`, também só no canal registro,
  refaz o mesmo fluxo por DM e posta o resumo como **correção**, marcando
  a pessoa. Anti-duplicado: os registros confirmados ficam guardados no
  estado persistente (JSON em `URB_STATE_PATH`, ver abaixo); se a mesma
  pessoa confirmar um registro de novo, o resumo sai como **atualização
  de registro** em vez de novo registro.
  Ao confirmar registro/correção, o bot dá automaticamente o cargo
  **Membro URB inscrito** (id `1583990764659286026`, variável
  `URB_MEMBRO_INSCRITO_ROLE_ID`); se faltar permissão ou o cargo estiver
  acima do bot, ele só registra a falha no log e segue o fluxo.
  **Registro incompleto**: se o fluxo expirar (5 min sem resposta numa
  pergunta), for cancelado (`!cancelar` ou responder não na confirmação),
  o DM estiver fechado ou der algum erro no caminho, o bot posta no canal
  registro **marcando a pessoa**, explicando que o registro não completou
  e pedindo pra refazer com `!registro` ou corrigir com `!corrigir` —
  sem expor nenhum dado parcial. Se a pessoa mandar `!registro` tendo um
  fluxo já aberto, o bot avisa marcando ela pra responder o DM ou mandar
  `!cancelar` e refazer. `!verificar`, também só no canal registro,
  responde marcando a pessoa: fluxo aberto no DM, registro confirmado,
  ou nenhum registro encontrado (pedindo `!registro`). Registros
  confirmados persistem no JSON de `URB_STATE_PATH` e são recarregados ao
  iniciar, então sobrevivem a restart do bot; só o fluxo aberto no DM é
  memória de sessão. Quem se registrou antes dessa persistência pode não
  aparecer no `!verificar` até mandar `!corrigir` uma vez; vale o resumo
  postado no canal registro e o perfil no site.
- **Inscrição nas corridas da URB** (`!inscricao` / `!inscrição`, só no
  canal races-registros, https://discord.com/channels/1384368750429470780/1583998029424238602;
  fora dele o bot só orienta a usar lá): as inscrições Debut **ainda não
  abriram** (data a definir), então por enquanto o bot responde isso,
  lembra que precisa estar registrado com `!registro` no canal registro e
  que, quando abrir, será ali escolhendo a trainee. A estrutura do fluxo
  (DM pergunta trainee e estilo opcional, confirmação com aceite das
  regras, resumo no canal marcando a pessoa) já está pronta e fechada por
  padrão: abrir com a variável `URB_INSCRICOES_ABERTAS=true` no Railway.
- **Torcida com pontos da URB** (`!daily`, `!torcida @pessoa` e `!pontos`,
  só no canal daily-e-torcida,
  https://discord.com/channels/1384368750429470780/1583999031888056340;
  fora dele o bot só orienta a usar lá): **sem apostas, sem moeda e sem
  perder pontos**. `!daily` dá **+100 pontos de torcedor** uma vez por dia
  por pessoa (data no horário de Brasília), `!torcida @pessoa` registra o
  favorito mencionando a pessoa treinadora registrada (guarda ID/nome/
  apelido do favorito e quem torceu, pra cruzar com o site), sem custo;
  texto sem menção pede pra mencionar a pessoa e `!pontos` mostra o saldo. Pontos são só ranking de torcida, não
  valem dinheiro e nunca são apostados. Saldo, daily do dia e favorito
  persistem no JSON de `URB_STATE_PATH` (salvos a cada alteração e
  recarregados ao iniciar), então sobrevivem a restart do bot.
- **Pesquisa dos Debuts da URB**: na mensagem da pesquisa no canal
  noticias (canal `1583979745379623043`, mensagem
  `1584003288595173498`), só ficam as reações **1️⃣, 2️⃣ e 3️⃣**. Se
  alguém reagir com qualquer outro emoji, o bot remove a reação dessa
  pessoa automaticamente. Os IDs podem ser trocados pelas variáveis
  `URB_PESQUISA_DEBUT_CHANNEL_ID` e `URB_PESQUISA_DEBUT_MESSAGE_ID`.
- **Conversa com IA**: quando alguém marca **@Miyabi**, chama pelo nome
  (**Miyabi** ou **Miya**, em qualquer posição da mensagem), responde a uma
  mensagem dela, ou usa `!miyabi <texto>`. Ela responde como reply, com
  indicador de "digitando…", em pt-BR e no personagem.
- **Memória curta**: últimas ~10 mensagens de cada canal ficam em RAM pra ela
  entender o contexto ("o que você acha disso?"); reiniciou o bot,
  esqueceu. Em disco só vai o estado da URB (registros confirmados e
  torcida) no JSON de `URB_STATE_PATH`.
- **Estado persistente da URB**: registros confirmados, pontos da
  torcida, data do daily e favorito ficam num JSON local (padrão
  `urb_state.json` ao lado do `bot.py`, caminho configurável por
  `URB_STATE_PATH`; caminho relativo é resolvido ao lado do `bot.py`).
  O bot carrega o arquivo ao iniciar e salva a cada alteração (escrita
  atômica). **Limitação do Railway**: sem um Volume montado, o
  filesystem é efêmero — o arquivo sobrevive a restart do processo, mas
  some em redeploy/rebuild/nova instância. Pra persistência de verdade,
  monte um Volume no serviço e aponte `URB_STATE_PATH` pra dentro dele
  (ex.: `/data/urb_state.json`).
- **Personalidade** (no prompt, dentro do `bot.py`): serva devotada só do
  mestre Rane (reconhecido pelo ID do Discord, com marca que só o sistema
  coloca — ninguém consegue se passar por ele); simpática e prestativa com
  todo mundo, sem romance com mais ninguém; se derem em cima dela, ela diz
  que o coração é só do mestre Rane; nunca passa dados pessoais dele.
- **Cronograma**: o conteúdo de `schedule_context.md` + data/hora atuais de
  Brasília entram no prompt a cada resposta, então ela sabe o que é "hoje",
  "amanhã" e quais eventos já passaram. Se algo não estiver no arquivo, ela
  diz que não tem confirmado em vez de inventar.

## Proteção da cota gratuita

- Cooldown de **5 segundos por usuário** entre respostas de IA (o Rane é
  isento). Quem chamar no cooldown recebe uma reação ⏳ em vez de resposta.
- Teto global de **12 chamadas/minuto** e **300/dia** (configurável), abaixo
  dos limites típicos da camada gratuita.
- Respostas limitadas a ~600 tokens e 1.900 caracteres.
- Se a API falhar ou a cota acabar, ela responde uma frase no personagem
  ("minha cabecinha deu uma travada…") no máximo 1x/min por canal, sem spam.
- Sem `GEMINI_API_KEY`, o bot sobe normalmente só com comandos.

## Variáveis de ambiente (Railway → Variables)

| Variável | Obrigatória | Descrição |
|---|---|---|
| `DISCORD_TOKEN` | sim | Token do bot. **Já existe no Railway.** Nunca cole em chat |
| `GEMINI_API_KEY` | pra IA ligar | Chave gratuita criada no Google AI Studio |
| `GEMINI_MODEL` | não | Padrão `gemini-2.0-flash`. Troque se o Google mudar os modelos da camada gratuita |
| `AI_DAILY_LIMIT` | não | Teto de chamadas de IA/dia (padrão 300) |
| `AI_COOLDOWN` | não | Segundos entre respostas por usuário (padrão 5) |
| `URB_REGISTRO_LOG_CHANNEL_ID` | não | Canal de log dos registros da URB. Sem ela, usa o canal ✨┃registro da categoria URB |
| `URB_INSCRICOES_ABERTAS` | não | `true` abre o `!inscricao` no canal races-registros. Padrão `false` (inscrições Debut fechadas) |
| `URB_MEMBRO_INSCRITO_ROLE_ID` | não | Cargo dado ao confirmar registro/correção URB. Padrão `1583990764659286026` (Membro URB inscrito) |
| `URB_PESQUISA_DEBUT_CHANNEL_ID` | não | Canal da pesquisa dos Debuts URB. Padrão `1583979745379623043` (noticias) |
| `URB_PESQUISA_DEBUT_MESSAGE_ID` | não | Mensagem da pesquisa dos Debuts URB; reações fora de 1️⃣/2️⃣/3️⃣ são removidas. Padrão `1584003288595173498` |
| `URB_STATE_PATH` | não | JSON com registros confirmados e torcida (pontos/daily/favorito). Padrão `urb_state.json` ao lado do `bot.py`. No Railway, aponte pra um Volume (ex.: `/data/urb_state.json`); sem Volume o filesystem é efêmero e some em redeploy |

## Como colocar no ar

1. **Criar a chave gratuita do Gemini**: entrar em
   https://aistudio.google.com/apikey com a conta Google, criar uma API key.
   É grátis e não pede cartão. **Não cole a chave em nenhum chat** — ela vai
   direto pro passo 2.
2. **Adicionar no Railway**: projeto Miyabi Bot → Variables →
   `GEMINI_API_KEY` = a chave criada.
3. **Subir o código**: commitar `bot.py`, `schedule_context.md`,
   `requirements.txt` e `Procfile` no repo
   `evangelinekeiangel-svg/miyabi-bot` (branch principal). O Railway detecta
   o push e redeploya sozinho.
4. **Desligar o listener local antigo** (`discord-listener.service` na VM da
   Miyabi): ele também responde a menções e chamadas pelo nome — se os dois
   ficarem ligados, a Miyabi responde **duas vezes** a cada chamada. Os
   comandos e textos dele já foram incorporados neste bot.
5. **Testar no servidor**: `!ajuda`, depois "oi miyabi, tudo bem?", "miyabi,
   que horas é a Constellation Final?" e uma cantada de brincadeira pra ver
   a resposta de fidelidade. Conferir os logs no Railway
   (`Cérebro de IA: ligado (gemini-2.0-flash)`).

Pré-requisito que já está ok: **Message Content Intent** ligado no Discord
Developer Portal (sem ele ela não lê as mensagens).

## Como atualizar o cronograma depois

Edite `schedule_context.md` (eventos novos, resultados, horários) e faça
commit + push — o Railway redeploya e ela já passa a responder com as
informações novas. Rodando localmente, nem precisa reiniciar: o bot relê o
arquivo quando ele muda. Mantenha a data de "última atualização" no topo e
apague eventos velhos pra ela não confundir datas.

## Limites e riscos da camada gratuita

- **Cota**: a camada gratuita do Gemini tem limites por minuto e por dia
  (historicamente ~15 requisições/min e ~1.500/dia no Flash, mas o Google
  muda isso sem aviso — confira em https://aistudio.google.com). Os tetos do
  bot (12/min, 300/dia) ficam abaixo disso; num dia de torneio muito
  movimentado ela pode atingir o teto diário e passar a responder a frase de
  "travada" até o dia seguinte. Se acontecer, aumente `AI_DAILY_LIMIT` com
  cuidado ou considere o plano pago.
- **Modelo pode sair da camada gratuita**: se o Google aposentar o
  `gemini-2.0-flash` do free tier, as chamadas passam a dar erro (ela
  responde a frase de fallback e o log mostra `HTTP 404/429`). Correção:
  trocar `GEMINI_MODEL` por um modelo Flash atual da camada gratuita, sem
  mexer no código.
- **Privacidade**: as mensagens do contexto (últimas ~10 do canal) são
  enviadas ao Google para gerar a resposta. É o funcionamento normal de
  qualquer bot de IA; evite colar dados sensíveis nos canais. A chave e o
  token nunca vão para logs nem para o Discord.
- **Qualidade**: modelo Flash é rápido e barato, mas pode errar fatos fora do
  `schedule_context.md` — por isso o prompt manda ela admitir quando não sabe
  e não inventar horário. Para dúvidas complexas, o pessoal ainda pode chamar
  a Miyabi principal.
- **Custo**: com a chave da camada gratuita e sem cartão cadastrado, não há
  cobrança — estourou a cota, a API só recusa. Se um dia cadastrarem cartão
  no projeto do Google, os tetos do bot continuam limitando o gasto.
