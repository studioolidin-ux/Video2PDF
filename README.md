# Video2PDF

Transforme um tutorial do YouTube ou um vídeo do computador em um PDF ilustrado com instruções passo a passo, imagens e minutagens.

## Escolha como usar

| Opção | Como funciona | Download |
| --- | --- | --- |
| **Aplicativo para Windows 10 e 11 x64** | Cole o link ou escolha um vídeo em uma janela própria. Personalize o guia e escolha onde salvar o PDF. | [Baixar instalador 1.0.0 (.exe, 139 MB)](https://github.com/studioolidin-ux/Video2PDF/releases/download/v1.0.0/Video2PDF-Setup-1.0.0-x64.exe) |
| **Plugin para o Codex com sua conta ChatGPT** | Peça o guia em uma conversa local no Codex para Windows usando `$video2pdf`. | [Baixar plugin 0.2.0 beta 1 (.zip)](https://github.com/studioolidin-ux/Video2PDF/releases/download/v0.2.0-beta.1/Video2PDF-Windows.zip) |

Você pode escolher apenas uma das opções. Ambas usam sua conta e sua cota do Codex. O plugin é instalado no Codex para Windows e não pode ser importado no ChatGPT Web.

## Aplicativo para Windows

![Janela do Video2PDF com campo para link ou vídeo local e instruções opcionais](docs/video2pdf-windows.png)

1. Abra o [instalador do Video2PDF](https://github.com/studioolidin-ux/Video2PDF/releases/download/v1.0.0/Video2PDF-Setup-1.0.0-x64.exe). Ele inclui Python, Node.js e as bibliotecas do aplicativo. O Codex CLI é instalado separadamente.
2. Abra o **Video2PDF** pelo menu Iniciar. Em **Configurações**, confira a conexão. Se necessário, instale o [Codex CLI](https://developers.openai.com/codex/cli/), reabra o aplicativo, clique em **Conectar ao Codex** e conclua o login no navegador.
3. Escolha o idioma do guia e da interface, o tema claro ou escuro e a pasta dos PDFs em **Configurações**.
4. Cole um link do YouTube ou clique em **Escolher vídeo**. Se quiser, indique um foco, por exemplo, “Explique apenas a instalação, clique por clique”.
5. Clique em **Gerar guia ilustrado**. O PDF abre quando estiver pronto. Use **Abrir pasta dos guias** para localizar o arquivo.

O instalador ainda não tem assinatura digital. O Windows pode exibir um aviso de editor desconhecido. Consulte a [versão publicada](https://github.com/studioolidin-ux/Video2PDF/releases/tag/v1.0.0) e o [SHA-256 do instalador](https://github.com/studioolidin-ux/Video2PDF/releases/download/v1.0.0/SHA256.txt).

## Plugin para o Codex

1. Abra o **Codex para Windows** e entre com a sua conta ChatGPT com acesso ao Codex.
2. Baixe o [ZIP do plugin](https://github.com/studioolidin-ux/Video2PDF/releases/download/v0.2.0-beta.1/Video2PDF-Windows.zip) e use **Extrair tudo**. Guarde a pasta Video2PDF em um lugar permanente.
3. Dentro da pasta extraída, abra **Instalar.cmd** e aguarde a confirmação. A primeira instalação baixa bibliotecas. Se o ambiente do Codex ainda não incluir Python 3.12 de 64 bits e Node.js, consulte o [manual](MANUAL.md).
4. Abra uma **nova conversa local no Codex**, escolha a pasta onde quer salvar o guia e escreva, substituindo o texto entre colchetes pelo endereço do vídeo.

> Use $video2pdf para criar um guia ilustrado para iniciantes a partir deste tutorial autorizado: [link do vídeo]. Explique cada ação e como conferir o resultado.

5. Abra o arquivo **Guia.pdf** pelo link na resposta. Confira os detalhes antes de compartilhar.

[Manual do plugin](MANUAL.md) · [Relatar problema](https://github.com/studioolidin-ux/Video2PDF/issues)

## Custos

O aplicativo e o plugin são gratuitos para baixar. A análise usa sua própria conta do Codex. Os limites e eventuais custos do seu plano se aplicam.

## Privacidade e limites

O PC extrai quadros e legendas, transcreve o áudio quando necessário e monta o PDF. O Codex recebe o título, imagens, transcrição e instruções para análise. O aplicativo pode baixar o modelo de transcrição no primeiro uso. Use somente material que você tem autorização para processar. Vídeos restritos ou bloqueados podem exigir uma cópia autorizada. A amostragem pode perder ações rápidas e a IA pode errar. Confira números e configurações no vídeo original.

## Desenvolvimento do plugin

O catálogo fica em `.agents/plugins/marketplace.json`. A habilidade e o processamento ficam em `plugins/video2pdf/skills/video2pdf/`. Para testar após a instalação, use Python 3.12 com `python -m unittest discover -s tests -v`. Os testes geram um vídeo sintético e não usam a cota de IA.
