# Manual do plugin Video2PDF para o Codex no Windows

Prefere usar uma janela própria? Veja [como instalar o aplicativo Video2PDF para Windows](README.md#aplicativo-para-windows).

## 1. Antes de instalar

- Use Windows de 64 bits, internet, espaço para o vídeo e uma conta com acesso ao [Codex](https://openai.com/codex/). Abra o aplicativo e faça login com o ChatGPT.
- O instalador procura o Python 3.12 e o Node.js do ambiente do Codex. Caso faltem, instale o [Python 3.12 para Windows de 64 bits](https://www.python.org/downloads/windows/) com a opção de adicionar ao PATH e o [Node.js 24](https://nodejs.org/). Reabra o aplicativo após a instalação.
- A instalação é por usuário. Não precisa fornecer senha, token ou chave de API ao Video2PDF. Para evitar gastos, confira a cota da sua conta e as configurações de cobrança antes de analisar vídeos longos.

## 2. Instalação

1. Acesse a [página da beta](https://github.com/studioolidin-ux/Video2PDF/releases/tag/v0.2.0-beta.1). Em **Assets**, escolha **Video2PDF-Windows.zip**.
2. Clique com o botão direito no ZIP e escolha **Extrair tudo**. Use uma pasta permanente com permissão de escrita, por exemplo Documentos. Mantenha a pasta oculta .agents junto dos demais arquivos.
3. Abra a pasta extraída e dê dois cliques em **Instalar.cmd**. O instalador verifica o login, prepara as bibliotecas, registra a pasta como catálogo do Codex e habilita o plugin. Aguarde a mensagem de instalação concluída.
4. Abra uma nova conversa local no Codex. Se o plugin ainda não aparecer, feche e abra o Codex novamente. Não mova a pasta após registrar o catálogo.

## 3. Gere o primeiro guia

Escolha uma pasta de trabalho que possa receber o PDF. Comece com um vídeo curto e autorizado. Use um dos exemplos abaixo, trocando o endereço pelo seu.

**Link do YouTube**

> Use $video2pdf para transformar [cole seu link aqui] em uma apostila em português. Mostre os pré-requisitos, os passos e uma imagem por etapa. Informe o que ficou incerto.

**Arquivo do computador**

> Use $video2pdf com o vídeo "C:\Aulas\Planilha.mp4". Explique a aula para quem nunca usou uma planilha. Inclua as imagens, os tempos e uma verificação do resultado.

Se houver uma legenda, salve-a na mesma pasta com o mesmo nome, por exemplo Planilha.srt em UTF-8. Sem legendas, o Whisper pode baixar o modelo base no primeiro uso e transcrever a fala no PC. Sem áudio ou legenda, o guia depende das imagens. Se o Codex solicitar permissão de acesso, confira a origem e a pasta antes de autorizar.

## 4. Resultado e revisão

A conversa fornece o caminho para **Guia.pdf**. Clique nos itens do índice para navegar. Em guias do YouTube, a minutagem leva ao trecho correspondente. Confira etapas rápidas, termos técnicos e valores no vídeo original.

A pasta de saída também contém quadros, folhas de contato, fonte.json e roteiro.json para revisão. Para ajustar o texto, peça na mesma conversa para corrigir a etapa e republicar o PDF a partir do roteiro. Guarde uma cópia do PDF anterior se desejar preservar as duas versões. Compartilhe apenas o PDF quando tiver autorização.

## 5. Limites desta beta

Vídeos de até uma hora, até 800 MB por arquivo baixado e até 150 passos. O plugin captura um quadro a cada dois segundos em vídeos com menos de um minuto e a cada seis segundos nos demais. O acesso ao YouTube depende da conexão, da disponibilidade do vídeo e das restrições da plataforma. Não há garantia de acesso a qualquer link.

## 6. Se algo falhar

| Sintoma | O que conferir |
|---|---|
| Python não encontrado | Instale Python 3.12 de 64 bits e confirme a versão com python --version. |
| Codex não encontrado ou login ausente | Abra o Codex para Windows, faça login e rode Instalar.cmd novamente. |
| Plugin não aparece | Em um terminal com Codex no PATH, execute `codex plugin list -m video2pdf-windows --json`. Confira installed e enabled. |
| YouTube indisponível | Use uma cópia autorizada do vídeo no PC. |
| Outra origem já registrada | Use a pasta original ou desinstale o catálogo anterior antes de instalar novamente. |
| Limite da conta atingido | Aguarde a renovação da cota antes de tentar novamente. |

Para relatar um problema, [abra uma issue](https://github.com/studioolidin-ux/Video2PDF/issues) com a versão do Windows, a etapa e a mensagem de erro. Remova dados pessoais, caminhos privados e credenciais.

## 7. Desinstalação

Em um terminal com o Codex no PATH, execute na ordem abaixo.

```powershell
codex plugin remove video2pdf@video2pdf-windows
codex plugin marketplace remove video2pdf-windows
```

Depois, você pode remover a pasta extraída e as bibliotecas em %LOCALAPPDATA%\Video2PDF\py312-v1. Preserve as pastas onde salvou seus guias.
