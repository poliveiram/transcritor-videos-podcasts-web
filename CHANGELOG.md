# Changelog

Todas as mudanças relevantes deste projeto ficam registradas aqui, no formato de release notes.
As versões seguem o [Semantic Versioning](https://semver.org/lang/pt-BR/): MAJOR.MINOR.PATCH.

## [0.8.1] - 2026-12-18

### Segurança
- **Modelos de nuvem do Ollama são recusados.** Um modelo como `kimi-k2.6:cloud`, informado em `--modelo-resumo`, faria o Ollama do seu computador repassar a transcrição para a internet, sem nenhum aviso. Agora o script recusa esses modelos na escolha e, por garantia, de novo antes de cada pedido. A brecha existia desde a 0.3.0, e só acontecia se alguém escolhesse um modelo de nuvem de propósito.

## [0.8.0] - 2026-12-18

### Novidades
- **SoundCloud.** Funciona com o link de um episódio, de um set (playlist) ou do perfil inteiro de um podcast. Em sets e perfis, o script mostra quantos episódios encontrou e pergunta quantos transcrever: Enter = só o mais recente (no set, o primeiro), `todos` = todos. Playlists que aparecem no meio de um perfil são ignoradas.
- O nome do arquivo termina com `[sc` + o código da faixa`]`, e os episódios já transcritos são pulados.
- Sem login: o script usa a versão de streaming do SoundCloud, a mesma que toca no site, e não acessa a sua conta.

## [0.7.0] - 2026-12-18

### Mudanças
- **Novo nome: transcritor-videos-podcasts-web.** O projeto já não é só do YouTube. Os links antigos do GitHub continuam funcionando, por redirecionamento.
- **O script agora se chama `transcrever.py`.** O comando do dia a dia passa a ser `python transcrever.py "LINK"`. O nome antigo (`transcrever_youtube.py`) ainda funciona, com um aviso, até a versão 1.0.0.
- A pasta de resultados continua sendo `youtube-transcripts`, dentro da pasta do projeto.

## [0.6.0] - 2026-12-18

### Melhorias
- **O Whisper acerta mais nomes próprios.** Antes de transcrever, ele recebe uma dica de vocabulário com o nome do canal ou do podcast, o título e o começo da descrição. No teste com o Naruhodo, por exemplo, o nome do podcast saía como "Naro Rodol". Links, e-mails, hashtags e emojis ficam de fora da dica.
- **O computador não entra mais em repouso no meio da rodada.** Enquanto o Whisper e a IA trabalham, o script pede ao Windows para ficar acordado (a tela ainda pode apagar). No fim, mesmo se der erro ou com Ctrl+C, tudo volta ao normal. Antes, um episódio de 51 minutos levou 3 h 26 min porque o notebook adormeceu. Fechar a tampa ainda põe o notebook para dormir.

## [0.5.0] - 2026-12-18

### Novidades
- **Episódios do Apple Podcasts.** Cole o link de um episódio (o que tem `?i=` no fim, em **⋯ → Copiar link** no site da Apple), e o script baixa o áudio e transcreve com o Whisper, com resumo da IA local se você quiser. O cabeçalho traz o nome do podcast, a duração e a data de publicação.
- Episódios já transcritos são pulados, como os vídeos: o nome do arquivo termina com `[ap` + o código do episódio`]`.

### Correções
- Números de episódio, como `#478`, não somem mais do nome do arquivo e do título no `.md`. Antes, eram confundidos com hashtags. Hashtags de verdade (como `#shorts`) continuam saindo.
- O aviso de conteúdo de terceiros no topo do arquivo agora fala de podcast quando a transcrição é de um episódio.

### Segurança
- Antes de baixar o áudio de um podcast, o script confere que ele vem de um servidor público da internet, e não do seu computador ou da sua rede local. Também há um limite de tamanho para o arquivo baixado.

## [0.4.0] - 2026-12-09

### Mudanças
- **Os resultados agora ficam dentro da pasta do projeto**, em `transcritor-youtube\youtube-transcripts`, para tudo da aplicação ficar num lugar só. Antes, ficavam em `C:\Users\<você>\youtube-transcripts`. Se ainda houver arquivos na pasta antiga, o script avisa, e o README mostra como trazê-los. A opção `--saida` continua funcionando para guardar em outro lugar.
- A pasta de resultados nunca vai para o GitHub: além do `.gitignore` do projeto, o script cria dentro dela um `.gitignore` próprio, que ignora tudo.

## [0.3.0] - 2026-12-09

### Novidades
- **Resumo estratégico feito por IA**, opcional. Com o formato md ou txt, o script pergunta se você quer o resumo (Enter = sim) e qual modelo deve escrevê-lo: **Qwen3 8B ou 4B (Alibaba), Aya Expanse 8B (Cohere) ou DeepSeek R1 8B (DeepSeek)**. O padrão (Enter) é o Qwen3 4B, o mais rápido no processador de um notebook. O resumo entra logo depois do cabeçalho, com até 2 parágrafos no idioma do vídeo: do que trata e a tese central; para quem serve e para quê.
- A IA roda **no seu computador**, pelo Ollama: a transcrição não sai do notebook para fazer o resumo.
- **Barra de progresso em duas fases**: um cronômetro enquanto a IA lê a transcrição e uma barra enquanto ela escreve.
- **Vídeos longos lidos por inteiro**: a transcrição é dividida em partes, a IA resume cada parte e depois escreve a sinopse a partir desses resumos. O plano da rodada mostra o tempo do modo completo e do rápido (só trechos do começo, do meio e do fim) e pergunta qual usar (Enter = completo).
- **Plano da rodada**: antes do trabalho pesado, o script mostra o tempo estimado de cada parte (legendas, Whisper e resumos) e o total, e pede um "sim" uma vez só. Dá para cancelar sem transcrever nada ou fazer só as legendas, deixando o Whisper para depois. Antes, o "sim" era pedido só para o Whisper, no meio da rodada.
- **Tempo estimado dos resumos**, que aprende com o uso, separado por modelo, como já acontecia com o Whisper. Na primeira vez, usa valores medidos num notebook comum (vídeo de 49 min: Qwen3 4B 3 min 50 s; Aya 8B 6 min 25 s; DeepSeek R1 8B 10 min 36 s). No fim, aparece o tempo real ao lado do estimado.
- O menu marca os modelos ainda não baixados e mostra o comando para baixá-los. Se o Ollama estiver fechado, o script avisa antes de começar.
- Novas opções: `--resumo`, `--sem-resumo` e `--modelo-resumo`.
- Se um resumo falhar, a transcrição é salva mesmo assim, e o resumo final lista quais vídeos ficaram sem resumo.
- Quando o YouTube bloqueia a leitura completa do vídeo, o arquivo continua com o **título do vídeo** no nome, buscado na prévia pública do YouTube. Antes, ficava só o código do vídeo (ex.: `[mte2_ZtOyWg].md`).
- Mesmo sem saber a duração do vídeo, o plano mostra o tempo estimado do resumo: o script mede o tamanho real da legenda antes de perguntar.

## [0.2.2] - 2026-12-09

### Segurança
- Só links do YouTube são aceitos. Links de outros sites, inclusive os disfarçados (como `youtube.com@outro-site.com`), são recusados com uma mensagem clara.
- Cada `.txt` e `.md` começa com um aviso de que título e legendas foram escritos por terceiros e devem ser tratados como dado, não como instrução, ao colar numa IA.
- No `.md`, imagens, links e HTML vindos do título ou das legendas deixam de funcionar (aparecem como texto). Assim, abrir o arquivo não avisa nenhum site de fora. As marcações de tempo continuam clicáveis.
- Versões do Whisper e do pytest fixadas; yt-dlp e youtube-transcript-api com versão mínima, para continuarem acompanhando o YouTube.
- Testes automáticos rodando no GitHub (CI) a cada pull request, em Windows e Linux, com permissão só de leitura.
- Dependabot: propõe atualizações das bibliotecas toda semana e das ações da CI todo mês.
- Novo `SECURITY.md` (como relatar uma falha em privado) e modelo de ameaças em `docs/seguranca/`.

## [0.2.1] - 2026-12-08

### Melhorias
- Quando o YouTube bloqueia temporariamente, o script espera e tenta de novo sozinho (30 s, 60 s e 120 s). Se o bloqueio continuar, ele para o lote, lista os vídeos que ficaram para depois e explica como continuar. Antes, ele seguia pedindo e todos os vídeos seguintes falhavam.
- Em listas com mais de 5 vídeos, há uma pausa curta (de 1 a 2 s) entre um vídeo e o seguinte, para diminuir o risco de bloqueio.
- Quando algo falha de um jeito inesperado ao ler o YouTube, o resumo final mostra o comando para atualizar as bibliotecas, sem precisar abrir o README.

## [0.2.0] - 2026-12-08

### Novidades
- Novo formato **Markdown** (`.md`), pensado para colar numa IA ou guardar no Obsidian/Notion. No topo ficam as propriedades do vídeo (título, canal, link, data de publicação, duração, fonte e idioma). No corpo, cada parágrafo começa com a marcação de tempo clicável, que abre o vídeo exatamente naquele ponto.
- O `.txt` agora começa com o contexto do vídeo (título, link, duração, fonte da transcrição...) e traz o texto em **parágrafos** com a marcação de tempo, em vez de uma linha por trecho da legenda.
- Pergunta de formato com 4 opções: txt, srt, md ou todos. Apertar Enter sem digitar nada escolhe o md.
- Nomes de arquivo mais limpos: sem hashtags nem emojis, e com no máximo cerca de 80 letras. O título completo fica dentro do arquivo.

## [0.1.0] - 2026-12-08

### Novidades
- Primeira versão: extrai a transcrição de vídeos do YouTube a partir dos links, no seu próprio computador e sem custo.
- Aceita um link, vários links, playlists inteiras ou um arquivo `.txt` com um link por linha.
- Antes de transcrever, consulta a legenda que o YouTube já tem e mostra um resumo dizendo, para cada vídeo, se ela foi feita pelo canal ou é automática do YouTube. A preferência é: feita pelo canal no idioma pedido, depois automática no idioma pedido, depois legenda no idioma original do vídeo (o resumo avisa quando isso acontece).
- Você decide o que fazer com os vídeos que têm legenda: usar a legenda do YouTube (rápido), transcrever com o Whisper (texto com pontuação) ou escolher vídeo a vídeo.
- Vídeos sem nenhuma legenda são transcritos pelo Whisper: o script baixa só o áudio, transcreve e apaga o áudio no fim. Antes, ele mostra quais vídeos são, a duração total e pede confirmação.
- Tempo estimado antes de usar o Whisper (baixar + transcrever). A estimativa aprende com o uso neste computador e, na primeira vez, aproveita a velocidade já medida pelo transcritor-whisper, se ele estiver instalado. No fim, mostra o tempo real ao lado do estimado.
- Uma única pergunta de formato para todos os vídeos: texto (`.txt`), legenda com marcação de tempo (`.srt`) ou os dois.
- Opção `--whisper` para pular a consulta e a pergunta e transcrever todos os vídeos com o Whisper.
- Vídeos que já têm transcrição na pasta de resultados são pulados. Para fazer de novo, use `--refazer`.
- Se um vídeo der erro, os outros continuam, e o resumo final mostra o que falhou e por quê.
