# Política de segurança

🇬🇧 English below.

## Como relatar uma falha

Se você encontrou uma falha de segurança neste projeto, **não abra uma issue pública**: ela ficaria visível para qualquer pessoa antes da correção.

Use o canal privado do GitHub:

1. Na página do repositório, abra a aba **Security**.
2. Clique em **Report a vulnerability**.
3. Descreva o problema, como reproduzir e o impacto que você imagina.

Só o mantenedor vê o relato. Este é um projeto pessoal, mantido por uma pessoa: a resposta vem assim que possível, sem garantia de prazo de correção.

## Versões cobertas

Só a versão mais recente (a release marcada como *Latest*) recebe correções de segurança.

## O que este projeto faz e não faz

- O script roda **só no seu computador**. As transcrições ficam numa pasta local e não são enviadas para nenhum serviço.
- Na internet, ele se conecta ao **YouTube** (lista de vídeos, legendas e, quando o Whisper é usado, o áudio) e, desde a 0.5.0, ao **Apple Podcasts** (dados do episódio), desde a 0.8.0, ao **SoundCloud** (dados das faixas, sem login), e ao servidor onde quem publica o podcast guarda o áudio. Antes de baixar um áudio de podcast, o script confere que o servidor é público, e não do seu computador ou da sua rede local. O áudio é apagado no fim. Links de outros sites são recusados. Na primeira vez com cada modelo do Whisper, o modelo é baixado da internet, e o próprio Whisper confere a "impressão digital" (SHA256) do arquivo.
- O script não usa a sua conta do YouTube nem cookies do navegador.
- O **resumo com IA** (opcional) é feito pelo Ollama **no seu computador** (`localhost`). A transcrição não é enviada para nenhuma empresa, nem mesmo quando o modelo escolhido é de uma empresa estrangeira. Modelos "de nuvem" do Ollama (como `kimi-k2.6:cloud`) são recusados, porque mandariam a transcrição para a internet.
- Título e legendas são escritos por terceiros (os donos dos canais). Por isso, cada transcrição começa com um aviso para tratá-la como dado, não como instrução, e imagens, links e HTML vindos desse texto são neutralizados no Markdown.
- As ameaças consideradas e os controles estão em [docs/seguranca/modelo-de-ameacas.md](docs/seguranca/modelo-de-ameacas.md).

---

## Reporting a vulnerability (English)

Please **don't open a public issue**. Use GitHub's private channel instead: open the **Security** tab of this repository and click **Report a vulnerability**. Only the maintainer can see the report. This is a personal project maintained by one person: you'll get a reply as soon as possible, with no guaranteed fix timeline. Only the latest release receives security fixes.
