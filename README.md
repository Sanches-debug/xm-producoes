# XM Produções — site

Site da XM Produções, publicado pelo GitHub Pages em
https://sanches-debug.github.io/xm-producoes/

É um site estático (HTML, CSS e um pouco de JavaScript), sem servidor e sem custo de hospedagem.

## Páginas

| Arquivo          | Página    |
|------------------|-----------|
| `index.html`     | Início    |
| `servicos.html`  | Serviços (planos Bronze, Prata e Ouro, mensal, avulsos, StoryMaker, FAQ) |
| `portfolio.html` | Portfólio (com filtros por tipo) |
| `sobre.html`     | Sobre (história e equipe) |
| `contato.html`   | Contato (WhatsApp e formulário que abre o WhatsApp) |

## Onde mudar cada coisa

- **Cores, fontes e sombras:** `assets/css/tokens.css`. Quando o designer ajustar a identidade, é só trocar os valores lá.
- **WhatsApp, e-mail e redes sociais:** `assets/js/config.js`. Enquanto estiverem vazios, o site mostra "em breve" e os botões levam para a página de contato.
- **Logo:** o logo atual (`assets/marca/logo-provisorio.svg`) é provisório. Quando chegar o arquivo oficial, substitua esse arquivo (ou troque o caminho em `_gerador/gerar.py`). O ícone da aba é `assets/marca/favicon.svg`.
- **Textos das páginas:** ficam em `_gerador/gerar.py`. Depois de editar, rode:

  ```
  python3 _gerador/gerar.py
  ```

  Isso recria os 5 arquivos `.html` com o mesmo menu e rodapé. Dá para editar os `.html` direto também, mas a próxima geração sobrescreve.

## Conteúdo provisório

Tudo o que ainda falta definir aparece no site com uma borda tracejada (classe `a-definir`), para ficar fácil de achar: o que inclui cada plano, prazos, raio de atendimento, fotos da equipe e os trabalhos do portfólio. Procure por `a-definir` e `[Nome do cliente]` em `_gerador/gerar.py`.
