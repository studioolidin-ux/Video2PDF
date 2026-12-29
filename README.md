# Video2PDF

**Beta gratuita para Windows 64 bits · v0.2.0-beta.1**

Transforme um tutorial autorizado do YouTube ou um vídeo do computador em um PDF com índice, imagens, minutagens e instruções passo a passo.

[**Baixar Video2PDF para Windows (.zip)**](https://github.com/studioolidin-ux/Video2PDF/releases/download/v0.2.0-beta.1/Video2PDF-Windows.zip) · [Manual de uso](MANUAL.md) · [Relatar problema](https://github.com/studioolidin-ux/Video2PDF/issues)

## Comece aqui

1. Abra o **Codex para Windows** e entre com a sua conta ChatGPT com acesso ao Codex.
2. Baixe o ZIP acima e use **Extrair tudo**. Guarde a pasta Video2PDF em um lugar permanente.
3. Dentro da pasta extraída, abra **Instalar.cmd** e aguarde a confirmação. A primeira instalação baixa bibliotecas. Se o ambiente do Codex ainda não incluir Python 3.12 de 64 bits e Node.js, consulte o [manual](MANUAL.md).
4. Abra uma **nova conversa local no Codex**, escolha a pasta onde quer salvar o guia e escreva, substituindo o texto entre colchetes pelo endereço do vídeo.

> Use $video2pdf para criar um guia ilustrado para iniciantes a partir deste tutorial autorizado: [link do vídeo]. Explique cada ação e como conferir o resultado.

5. Abra o arquivo **Guia.pdf** pelo link na resposta. Confira os detalhes antes de compartilhar.

## O que é gratuito

Qualquer pessoa pode baixar, instalar e usar esta beta gratuitamente. O plugin funciona no aplicativo Codex para Windows. O ZIP é para extrair no PC, não para importar no ChatGPT Web. Não há assinatura do Video2PDF, servidor do autor ou chave de API do autor. A análise usa a conta e a cota de IA de quem utiliza o plugin. Os limites e eventuais custos do plano do usuário se aplicam.

## Privacidade e limites

O PC extrai quadros e legendas, transcreve o áudio quando necessário e monta o PDF. O modelo da conversa recebe texto e imagens para análise. Use somente material que você tem autorização para processar. Vídeos restritos ou bloqueados podem exigir uma cópia autorizada. A amostragem pode perder ações rápidas e a IA pode errar. Confira números e configurações no vídeo original.

## Desenvolvimento

O catálogo fica em `.agents/plugins/marketplace.json`. A habilidade e o processamento ficam em `plugins/video2pdf/skills/video2pdf/`. Para testar após a instalação, use Python 3.12 com `python -m unittest discover -s tests -v`. Os testes geram um vídeo sintético e não usam a cota de IA.
