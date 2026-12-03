"""Gera as páginas do site (index.html, servicos.html, ...) na raiz do repositório.

Por que existe: o topo (menu) e o rodapé são iguais em todas as páginas.
Em vez de editar o menu em 5 arquivos, edite aqui e rode:

    python3 _gerador/gerar.py

As páginas geradas são HTML puro: dá para abrir direto no navegador
e o GitHub Pages publica sem nenhuma etapa extra.
Esta pasta começa com "_" e por isso não é publicada no site.
"""
from pathlib import Path
from pecas import icone

RAIZ = Path(__file__).resolve().parent.parent
VERSAO = "2"  # aumente quando mudar CSS/JS para o navegador baixar de novo

MENU = [
    ("index.html", "Início"),
    ("servicos.html", "Serviços"),
    ("portfolio.html", "Portfólio"),
    ("sobre.html", "Sobre"),
    ("contato.html", "Contato"),
]

FONTES = "https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,400;12..96,600;12..96,700;12..96,800&family=Unbounded:wght@800&display=swap"


def topo(atual):
    itens = "\n".join(
        f'        <li><a href="{href}"{" aria-current=\"page\"" if href == atual else ""}>{nome}</a></li>'
        for href, nome in MENU
    )
    return f"""<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
  <div class="container topo__barra">
    <a class="marca" href="index.html"><img src="assets/marca/logo-provisorio.svg" alt="XM Produções, página inicial" width="53" height="46"></a>
    <button class="menu-botao" type="button" aria-expanded="false" aria-controls="menu"><span class="menu-botao__icone" aria-hidden="true"><span></span></span>Menu</button>
    <nav class="menu" id="menu" aria-label="Menu principal">
      <ul>
{itens}
      </ul>
      <a class="botao" href="contato.html" data-whatsapp>{icone("whats")}Chamar no WhatsApp</a>
    </nav>
  </div>
</header>"""


def rodape():
    links = "\n".join(f'          <li><a href="{h}">{n}</a></li>' for h, n in MENU)
    return f"""<div class="divisor-tabuleiro divisor-tabuleiro--laranja" aria-hidden="true"></div>
<footer class="rodape">
  <div class="container">
    <div class="rodape__grade">
      <div>
        <img src="assets/marca/logo-provisorio.svg" alt="XM Produções" width="64" height="56">
        <p class="rodape__slogan">Seu conteúdo, jogada de mestre.</p>
        <p>Conteúdo, audiovisual, design e sites para negócios de Indaiatuba, Campinas e região.</p>
      </div>
      <nav aria-label="Rodapé">
        <h2>Navegue</h2>
        <ul>
{links}
        </ul>
      </nav>
      <div>
        <h2>Fale com a gente</h2>
        <ul>
          <li><a href="contato.html" data-whatsapp>WhatsApp: <span data-contato="whatsapp">em breve</span></a></li>
          <li>E-mail: <a href="contato.html" data-contato="email">em breve</a></li>
          <li><a data-rede="instagram" href="#" hidden>Instagram</a></li>
          <li><a data-rede="tiktok" href="#" hidden>TikTok</a></li>
          <li><a data-rede="youtube" href="#" hidden>YouTube</a></li>
          <li><a data-rede="twitch" href="#" hidden>Twitch</a></li>
          <li data-redes-vazio>Redes sociais: em breve</li>
        </ul>
      </div>
    </div>
    <p class="rodape__base">© <span data-ano>2026</span> XM Produções · Indaiatuba, SP</p>
  </div>
</footer>
<a class="whats-flutuante" href="contato.html" data-whatsapp aria-label="Chamar a XM no WhatsApp">{icone("whats")}</a>"""


def pagina(arquivo, titulo, descricao, corpo):
    html = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{descricao}">
<meta name="theme-color" content="#4B1D8F">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descricao}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="assets/marca/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTES}" rel="stylesheet">
<link rel="stylesheet" href="assets/css/tokens.css?v={VERSAO}">
<link rel="stylesheet" href="assets/css/site.css?v={VERSAO}">
</head>
<body>
{topo(arquivo)}
<main id="conteudo">
{corpo.strip()}
</main>
{rodape()}
<script src="assets/js/config.js?v={VERSAO}"></script>
<script src="assets/js/site.js?v={VERSAO}" defer></script>
</body>
</html>
"""
    (RAIZ / arquivo).write_text(html, encoding="utf-8")
    print("gerado:", arquivo)


def botao_whats(texto="Chamar no WhatsApp", classe="botao", msg=""):
    attr = f' data-whatsapp="{msg}"' if msg else " data-whatsapp"
    return f'<a class="{classe}" href="contato.html"{attr}>{icone("whats")}{texto}</a>'


def chamada_final(titulo, texto, botao_texto="Chamar no WhatsApp"):
    return f"""
<section class="secao estampa-tabuleiro chamada" aria-labelledby="chamada-titulo">
  <div class="container">
    <div class="destaque__placa">
      <span class="selo">Xeque!</span>
      <h2 id="chamada-titulo">{titulo}</h2>
      <p class="destaque__texto centro">{texto}</p>
      <div class="grupo-botoes fundo-escuro">{botao_whats(botao_texto, "botao botao--grande")}</div>
    </div>
  </div>
</section>"""


def cabecalho_pagina(selo, titulo, texto, estampa="estampa-noturno"):
    return f"""
<section class="{estampa} cabecalho-pagina">
  <div class="container">
    <div class="destaque__placa">
      <span class="selo">{selo}</span>
      <h1>{titulo}</h1>
      <p class="destaque__texto mb-0">{texto}</p>
    </div>
  </div>
</section>"""


# ---------------------------------------------------------------- INÍCIO
def peca_tab(nome, col, lin, cor):
    return f'<div class="tabuleiro__peca" style="left:{col*25}%;top:{lin*25}%">{icone(nome, cor)}</div>'


TABULEIRO = f"""
<div class="destaque__arte" aria-hidden="true">
  <div class="tabuleiro">
    {peca_tab("rei", 1, 0, "var(--amarelo-lance)")}
    {peca_tab("rainha", 2, 1, "var(--laranja-xeque)")}
    {peca_tab("cavalo", 0, 2, "var(--amarelo-lance)")}
    {peca_tab("torre", 3, 2, "var(--laranja-xeque)")}
    {peca_tab("peao", 1, 3, "var(--amarelo-lance)")}
  </div>
  <span class="selo selo--laranja tabuleiro__selo tabuleiro__selo--1">Novo vídeo</span>
  <span class="selo selo--creme tabuleiro__selo tabuleiro__selo--2">Bastidores</span>
</div>"""

SERVICOS_RESUMO = [
    ("torre", "icone-peca", "Planos de captação", "Bronze, Prata ou Ouro: a gente vai até sua empresa, restaurante ou evento e volta com material pronto."),
    ("rainha", "icone-peca icone-peca--laranja", "Conteúdo mensal", "Postagens toda semana, com captação, edição e artes. Você só aprova."),
    ("cavalo", "icone-peca icone-peca--roxo", "Criação de sites", "Seu site rápido, bonito e pronto pro celular, com a cara do seu negócio."),
    ("coroa", "icone-peca icone-peca--noite", "StoryMaker", "Cobertura de stories do seu evento, ao vivo, em pacotes de 2h, 4h ou 6h."),
]


def cards_servicos():
    return "\n".join(
        f"""    <article class="card card--branco">
      <div class="{cls}">{icone(ic)}</div>
      <h3>{t}</h3>
      <p>{d}</p>
    </article>"""
        for ic, cls, t, d in SERVICOS_RESUMO
    )


TRABALHOS = [
    ("video", "estampa-roxo", "Vídeo", "Reels do cardápio novo"),
    ("eventos", "estampa-tabuleiro", "Evento · StoryMaker", "Cobertura de inauguração"),
    ("fotos", "estampa-noturno", "Fotos", "Ensaio de produtos"),
    ("design", "estampa-pontos", "Design", "Artes para o feed"),
    ("video", "estampa-noturno", "Vídeo", "Vídeo institucional"),
    ("sites", "estampa-roxo", "Site", "Site de um cliente"),
]


def cards_trabalhos(qtd=None, com_tipo=True):
    itens = TRABALHOS[:qtd] if qtd else TRABALHOS
    out = []
    for tipo, estampa, rotulo, titulo in itens:
        out.append(f"""    <article class="card trabalho" data-tipo="{tipo}">
      <div class="trabalho__capa {estampa}"><span>Espaço reservado para foto ou vídeo</span></div>
      <div class="trabalho__corpo">
        <span class="trabalho__tipo">{rotulo}</span>
        <h3>[Nome do cliente]</h3>
        <p class="mb-0">{titulo}. <span class="a-definir">trabalho real em breve</span></p>
      </div>
    </article>""")
    return "\n".join(out)


INICIO = f"""
<section class="destaque estampa-noturno">
  <div class="container destaque__grade">
    <div class="destaque__placa">
      <span class="selo">Conteúdo · Audiovisual · Design · Sites</span>
      <h1>Seu conteúdo, <span class="destaque__realce">jogada de mestre.</span></h1>
      <p class="destaque__texto">A gente grava, edita, publica e deixa seu negócio aparecendo. Criativo, acessível, sem frescura.</p>
      <div class="grupo-botoes fundo-escuro">
        {botao_whats("Chamar no WhatsApp", "botao botao--grande")}
        <a class="botao botao--claro botao--grande" href="portfolio.html">Ver nossos trabalhos</a>
      </div>
    </div>
    {TABULEIRO}
  </div>
</section>
<div class="divisor-tabuleiro" aria-hidden="true"></div>

<section class="secao secao--branca" aria-labelledby="faz-titulo">
  <div class="container">
    <div class="titulo-secao">
      <span class="selo selo--laranja">O que a gente faz</span>
      <h2 id="faz-titulo">Do roteiro ao post, a gente joga junto.</h2>
    </div>
    <div class="grade grade--4">
{cards_servicos()}
    </div>
    <p class="mt-grande mb-0"><strong>Também fazemos vídeos avulsos e design.</strong> <a class="texto-laranja" href="servicos.html"><strong>Ver todos os serviços →</strong></a></p>
  </div>
</section>

<section class="secao estampa-roxo" aria-labelledby="como-titulo">
  <div class="container">
    <div class="titulo-secao destaque__placa" style="background:var(--azul-noite)">
      <span class="selo">Como funciona</span>
      <h2 id="como-titulo" class="mb-0" style="color:var(--creme)">Quatro lances até o xeque-mate.</h2>
    </div>
    <ol class="passos">
      <li><div class="card"><h3>Conversa</h3><p>Você conta do seu negócio e do que precisa.</p></div></li>
      <li><div class="card"><h3>Jogada</h3><p>A gente monta o plano e o roteiro.</p></div></li>
      <li><div class="card"><h3>Gravação</h3><p>Nossa equipe vai até você com o equipamento.</p></div></li>
      <li><div class="card"><h3>Xeque-mate</h3><p>Você recebe tudo editado e pronto pra postar.</p></div></li>
    </ol>
  </div>
</section>

<section class="secao" aria-labelledby="trab-titulo">
  <div class="container">
    <div class="titulo-secao">
      <span class="selo selo--direita">Trabalhos em destaque</span>
      <h2 id="trab-titulo">Conteúdo que faz seu cliente parar de rolar.</h2>
    </div>
    <div class="grade grade--3">
{cards_trabalhos(3)}
    </div>
    <p class="mt-grande mb-0"><a class="botao" href="portfolio.html">Ver portfólio completo {icone("seta")}</a></p>
  </div>
</section>

<section class="secao secao--escura" aria-labelledby="porque-titulo">
  <div class="container">
    <div class="titulo-secao">
      <span class="selo">Por que a XM</span>
      <h2 id="porque-titulo">Marketing sem complicação.</h2>
    </div>
    <div class="grade grade--4">
      <article class="card"><h3>Sem corporativês</h3><p>A gente explica o porquê de cada escolha, em português claro.</p></article>
      <article class="card"><h3>Preço de quem quer ver você crescer</h3><p>Você não precisa de uma agência gigante pra aparecer bem.</p></article>
      <article class="card"><h3>Daqui da região</h3><p>Atendemos Indaiatuba, Campinas e arredores.</p></article>
      <article class="card"><h3>Sem promessa de milagre</h3><p>Nada de "viral garantido". Conteúdo bem feito, com constância.</p></article>
    </div>
  </div>
</section>
{chamada_final("Sua vez de jogar.", "Manda um oi no WhatsApp e a gente monta a jogada com você.")}
"""

# ---------------------------------------------------------------- SERVIÇOS
def plano(nivel, letra, nome, destaque=False):
    classe = f"card plano plano--{nivel}" + (" plano--destaque" if destaque else "")
    selo = ""
    return f"""      <article class="{classe}">
        {selo}
        <div class="plano__medalha" aria-hidden="true">{letra}</div>
        <h3>Plano {nome}</h3>
        <p><strong>Para quem:</strong> <span class="a-definir">a definir</span></p>
        <ul class="plano__lista">
          <li><span class="a-definir">o que inclui: a definir</span></li>
          <li><span class="a-definir">item a definir</span></li>
          <li><span class="a-definir">item a definir</span></li>
        </ul>
        <p class="plano__preco">Valor: fale com a gente</p>
        {botao_whats("Quero o " + nome, "botao" + (" botao--amarelo" if destaque else ""), f"Oi, XM! Vim pelo site e quero saber do Plano {nome}.")}
      </article>"""


SERVICOS = f"""
{cabecalho_pagina("Serviços", "Escolha sua jogada.", "Do vídeo avulso ao conteúdo do mês inteiro, a gente tem um formato que cabe no seu negócio.")}
<div class="divisor-tabuleiro" aria-hidden="true"></div>

<section class="secao secao--branca" id="captacao" aria-labelledby="cap-titulo">
  <div class="container">
    <div class="titulo-secao">
      <span class="selo selo--laranja">Planos de captação</span>
      <h2 id="cap-titulo">Bronze, Prata ou Ouro.</h2>
      <p>Para empresas, restaurantes e eventos. A gente grava, fotografa e entrega editado.</p>
    </div>
    <div class="grade grade--3">
{plano("bronze", "B", "Bronze")}
{plano("prata", "P", "Prata", destaque=True)}
{plano("ouro", "O", "Ouro")}
    </div>
  </div>
</section>

<section class="secao" id="mensal" aria-labelledby="mensal-titulo">
  <div class="container servico">
    <div>
      <span class="selo">Planos mensais de conteúdo</span>
      <h2 id="mensal-titulo">Seu perfil ativo o mês todo.</h2>
      <p>Sem você se preocupar. Inclui captação, edição, artes e postagens recorrentes.</p>
      <p>Definimos um plano personalizado para a sua necessidade.</p>
      {botao_whats("Quero conteúdo todo mês", "botao", "Oi, XM! Vim pelo site e quero saber dos planos mensais de conteúdo.")}
    </div>
    <div class="card card--branco">
      <div class="icone-peca icone-peca--laranja">{icone("rainha")}</div>
      <h3>O que entra no mês</h3>
      <ul class="plano__lista mb-0">
        <li>Captação de vídeos e fotos</li>
        <li>Edição pronta pra postar</li>
        <li>Artes para o feed e stories</li>
        <li>Postagens recorrentes</li>
      </ul>
    </div>
  </div>
</section>

<section class="secao secao--branca" aria-labelledby="outros-titulo">
  <div class="container">
    <div class="titulo-secao">
      <span class="selo selo--direita">Outros lances</span>
      <h2 id="outros-titulo">Pra quando você precisa de algo pontual.</h2>
    </div>
    <div class="grade grade--3">
      <article class="card" id="avulsos">
        <div class="icone-peca icone-peca--roxo">{icone("peao")}</div>
        <h3>Vídeos avulsos</h3>
        <p>Precisa de um vídeo pontual? O avulso tem o mesmo valor de um vídeo adicional dentro dos planos.</p>
      </article>
      <article class="card" id="storymaker">
        <div class="icone-peca">{icone("coroa")}</div>
        <h3>StoryMaker</h3>
        <p>Seu evento contado em tempo real nos stories. Pacotes de até 2h, 4h ou 6h de cobertura.</p>
      </article>
      <article class="card" id="design">
        <div class="icone-peca icone-peca--noite">{icone("cavalo")}</div>
        <h3>Design e sites</h3>
        <p>Artes, identidade visual e sites, com a mesma pegada da XM.</p>
      </article>
    </div>
  </div>
</section>

<section class="secao" aria-labelledby="faq-titulo">
  <div class="container">
    <div class="titulo-secao">
      <span class="selo selo--laranja">Perguntas frequentes</span>
      <h2 id="faq-titulo">Ficou alguma dúvida?</h2>
    </div>
    <div class="faq">
      <details><summary>Vocês atendem fora de Indaiatuba?</summary><p>Sim, atendemos Campinas e região. <span class="a-definir">confirmar raio</span></p></details>
      <details><summary>Preciso aparecer nos vídeos?</summary><p>Não é obrigatório. A gente ajuda a achar o formato que combina com você.</p></details>
      <details><summary>Quanto tempo leva pra receber o material?</summary><p>Depende do tipo de entrega de cada contrato. A gente combina os prazos com você em reunião.</p></details>
      <details><summary>Posso trocar de plano depois?</summary><p><span class="a-definir">resposta a definir</span></p></details>
    </div>
  </div>
</section>
{chamada_final("Bora montar seu plano?", "Conta o que você precisa e a gente te ajuda a escolher a jogada certa.", "Quero um orçamento")}
"""

# ---------------------------------------------------------------- PORTFÓLIO
FILTROS = [("todos", "Todos"), ("video", "Vídeos"), ("fotos", "Fotos"), ("eventos", "Eventos"), ("design", "Design"), ("sites", "Sites")]
PORTFOLIO = f"""
{cabecalho_pagina("Portfólio", "Jogadas que já fizemos.", "Uma amostra do que a gente cria para negócios como o seu.", "estampa-roxo")}
<div class="divisor-tabuleiro" aria-hidden="true"></div>

<section class="secao" aria-labelledby="port-titulo">
  <div class="container">
    <h2 id="port-titulo" class="sr-only">Trabalhos</h2>
    <div class="filtros" role="group" aria-label="Filtrar trabalhos por tipo">
{chr(10).join(f'      <button class="filtro" type="button" data-filtro="{k}" aria-pressed="{"true" if k == "todos" else "false"}">{v}</button>' for k, v in FILTROS)}
    </div>
    <div class="grade grade--3">
{cards_trabalhos()}
    </div>
  </div>
</section>
{chamada_final("Quer o seu aqui?", "Seu negócio pode ser a próxima jogada de mestre do nosso portfólio.")}
"""

# ---------------------------------------------------------------- SOBRE
EQUIPE = [
    ("rainha", "Rainha", "Lorena", "Diretora criativa e de operações", "Cuida dos roteiros, dos textos e de tudo que sai daqui.", "estampa-roxo", "var(--amarelo-lance)"),
    ("rei", "Rei", "Henrique", "Diretor de produção", "Grava, fotografa e edita.", "estampa-tabuleiro", "var(--roxo-rei)"),
    ("torre", "Torre", "Café", "Diretor comercial", "É quem conversa com você sobre o plano ideal.", "estampa-noturno", "var(--laranja-xeque)"),
    ("cavalo", "Cavalos", "Leonardo e Gustavo", "Designers parceiros", "Nos projetos de arte e identidade.", "estampa-pontos", "var(--creme)"),
]


def cards_equipe():
    return "\n".join(
        f"""      <article class="card card--branco pessoa">
        <div class="pessoa__foto {est}">{icone(ic, cor)}<span class="selo pessoa__peca">{peca}</span></div>
        <h3 class="pessoa__nome">{nome}</h3>
        <p class="pessoa__cargo">{cargo}</p>
        <p>{desc}</p>
      </article>"""
        for ic, peca, nome, cargo, desc, est, cor in EQUIPE
    )


SOBRE = f"""
{cabecalho_pagina("Sobre", "XM vem de Xeque-Mate.", "Tudo começou em 2020, com um casal que adora criar junto.")}
<div class="divisor-tabuleiro" aria-hidden="true"></div>

<section class="secao secao--branca" aria-labelledby="hist-titulo">
  <div class="container servico">
    <div>
      <span class="selo selo--laranja">Nossa história</span>
      <h2 id="hist-titulo">Antes de ser empresa, a XM foi um casal.</h2>
      <p>A Lorena e o Henrique começaram a namorar em 2020 e sempre gostaram de criar juntos. Em 2022 essa parceria ganhou palco no Xeque_Mate_, nosso canal na Twitch. Em 2024 o canal virou a XM Produções, e em 2026 o Café entrou como sócio e o time ficou completo.</p>
      <p class="mb-0"><strong>Nosso propósito é simples:</strong> descomplicar o marketing para quem acha que precisa de uma agência para crescer.</p>
    </div>
    <ol class="passos" style="grid-template-columns:1fr">
      <li><div class="card"><h3>2020</h3><p>Lorena e Henrique começam a jogar juntos.</p></div></li>
      <li><div class="card"><h3>2022</h3><p>Nasce o Xeque_Mate_, nosso canal na Twitch.</p></div></li>
      <li><div class="card"><h3>2024</h3><p>O canal vira a XM Produções.</p></div></li>
      <li><div class="card"><h3>2026</h3><p>O Café chega como sócio e o time fica completo.</p></div></li>
    </ol>
  </div>
  <div class="container">
    <figure class="foto-moldura">
      <img src="assets/fotos/lorena-e-henrique.jpg" srcset="assets/fotos/lorena-e-henrique-800.jpg 800w, assets/fotos/lorena-e-henrique.jpg 1400w" sizes="(min-width: 1140px) 1076px, 100vw" width="1400" height="649" loading="lazy" alt="Lorena e Henrique sorrindo no estúdio, com quadros de xadrez e luzes coloridas ao fundo">
      <span class="selo foto-moldura__selo">Lorena e Henrique</span>
    </figure>
  </div>
</section>

<section class="secao" aria-labelledby="time-titulo">
  <div class="container">
    <div class="titulo-secao">
      <span class="selo">Quem joga com você</span>
      <h2 id="time-titulo">As peças do nosso tabuleiro.</h2>
      <p><span class="a-definir">fotos da equipe em breve</span></p>
    </div>
    <div class="grade grade--4">
{cards_equipe()}
    </div>
  </div>
</section>

<section class="secao secao--escura" aria-labelledby="jeito-titulo">
  <div class="container">
    <div class="titulo-secao">
      <span class="selo">Nosso jeito de jogar</span>
      <h2 id="jeito-titulo">Do nosso jeito, com você.</h2>
    </div>
    <div class="grade grade--3">
      <article class="card"><h3>Diretos</h3><p>Falamos claro, sem jargão de agência.</p></article>
      <article class="card"><h3>Bem-humorados</h3><p>Leves, sem virar piada.</p></article>
      <article class="card"><h3>Parceiros</h3><p>Explicamos o porquê de cada escolha.</p></article>
    </div>
  </div>
</section>
{chamada_final("Vamos jogar juntos?", "Conta pra gente do seu negócio e bora pensar na primeira jogada.")}
"""

# ---------------------------------------------------------------- CONTATO
CONTATO = f"""
{cabecalho_pagina("Contato", "Bora conversar?", "Conta pra gente do seu negócio. A resposta vem rápido e sem enrolação.", "estampa-tabuleiro")}
<div class="divisor-tabuleiro" aria-hidden="true"></div>

<section class="secao secao--branca" aria-labelledby="canais-titulo">
  <div class="container contato-grade">
    <div>
      <h2 id="canais-titulo">O jeito mais rápido é o WhatsApp.</h2>
      <p>Manda um oi e a gente responde por lá.</p>
      {botao_whats("Chamar no WhatsApp", "botao botao--grande")}
      <ul class="lista-contato">
        <li>{icone("whats", "var(--roxo-rei)")}<span><strong>WhatsApp:</strong> <span data-contato="whatsapp">em breve</span></span></li>
        <li>{icone("email", "var(--roxo-rei)")}<span><strong>E-mail:</strong> <a href="#" data-contato="email">em breve</a></span></li>
        <li>{icone("rede", "var(--roxo-rei)")}<span><strong>Redes:</strong>
          <a data-rede="instagram" href="#" hidden>Instagram</a>
          <a data-rede="tiktok" href="#" hidden>TikTok</a>
          <a data-rede="youtube" href="#" hidden>YouTube</a>
          <a data-rede="twitch" href="#" hidden>Twitch</a>
          <span data-redes-vazio>em breve</span></span></li>
        <li>{icone("local", "var(--roxo-rei)")}<span><strong>Região:</strong> Indaiatuba, Campinas e região</span></li>
      </ul>
    </div>
    <div class="card">
      <h2 class="mb-0" style="font-size:1.4rem">Prefere deixar uma mensagem?</h2>
      <p>Preencha e a gente continua a conversa no WhatsApp.</p>
      <form class="formulario" id="form-contato" novalidate>
        <div class="campo"><label for="nome">Nome</label><input id="nome" name="nome" autocomplete="name" required></div>
        <div class="campo"><label for="empresa">Empresa <span style="font-weight:400">(opcional)</span></label><input id="empresa" name="empresa" autocomplete="organization"></div>
        <div class="campo"><label for="telefone">Seu WhatsApp</label><input id="telefone" name="telefone" type="tel" autocomplete="tel" inputmode="tel" placeholder="(19) 99999-9999" required></div>
        <div class="campo"><label for="servico">Serviço de interesse</label>
          <select id="servico" name="servico" required>
            <option value="">Escolha uma opção</option>
            <option>Plano Bronze</option>
            <option>Plano Prata</option>
            <option>Plano Ouro</option>
            <option>Conteúdo mensal</option>
            <option>Vídeo avulso</option>
            <option>StoryMaker</option>
            <option>Design ou site</option>
            <option>Ainda não sei</option>
          </select>
        </div>
        <div class="campo"><label for="mensagem">Mensagem</label><textarea id="mensagem" name="mensagem" required></textarea></div>
        <button class="botao botao--grande" type="submit">Enviar</button>
        <p class="mensagem-ok" id="form-retorno" tabindex="-1" role="status" hidden></p>
      </form>
    </div>
  </div>
</section>
"""

DESC = "XM Produções: conteúdo orgânico, audiovisual, design e sites para negócios de Indaiatuba, Campinas e região. Criativo, acessível, sem frescura."

if __name__ == "__main__":
    pagina("index.html", "XM Produções | Seu conteúdo, jogada de mestre.", DESC, INICIO)
    pagina("servicos.html", "Serviços | XM Produções", "Planos de captação Bronze, Prata e Ouro, conteúdo mensal, vídeos avulsos, StoryMaker, design e sites.", SERVICOS)
    pagina("portfolio.html", "Portfólio | XM Produções", "Jogadas que já fizemos: vídeos, fotos, eventos, design e sites.", PORTFOLIO)
    pagina("sobre.html", "Sobre | XM Produções", "XM vem de Xeque-Mate. Conheça a história e o time da XM Produções.", SOBRE)
    pagina("contato.html", "Contato | XM Produções", "Fale com a XM Produções pelo WhatsApp. Atendemos Indaiatuba, Campinas e região.", CONTATO)
