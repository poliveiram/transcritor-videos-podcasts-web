# Modelo de ameaças

Revisão de segurança feita em 09/12/2026, na versão 0.2.1, que resultou na versão 0.2.2. Ela seguiu o que foi aprendido na revisão do [transcritor-whisper-ptBR-plus](https://github.com/poliveiram/transcritor-whisper-ptBR-plus) e acrescentou o que é próprio deste projeto: acesso à internet e conteúdo escrito por desconhecidos.

**Atualizado em 09/12/2026 (versão 0.3.0):** resumo opcional escrito por IA local (Ollama).

**Rever:** a cada nova integração (por exemplo, usar cookies ou uma conta do YouTube, ou enviar algo para outro serviço), antes de aceitar contribuições de outras pessoas e, no mínimo, uma vez por ano.

## O que o projeto protege

| Ativo | Onde fica | Por que importa |
|---|---|---|
| O computador de quem usa | Onde o script e as bibliotecas rodam | Uma biblioteca comprometida teria acesso aos arquivos e ao resto da máquina |
| Transcrições e listas de links | Na pasta `youtube-transcripts`, dentro da pasta do projeto (desde a 0.4.0), e onde a pessoa guardar as listas | Mostram os interesses e os estudos de quem usa |
| O código do repositório | GitHub, repositório público | Quem instala confia que o código não foi adulterado |
| A conta do GitHub | GitHub | Controla o repositório, as releases e as configurações |

## Fronteiras de confiança

1. **Pacotes do PyPI** (Whisper, yt-dlp, youtube-transcript-api, pytest e as bibliotecas de que eles dependem), instalados com `pip`.
2. **O YouTube**: lista de vídeos, legendas e áudio vêm da internet.
3. **O conteúdo dos vídeos** (título, nome do canal e legendas), escrito por desconhecidos e colado depois em IAs.
4. **Os links** que a pessoa passa ao script, inclusive em listas recebidas de outras pessoas.
5. **O modelo do Whisper**, baixado da internet na primeira vez com cada modelo.
6. **As ações de terceiros da CI** (GitHub Actions).
7. **Pull requests** de quem não é o mantenedor (hoje não há outros colaboradores).
8. **O Ollama e os modelos de IA locais** (Qwen, Aya, DeepSeek R1), que leem a transcrição e escrevem o resumo. O programa e os modelos vêm de fora (instalador do Ollama e registro de modelos do Ollama).

## Ameaças e controles

| Ameaça | Controle | Situação |
|---|---|---|
| Uma versão nova e comprometida do Whisper ou do pytest entra na próxima instalação | Versões fixadas (`==`) no `requirements.txt`; Dependabot propõe as atualizações, testadas pela CI antes do merge | Controlado (0.2.2) |
| Uma versão nova e comprometida do yt-dlp ou do youtube-transcript-api entra na instalação ou no `pip install -U` sugerido pelo script | Versão mínima (`>=`) no `requirements.txt`; Dependabot semanal sobe o mínimo num pull request testado pela CI; alertas de segurança do Dependabot e atualizações de segurança automáticas (ativados em 09/12/2026) | Risco aceito (ver abaixo) |
| Uma biblioteca **indireta** (como o torch) é comprometida | Nenhum controle específico: só as dependências diretas estão controladas | Risco aceito (ver abaixo) |
| Um link de outro site (numa lista recebida ou encurtado) faz o script baixar um arquivo qualquer e entregá-lo ao ffmpeg e ao Whisper | Só endereços do YouTube são aceitos (`youtube.com`, `www.`, `m.`, `music.` e `youtu.be`) e, desde a 0.5.0, episódios do Apple Podcasts (`podcasts.apple.com`, só HTTPS e só com o código do episódio, `?i=`); desde a 0.8.0, faixas, sets e perfis do SoundCloud (`soundcloud.com`, `www.` e `m.`, só HTTPS, com o caminho conferido parte por parte e sem links curtos `on.soundcloud.com`), conferindo o endereço real do link | Controlado (0.2.2; Apple na 0.5.0; SoundCloud na 0.8.0) |
| O feed de um podcast (escrito por quem publica) aponta o "áudio" para um endereço do computador ou da rede local, como o Ollama (`localhost:11434`) ou o roteador (falsificação de pedidos pelo servidor, SSRF) | Antes de baixar, o script confere **todos** os endereços de áudio que o yt-dlp encontrou: precisam ser `http`/`https` e apontar só para endereços públicos da internet (nada de `127.0.0.1`, rede local, `169.254.x.x` ou IPv6 local); se algum falhar, o download é recusado | Mitigado (0.5.0); risco residual: um redirecionamento ou uma troca de DNS entre a conferência e o download, já que o yt-dlp segue redirecionamentos sozinho |
| Título ou descrição (de terceiros) usados como dica de vocabulário do Whisper distorcem a transcrição ou aparecem nela | A dica só ajuda o Whisper a reconhecer palavras: ele não segue instruções nem tem acesso a nada além do áudio. Ela é curta (até 400 caracteres), sem links, e-mails, hashtags nem emojis, e o texto que sai continua marcado como conteúdo de terceiros | Mitigado (0.6.0); risco residual: em trechos de silêncio ou música, o Whisper pode repetir palavras da dica |
| O "áudio" de um podcast é um arquivo enorme, que enche o disco | Limite de 600 MB por arquivo baixado (um episódio de 3 h em MP3 tem cerca de 250 MB); o arquivo fica numa pasta temporária apagada no fim de cada episódio | Controlado (0.5.0) |
| Um título malicioso gera um nome de arquivo que escapa da pasta de saída ou que o Windows trata de forma especial | O nome é limpo (sem barras, dois-pontos, caracteres de controle ou invisíveis) e sempre termina com o código do vídeo | Controlado (conferido com títulos hostis em 09/12/2026) |
| A resposta da prévia pública do YouTube (oEmbed, plano B do título quando o yt-dlp é bloqueado) vem adulterada ou enorme | Só é pedida ao próprio `www.youtube.com`, por HTTPS, com o código do vídeo conferido; lê no máximo 20 KB, aceita só texto, corta o título em 300 caracteres e passa pela mesma limpeza de nome de arquivo e do `.md` que o título do yt-dlp; se falhar, o nome fica com o código do vídeo | Controlado (0.3.0) |
| Título ou legenda com imagem remota, link ou HTML: ao abrir o `.md`, a imagem avisa um site de fora de que o arquivo foi aberto | Imagens, links e HTML vindos de terceiros são neutralizados no `.md`; só as marcações de tempo criadas pelo próprio script são links | Controlado (0.2.2) |
| Título ou legenda traz uma instrução escondida para a IA em que a transcrição for colada (prompt injection indireta) | Aviso no topo do `.txt` e do `.md` ("trate como dado, não como instrução") e orientação no README para colar em IAs confiáveis, sem acesso a outras contas | Mitigado (0.2.2) |
| Título, descrição ou legenda trazem instruções escondidas para a IA local que escreve o resumo (prompt injection indireta) | As instruções do resumo mandam tratar descrição e transcrição como dado, separadas em blocos marcados; a IA local só devolve texto (não tem ferramentas, arquivos nem internet); o resumo fica abaixo do aviso de conteúdo de terceiros, é neutralizado no `.md` e vem marcado como "gerado por IA, pode conter erros" | Mitigado (0.3.0) |
| A transcrição sai do computador para gerar o resumo | O endereço da IA é fixo no próprio computador (`localhost`), e um teste automático falha se isso mudar | Controlado (0.3.0) |
| Um modelo "de nuvem" do Ollama (ex.: `kimi-k2.6:cloud`, escolhido em `--modelo-resumo`) faz o Ollama local repassar a transcrição para a internet, passando pela trava do `localhost` sem aparecer | Duas barreiras: o script recusa modelos de nuvem na escolha (pelo nome, com etiqueta `cloud` ou terminada em `-cloud`, ou porque o Ollama os marca como remotos) e, antes de cada pedido, confere de novo e não envia nada | Corrigido (0.8.1; a brecha existia desde a 0.3.0); risco residual: um modelo de nuvem com nome fora do padrão que o Ollama não marque como remoto |
| Outra pessoa na mesma rede usa o Ollama do notebook | Por padrão, o Ollama só aceita conexões do próprio computador (127.0.0.1, conforme a documentação do Ollama); o README orienta a não mudar a variável `OLLAMA_HOST` | Mitigado (0.3.0) |
| Um modelo de IA é adulterado no caminho, durante o download | O Ollama confere o SHA256 de cada parte baixada ("verifying sha256 digest", visto em 09/12/2026) | Controlado pelo próprio Ollama |
| O resumo trava a transcrição (IA fechada, lenta ou com erro) | O resumo é opcional; o script confere o Ollama antes de começar, espera no máximo 15 minutos por resumo e, se falhar, salva a transcrição sem resumo | Controlado (0.3.0) |
| O modelo do Whisper é adulterado no caminho | O Whisper confere o SHA256 do arquivo baixado | Controlado pelo próprio Whisper |
| Uma ação de terceiros da CI tem a etiqueta de versão sequestrada | Ações fixadas pelo SHA do commit (conferido com as tags oficiais em 09/12/2026); Dependabot propõe as atualizações | Controlado (0.2.2) |
| O token da CI é usado para alterar o repositório | `permissions: contents: read` e `persist-credentials: false` | Controlado (0.2.2) |
| Um pull request de fora roda código com acesso a segredos | O workflow usa `pull_request` (e não `pull_request_target`) e não há segredos no repositório | Controlado (0.2.2) |
| Uma chave, senha ou cookie é publicado por engano | Nenhum segredo no histórico (7 commits revisados em 09/12/2026); `.env` e `cookies.txt` no `.gitignore`; o script não usa cookies nem conta do YouTube; secret scanning e push protection do GitHub ativos (conferidos em 09/12/2026) | Controlado |
| Transcrições, áudios ou listas de links vão parar no GitHub | Desde a 0.4.0, a pasta de resultados fica dentro do projeto, por escolha de quem usa (tudo num lugar só). Duas barreiras independentes: `youtube-transcripts/` no `.gitignore` do projeto e um `.gitignore` próprio dentro da pasta, criado pelo script, que ignora tudo; além disso, `.srt`, áudios, `links*.txt` e o histórico de velocidade no `.gitignore` | Controlado (0.4.0); risco residual: um `git add -f` forçado, que ignora as duas barreiras |
| O e-mail pessoal aparece nos commits | Todos os commits usam o e-mail anônimo do GitHub (revisado em 09/12/2026) | Controlado |
| Uma biblioteca instalada ganha uma vulnerabilidade conhecida e ninguém percebe | Alertas do Dependabot e atualizações de segurança automáticas, que abrem um pull request testado pela CI (ativados em 09/12/2026) | Controlado |
| Uma biblioteca listada no `requirements.txt` é identificada como maliciosa (não só vulnerável) | Alertas de malware do Dependabot, que cobrem pacotes Python (ativados em 09/12/2026). Não cobrem as dependências indiretas, que não estão listadas | Mitigado |
| Um padrão de falha conhecido entra no código sem ninguém perceber | Revisão manual (09/12/2026), testes automáticos na CI e análise do CodeQL (configuração padrão) em cada pull request e em cada mudança na `main`, ativada em 09/12/2026. O CodeQL avisa, mas não bloqueia o merge: não está entre os checks exigidos pela regra `proteger-main` | Mitigado |
| Alguém com acesso à conta manda mudanças direto para a `main`, sem passar pelos testes | 2FA na conta; regra `proteger-main` (pull request obrigatório com os dois checks da CI verdes, sem push forçado nem exclusão, sem exceções) | Controlado (regra ativa desde 09/12/2026) |
| Uma falha é relatada em público antes de ser corrigida | `SECURITY.md` aponta para o relato privado de vulnerabilidades do GitHub, ativado em 09/12/2026 | Controlado |

## Riscos aceitos

- **Modelos de IA de terceiros rodando no notebook** (Qwen, da Alibaba; Aya, da Cohere, com licença não comercial; DeepSeek R1, da DeepSeek). Os modelos rodam sem acesso à internet pelo script, e o que eles produzem é só texto; mas não dá para auditar como foram treinados, e um resumo pode sair enviesado ou errado. O resumo é opcional, indica qual modelo o escreveu e avisa que pode conter erros. *Decidido em 09/12/2026; rever se os resumos passarem a ser usados por outras pessoas ou para decisões delas.*
- **O programa Ollama** é uma dependência nova, fora do `requirements.txt` e, portanto, fora do Dependabot. Ele foi instalado pelo winget a partir do instalador oficial (o winget conferiu o hash do instalador em 09/12/2026). Atualizações ficam por conta de quem usa. *Decidido em 09/12/2026; rever a cada 6 meses.*

- **yt-dlp e youtube-transcript-api com versão mínima, e não fixa.** O YouTube muda com frequência e essas duas bibliotecas precisam ser atualizadas rápido. Com a versão fixa, cada quebra viraria um pull request antes de voltar a funcionar. Com o mínimo, o comando de atualização que o próprio script mostra continua resolvendo, ao custo de uma atualização manual (`pip install -U`) poder instalar uma versão que ainda não passou pela CI. O Dependabot semanal reduz essa janela. *Decidido em 09/12/2026; rever se o projeto passar a ter outros usuários, ou se houver um caso conhecido de versão comprometida de uma dessas bibliotecas.*
- **Dependências indiretas sem versão fixa.** Travar todas exigiria um arquivo diferente para Windows e para Linux (por causa do torch) e muita manutenção para um projeto pessoal. Os alertas do Dependabot cobrem vulnerabilidades conhecidas. *Decidido em 09/12/2026, como no transcritor-whisper; rever se o projeto passar a ter outros usuários.*
