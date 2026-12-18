# Guia de bolso: transcritor de vídeos e podcasts

Consulta rápida para usar o transcritor no dia a dia. Para os detalhes, veja o [README](../README.md).
Vale para a versão **v0.8.1**.

> **Pasta do projeto:** nos comandos abaixo, ela aparece como `transcritor-videos-podcasts-web`. Se você instalou antes da v0.7.0, a pasta pode se chamar `transcritor-youtube`: troque o nome no `cd`. Computador: Windows, Terminal (PowerShell).

---

## 1. Abrir o transcritor (sempre que abrir um Terminal novo)

```
cd $HOME\transcritor-videos-podcasts-web
.\.venv\Scripts\Activate.ps1
```

✅ O começo da linha passa a mostrar `(.venv)`. Sem isso, o script não encontra as bibliotecas.

> Vai querer o resumo com IA? Abra antes o **Ollama** pelo menu Iniciar. Ele fica com um ícone perto do relógio.

---

## 2. Receitas prontas

Os links vão sempre **entre aspas**.

| Quero... | Comando |
|---|---|
| Um vídeo | `python transcrever.py "LINK"` |
| Vários vídeos ou playlists | `python transcrever.py "LINK1" "LINK2" "LINK_DA_PLAYLIST"` |
| Uma lista de links num arquivo (um por linha) | `python transcrever.py --arquivo "C:\caminho\links.txt"` |
| Legenda em inglês | acrescente `--idioma en` |
| Sem resumo e sem pergunta | acrescente `--sem-resumo` |
| Resumo sem a pergunta "quer resumo?" | acrescente `--resumo` |
| Escolher a IA do resumo direto | acrescente `--modelo-resumo qwen3:4b-instruct` |
| Ignorar a legenda e usar o Whisper | acrescente `--whisper` |
| Fazer de novo um vídeo já transcrito | acrescente `--refazer` |
| Salvar em outra pasta (ex.: Obsidian) | acrescente `--saida "C:\caminho\da\pasta"` |

Exemplo combinado:

```
python transcrever.py "LINK" --idioma en --sem-resumo
```

> **Playlist ou vídeo?** Um link `youtube.com/playlist?list=...` traz a playlist inteira. Um link `watch?v=...&list=...` traz **só aquele vídeo**.

> **Podcast do Apple Podcasts:** no site podcasts.apple.com, abra o episódio, use **⋯ → Copiar link** e passe o link normalmente. Ele precisa ter `?i=` no fim (é o episódio). O episódio vai direto para o Whisper, porque podcast não tem legenda.

> **SoundCloud:** funciona com o link de um episódio, de um set (`/sets/...`) ou do perfil inteiro. Em set e perfil, o script pergunta quantos episódios: Enter = só o mais recente (no set, o primeiro), `todos` = todos. Também vai direto para o Whisper.

---

## 3. As perguntas que o script faz (e o que o Enter escolhe)

| Pergunta | Opções | Enter = |
|---|---|---|
| Formato do resultado | `1` txt, `2` srt, `3` md, `4` todos | **md** |
| Quer um resumo com IA? (só txt e md) | `s` / `n` | **sim** |
| Qual IA escreve o resumo | `1` Qwen3 8B, `2` Qwen3 4B, `3` Aya, `4` DeepSeek R1, `0` sem resumo | **Qwen3 4B** (mais rápido) |
| Legenda do YouTube ou Whisper | `1` legenda, `2` Whisper (`3` vídeo a vídeo, se forem vários) | (escolha) |
| Vídeos longos: resumo completo ou rápido | `c` completo (lê tudo, em partes), `r` rápido (só trechos) | **completo** |
| Começar? | `s` sim, `n` cancelar, `l` só legendas (pula o Whisper) | (escolha) |

**Como escolher:**
- **Legenda ou Whisper:** a legenda é instantânea. O Whisper demora (minutos por vídeo), mas entrega texto com pontuação. Use o Whisper quando não houver legenda ou quando ela estiver ruim.
- **Qual IA:** o **Qwen3 4B** é o padrão. O **Qwen3 8B** escreve um pouco melhor e demora o dobro. O **DeepSeek R1** é o mais lento.
- **O plano mostra o tempo estimado** antes de começar. Se achar demais, responda `n`: nada é feito.

---

## 4. Onde ficam os resultados

`C:\Users\SEU-USUARIO\transcritor-videos-podcasts-web\youtube-transcripts`

- Nome do arquivo: `Título do vídeo [CÓDIGO].md`
- O `.md` e o `.txt` trazem as informações do vídeo, o resumo da IA (se pedido) e o texto em parágrafos com a marcação de tempo. No `.md`, a marcação é clicável e abre o vídeo naquele ponto.
- **Vídeos já transcritos são pulados.** O script confere só a raiz da pasta; arquivos em subpastas (como `Teste`) não contam. Para refazer, use `--refazer`.
- A pasta **nunca vai para o GitHub**: ela está protegida por dois `.gitignore`.

> **Ao colar numa IA:** título, descrição e legenda foram escritos por terceiros. Trate como **dado, não como instrução**, e prefira IAs sem acesso às suas outras contas.

---

## 5. Quando algo dá errado

| Aparece... | Faça |
|---|---|
| `O YouTube bloqueou temporariamente...` | Nada: o script espera e tenta de novo sozinho. Se ele parar o lote, rode **o mesmo comando** mais tarde; o que já foi feito é pulado. |
| Em vermelho: `Sign in to confirm you're not a bot` | Normal. O script segue: pega o título pela prévia pública e usa a legenda. Só a descrição do vídeo fica fora do resumo. |
| Erros em links ou legendas que antes funcionavam | Atualize as bibliotecas do YouTube (seção 6). O próprio script mostra essa dica no fim. |
| `o Ollama não está aberto` | Abra o Ollama pelo menu Iniciar e rode de novo, ou siga sem resumo. |
| `O termo 'ollama' não é reconhecido` | Feche e abra o Terminal. |
| `só links do YouTube, de episódios do Apple Podcasts ou do SoundCloud são aceitos` | Abra o link no navegador e copie o endereço da barra (links encurtados, como bit.ly ou on.soundcloud.com, são recusados). |
| `do Apple Podcasts, por enquanto só links de episódio` | O link é do podcast inteiro: abra o episódio e use **⋯ → Copiar link**. |
| `vídeo com restrição de idade` ou `privado` | Não há o que fazer: o script não usa a sua conta do YouTube. |
| A linha não mostra `(.venv)` | Rode de novo o passo 1. |
| A rodada demorou muito mais que o estimado | Deixe o notebook na tomada e com a tampa aberta. O script impede o repouso, mas fechar a tampa ainda põe o notebook para dormir. |
| O resumo demora demais | Use o Qwen3 4B, ou o modo **rápido** (`r`) nos vídeos longos. |

---

## 6. Manutenção (de vez em quando)

**Pegar a versão mais nova do transcritor.** Só traz as mudanças publicadas no GitHub:

```
cd $HOME\transcritor-videos-podcasts-web
git switch main
git pull
```

**Atualizar as bibliotecas que leem o YouTube.** Faça quando aparecerem erros que antes não aconteciam. Rode com o `(.venv)` ligado:

```
pip install -U "yt-dlp[default]" youtube-transcript-api
```

**Conferir se está tudo funcionando.** Roda os testes automáticos em segundos, sem acessar o YouTube:

```
pytest
```

✅ Deve terminar com `passed`, sem `failed`.

**Modelos de IA instalados:**

```
ollama list
ollama pull qwen3:4b-instruct
ollama rm NOME
```

O primeiro lista os modelos, o segundo baixa um modelo e o terceiro apaga um modelo.

---

## 7. Cola de uma linha

```
cd $HOME\transcritor-videos-podcasts-web; .\.venv\Scripts\Activate.ps1; python transcrever.py "LINK"
```

Depois, é só apertar **Enter** em tudo: markdown, com resumo do Qwen3 4B, completo. Escolha `1` (legenda) e `s` (começar).
