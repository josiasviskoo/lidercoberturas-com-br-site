#!/usr/bin/env python3
"""Gera as páginas estáticas do site da Lider Coberturas.

Uso:  python3 _fonte/gerar.py
Todas as páginas usam o mesmo cabeçalho/rodapé definidos aqui. Edite o
conteúdo neste arquivo e rode o comando de novo; os arquivos index.html de
cada pasta são reescritos.
"""
from __future__ import annotations

import json
from datetime import date
from html import escape
from pathlib import Path
from urllib.parse import quote

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://lidercoberturas.com.br"
HOJE = date.today().isoformat()

# ---------------------------------------------------------------- dados reais
EMPRESA = {
    "nome": "Lider Coberturas e Galpões Infláveis",
    "fixo": "(16) 2316-0207",  # usado nos botões "Ligar"
    "fixo_link": "tel:+551623160207",
    "fixo2": "(16) 2316-0191",
    "fixo2_link": "tel:+551623160191",
    "celular": "(16) 98176-0035",
    "celular_link": "tel:+5516981760035",
    "whats_numero": "5516981760035",
    "email": "contato@lidercoberturas.com.br",
    "rua": "R. Antônio Donatoni, 453",
    "bairro": "Distrito Industrial",
    "cidade": "Ibaté",
    "uf": "SP",
    "cep": "14815-000",
    "instagram": "https://www.instagram.com/lider.coberturas/",
    "facebook": "https://www.facebook.com/L%C3%8DDER-Coberturas-186657471512672/",
    "mapa": "https://www.google.com/maps/search/?api=1&query="
    + quote("Rua Antônio Donatoni, 453 - Distrito Industrial, Ibaté - SP, 14815-000"),
}
MSG_WHATS = "Olá, Everton! Vim pelo site da Lider Coberturas e gostaria de um orçamento. Meu nome é "
WHATS = f"https://wa.me/{EMPRESA['whats_numero']}?text={quote(MSG_WHATS)}"

# Rastreamento que já existia no site antigo (mantido para não perder dados).
GTM = "GTM-KRJ3JRZK"
PIXEL = "1532816907877309"
ADS = "AW-999777572"

MENU = [
    ("/", "Início"),
    ("/galpoes/", "Galpão Inflável"),
    ("/estruturados/", "Galpão Estruturado"),
    ("/assistencia-tecnica/", "Assistência 24h"),
    ("/projetos/", "Obras"),
    ("/contato/", "Contato"),
]

# ---------------------------------------------------------------- ícones
def icone(nome: str) -> str:
    d = {
        "whats": '<svg viewBox="0 0 32 32" aria-hidden="true" fill="currentColor"><path d="M16.04 3C8.86 3 3.03 8.82 3.03 16c0 2.3.6 4.53 1.74 6.5L3 29l6.68-1.75A12.96 12.96 0 0 0 16.04 29C23.2 29 29 23.18 29 16S23.2 3 16.04 3zm0 23.62c-2.02 0-3.99-.54-5.71-1.57l-.41-.24-3.96 1.04 1.06-3.86-.27-.4a10.6 10.6 0 0 1-1.63-5.6c0-5.86 4.78-10.63 10.66-10.63 5.86 0 10.62 4.77 10.62 10.64 0 5.86-4.77 10.62-10.36 10.62zm5.83-7.96c-.32-.16-1.89-.93-2.18-1.04-.3-.1-.5-.16-.72.16-.21.32-.82 1.03-1.01 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.59a9.6 9.6 0 0 1-1.78-2.2c-.19-.32-.02-.5.14-.65.14-.15.32-.37.48-.56.16-.19.21-.32.32-.53.1-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55h-.61c-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66s1.15 3.09 1.3 3.3c.17.21 2.26 3.45 5.47 4.84.76.33 1.36.53 1.83.68.77.24 1.47.21 2.02.13.62-.09 1.89-.77 2.16-1.52.27-.74.27-1.38.19-1.52-.08-.13-.29-.21-.61-.37z"/></svg>',
        "tel": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
        "email": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
        "mapa": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
        "relogio": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
        "raio": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 3 14h9l-1 8 10-12h-9l1-8z"/></svg>',
        "cifrao": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 1v22M17 5H9.5a3.5 3.5 0 0 0 0 7h5a3.5 3.5 0 0 1 0 7H6"/></svg>',
        "base": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18M5 21V11l7-6 7 6v10"/><path d="M9 21v-6h6v6"/></svg>',
        "modulos": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M17.5 14v7M14 17.5h7"/></svg>',
        "caminhao": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 3h15v13H1zM16 8h4l3 3v5h-7z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>',
        "escudo": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
        "sol": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
        "ferramenta": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></svg>',
        "brasil": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/></svg>',
        "menu": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
        "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
    }
    return d[nome]


def botao_whats(texto="Chamar no WhatsApp", classe="botao-amarelo") -> str:
    return (f'<a class="botao {classe}" href="{WHATS}" target="_blank" rel="noopener" data-whats>'
            f'{icone("whats")}{texto}</a>')


def botao_ligar(texto=None, classe="botao-preto", numero="fixo") -> str:
    texto = texto or f"Ligar {EMPRESA[numero]}"
    return f'<a class="botao {classe}" href="{EMPRESA[numero + "_link"]}">{icone("tel")}{texto}</a>'


_TAM: dict[str, tuple[int, int]] = {}


def tamanho(nome: str) -> tuple[int, int]:
    if nome not in _TAM:
        from PIL import Image
        with Image.open(RAIZ / "assets/img/fotos" / f"{nome}.webp") as im:
            _TAM[nome] = im.size
    return _TAM[nome]


def foto(nome: str, alt: str, classe: str = "", prioridade: bool = False, tamanhos="(max-width: 920px) 100vw, 50vw") -> str:
    larg, alt_px = tamanho(nome)
    carregar = 'fetchpriority="high"' if prioridade else 'loading="lazy" decoding="async"'
    return (f'<img src="/assets/img/fotos/{nome}-800.webp" '
            f'srcset="/assets/img/fotos/{nome}-800.webp 800w, /assets/img/fotos/{nome}.webp 1600w" '
            f'sizes="{tamanhos}" alt="{escape(alt)}" width="{larg}" height="{alt_px}" {carregar}'
            f'{f" class={chr(34)}{classe}{chr(34)}" if classe else ""}>')


# ---------------------------------------------------------------- layout
def cabecalho(atual: str) -> str:
    itens = "".join(
        f'<a href="{url}"{" aria-current=\"page\"" if url == atual else ""}>{nome}</a>' for url, nome in MENU
    )
    return f"""
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<div class="topo">
  <div class="container">
    <div class="topo-itens">
      <span class="topo-cidade">Ibaté/SP · Atendemos todo o Brasil</span>
      <a class="topo-email" href="mailto:{EMPRESA['email']}">{EMPRESA['email']}</a>
    </div>
    <a href="{EMPRESA['celular_link']}"><strong>Assistência 24 horas:</strong> {EMPRESA['celular']}</a>
  </div>
</div>
<header class="cabecalho">
  <div class="container">
    <a class="logo" href="/" aria-label="Lider Coberturas, voltar ao início">
      <img src="/assets/img/logo-lider.svg" alt="Lider Coberturas" width="150" height="56">
    </a>
    <button class="botao-menu" type="button" aria-expanded="false" aria-controls="menu">{icone("menu")}Menu</button>
    <nav class="menu" id="menu" aria-label="Menu principal">{itens}</nav>
    {botao_whats("Pedir orçamento")}
  </div>
</header>"""


def rodape() -> str:
    e = EMPRESA
    return f"""
<footer class="rodape">
  <div class="container">
    <div class="rodape-grid">
      <div>
        <a class="logo" href="/"><img src="/assets/img/logo-lider-branco.svg" alt="Lider Coberturas" width="170" height="64" loading="lazy"></a>
        <p>Confecção, venda, locação e assistência técnica de galpões infláveis e estruturados. Projetos sob medida para todo o Brasil.</p>
      </div>
      <div>
        <h3>Fale com a gente</h3>
        <ul>
          <li><a href="{WHATS}" target="_blank" rel="noopener" data-whats>WhatsApp {e['celular']}</a></li>
          <li><a href="{e['fixo_link']}">Telefone {e['fixo']}</a></li>
          <li><a href="{e['fixo2_link']}">Telefone {e['fixo2']}</a></li>
          <li><a href="{e['celular_link']}">Assistência 24h {e['celular']}</a></li>
          <li><a href="mailto:{e['email']}">{e['email']}</a></li>
        </ul>
      </div>
      <div>
        <h3>Páginas</h3>
        <ul>
          <li><a href="/galpoes/">Galpão inflável</a></li>
          <li><a href="/estruturados/">Galpão estruturado</a></li>
          <li><a href="/assistencia-tecnica/">Assistência técnica</a></li>
          <li><a href="/projetos/">Obras realizadas</a></li>
          <li><a href="/noticias/">Dicas e notícias</a></li>
          <li><a href="/contato/">Contato</a></li>
        </ul>
      </div>
      <div>
        <h3>Endereço</h3>
        <p>{e['rua']}<br>{e['bairro']}<br>{e['cidade']}/{e['uf']} · CEP {e['cep']}</p>
        <p><a href="{e['mapa']}" target="_blank" rel="noopener">Ver no mapa →</a></p>
        <p><a href="{e['instagram']}" target="_blank" rel="noopener">Instagram</a> · <a href="{e['facebook']}" target="_blank" rel="noopener">Facebook</a></p>
      </div>
    </div>
    <div class="rodape-base">
      <span>© {date.today().year} Lider Coberturas. Todos os direitos reservados.</span>
      <span><a href="/politica-de-privacidade/">Política de privacidade</a> · Desenvolvido por <a href="https://viskoo.com.br" target="_blank" rel="noopener">Viskoo</a></span>
    </div>
  </div>
</footer>
<a class="whats-flutuante" href="{WHATS}" target="_blank" rel="noopener" data-whats aria-label="Conversar no WhatsApp">{icone("whats")}WhatsApp</a>
<div class="barra-fixa">
  {botao_ligar("Ligar", "botao-contorno-claro")}
  {botao_whats("WhatsApp")}
</div>
<dialog class="visor" aria-label="Foto ampliada">
  <button class="visor-fechar" type="button">Fechar ✕</button>
  <img src="" alt="">
  <p></p>
</dialog>"""


RASTREIO = f"""
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
window.addEventListener('load',function(){{setTimeout(function(){{
 (function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');
 var g=document.createElement('script');g.async=true;g.src='https://www.googletagmanager.com/gtag/js?id={ADS}';document.head.appendChild(g);
 gtag('js',new Date());gtag('config','{ADS}');
 !function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
 fbq('init','{PIXEL}');fbq('track','PageView');
}},1500);}});
</script>"""


def pagina(url: str, titulo: str, descricao: str, corpo: str, menu_atual: str | None = None,
           schema: list | None = None, imagem: str = "/assets/img/fotos/compartilhar.jpg",
           pre_carregar: str | None = None) -> None:
    menu_atual = menu_atual if menu_atual is not None else url
    canonico = SITE + url
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or []))
    preload = (f'<link rel="preload" as="image" href="/assets/img/fotos/{pre_carregar}-800.webp" '
               f'imagesrcset="/assets/img/fotos/{pre_carregar}-800.webp 800w, /assets/img/fotos/{pre_carregar}.webp 1600w" imagesizes="100vw">'
               if pre_carregar else "")
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(titulo)}</title>
<meta name="description" content="{escape(descricao)}">
<link rel="canonical" href="{canonico}">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Lider Coberturas">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(descricao)}">
<meta property="og:url" content="{canonico}">
<meta property="og:image" content="{SITE}{imagem}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/lexend-latin.woff2" as="font" type="font/woff2" crossorigin>
{preload}
<link rel="stylesheet" href="/assets/css/site.css">
{ld}
</head>
<body>
{cabecalho(menu_atual)}
<main id="conteudo">
{corpo}
</main>
{rodape()}
<script src="/assets/js/site.js" defer></script>
{RASTREIO}
</body>
</html>
"""
    destino = RAIZ / url.strip("/") / "index.html" if url != "/" else RAIZ / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    if url != "/404/":  # a 404 é servida em qualquer endereço: mantém caminhos absolutos
        html = relativo(html, url)
    destino.write_text(html, encoding="utf-8")
    PAGINAS.append(url)


import re as _re


def relativo(html: str, url: str) -> str:
    """Troca caminhos "/..." por relativos, para o site abrir também direto do arquivo (file://)."""
    prof = len([p for p in url.strip("/").split("/") if p])
    pre = "../" * prof

    def caminho(c: str) -> str:
        if not c.startswith("/") or c.startswith("//"):
            return c
        r = pre + c.lstrip("/")
        return r or "./"

    def attr(m):
        nome, valor = m.group(1), m.group(2)
        if nome in ("srcset", "imagesrcset"):
            valor = ", ".join(" ".join([caminho(x.split()[0])] + x.split()[1:]) for x in valor.split(","))
        else:
            valor = caminho(valor)
        return f'{nome}="{valor}"'

    html = _re.sub(r'\b(href|src|srcset|imagesrcset|data-grande|poster)="([^"]*)"', attr, html)
    return _re.sub(r'url=(/[^"]*)"', lambda m: "url=" + caminho(m.group(1)) + '"', html)


PAGINAS: list[str] = []


def redirecionar(de: str, para: str) -> None:
    destino = RAIZ / de.strip("/") / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(relativo(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><title>Lider Coberturas</title>
<link rel="canonical" href="{SITE}{para}"><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url={para}"></head>
<body><p>Esta página mudou de lugar. <a href="{para}">Clique aqui para continuar</a>.</p></body></html>
""", de), encoding="utf-8")


def hero_pagina(etiqueta: str, titulo: str, texto: str, img: str, alt: str, migalha: str) -> str:
    return f"""
<section class="hero hero-pagina">
  <div class="hero-img">{foto(img, alt, prioridade=True, tamanhos="100vw")}</div>
  <div class="arco" aria-hidden="true"></div>
  <div class="container">
    <p class="migalhas"><a href="/">Início</a> › {migalha}</p>
    <span class="selo">{etiqueta}</span>
    <h1>{titulo}</h1>
    <p class="lead">{texto}</p>
    <div class="botoes">{botao_whats()}{botao_ligar(classe="botao-contorno-claro")}</div>
  </div>
</section>"""


def chamada_final(titulo="Vamos conversar sobre o seu galpão?",
                  texto="Conte o que você precisa guardar e onde. A gente analisa o terreno e monta um projeto sob medida, sem compromisso.") -> str:
    return f"""
<section class="secao secao-amarela chamada">
  <div class="container">
    <h2>{titulo}</h2>
    <p>{texto}</p>
    <div class="botoes">{botao_whats(classe="botao-preto")}{botao_ligar(classe="botao-contorno")}</div>
  </div>
</section>"""


def vantagem(ic: str, titulo: str, texto: str) -> str:
    return f'<div class="vantagem"><div class="icone">{icone(ic)}</div><h3>{titulo}</h3><p>{texto}</p></div>'


VANTAGENS = [
    ("cifrao", "Não agrega IPTU", "Galpão inflável e estruturado não é construção de alvenaria, por isso não aumenta o IPTU do terreno."),
    ("base", "Sem fundação", "Não precisa de alicerce. Basta o piso estar nivelado para fazer a instalação."),
    ("raio", "Montagem rápida", "O galpão inflável é montado em até 1.000 m² por dia. Fica pronto para uso muito antes de uma obra comum."),
    ("modulos", "Aumenta ou diminui", "Montado em módulos: dá para aumentar ou diminuir o tamanho quando a sua necessidade mudar."),
    ("caminhao", "Muda de lugar", "Se a empresa mudar de endereço, o galpão é desmontado rapidamente e vai junto."),
    ("escudo", "Mais barato que alvenaria", "Melhor relação custo x benefício para armazenagem, com garantia e manutenção de baixo custo."),
]

PERGUNTAS = [
    ("O que é um galpão inflável?",
     "<p>É um armazém feito de lona especial que fica em pé com ar. Um motor (insuflador) sopra ar o tempo todo entre as camadas da lona, mantendo a cúpula firme. Não tem estrutura de ferro, por isso o espaço interno é 100% livre.</p>"),
    ("E se faltar energia elétrica?",
     "<p>O armazém completo vem com motor a diesel de emergência. Se a energia cair, o motor reserva mantém o galpão inflado. O gerador de energia é opcional e cobrado à parte.</p>"),
    ("Qual o tamanho do galpão?",
     "<p>Os galpões infláveis têm de 20 a 40 metros de frente, altura central de até 14 metros e o comprimento que você precisar. Cada projeto é feito sob medida.</p>"),
    ("Quanto tempo dura?",
     "<p>A vida útil do galpão inflável é de aproximadamente oito anos. A lona tem tratamento contra raios UV/IV, fungos e mofo.</p>"),
    ("Caminhão e empilhadeira conseguem entrar?",
     "<p>Sim. O galpão tem eclusa de acesso para empilhadeiras, caminhões e carretas, além de porta para acesso manual.</p>"),
    ("Precisa fazer obra ou fundação?",
     "<p>Não. Galpões infláveis e estruturados dispensam fundação. Basta o piso estar nivelado para a instalação.</p>"),
    ("Vocês alugam ou só vendem?",
     "<p>Fazemos as duas coisas: confecção e venda direta, e também locação. A gente explica as opções e indica a melhor para o seu caso.</p>"),
    ("Vocês atendem na minha cidade?",
     "<p>Sim. A Lider Coberturas atende em todo o Brasil. Nossa equipe técnica viaja por terra ou de avião, conforme a urgência.</p>"),
]


def bloco_perguntas(lista=PERGUNTAS) -> str:
    itens = "".join(f'<details><summary>{p}</summary><div class="resposta">{r}</div></details>' for p, r in lista)
    return f'<div class="perguntas">{itens}</div>'


def schema_perguntas(lista=PERGUNTAS) -> dict:
    import re
    return {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": p,
                        "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", r)}} for p, r in lista],
    }


SCHEMA_EMPRESA = {
    "@context": "https://schema.org",
    "@type": "LocalBusiness",
    "@id": SITE + "/#empresa",
    "name": "Lider Coberturas",
    "legalName": EMPRESA["nome"],
    "description": "Confecção, venda, locação e assistência técnica 24 horas de galpões e armazéns infláveis e estruturados, sob medida, em todo o Brasil.",
    "url": SITE + "/",
    "logo": SITE + "/assets/img/logo-lider.svg",
    "image": SITE + "/assets/img/fotos/compartilhar.jpg",
    "telephone": ["+55-16-2316-0207", "+55-16-2316-0191"],
    "email": EMPRESA["email"],
    "address": {"@type": "PostalAddress", "streetAddress": EMPRESA["rua"], "addressLocality": EMPRESA["cidade"],
                "addressRegion": EMPRESA["uf"], "postalCode": EMPRESA["cep"], "addressCountry": "BR"},
    "areaServed": {"@type": "Country", "name": "Brasil"},
    "contactPoint": [{"@type": "ContactPoint", "telephone": "+55-16-98176-0035", "contactType": "technical support",
                      "hoursAvailable": "Mo-Su 00:00-23:59", "availableLanguage": "Portuguese"}],
    "sameAs": [EMPRESA["instagram"], EMPRESA["facebook"]],
}


def galeria(itens: list[tuple[str, str]], largos: tuple[int, ...] = ()) -> str:
    html = []
    for i, (nome, legenda) in enumerate(itens):
        cls = ' class="largo"' if i in largos else ""
        html.append(
            f'<figure{cls}><button type="button" data-grande="/assets/img/fotos/{nome}.webp" aria-label="Ampliar foto: {escape(legenda)}">'
            f'{foto(nome, legenda, tamanhos="(max-width: 640px) 100vw, 33vw")}</button><figcaption>{legenda}</figcaption></figure>')
    return f'<div class="galeria">{"".join(html)}</div>'


# ================================================================= PÁGINAS
def inicio() -> None:
    corpo = f"""
<section class="hero">
  <div class="hero-img">{foto("video-home-capa", "Vista aérea de uma usina em meio à plantação", prioridade=True, tamanhos="100vw")}
    <video class="hero-video" data-src="/assets/video/galpao-inflavel-home.mp4" muted loop playsinline preload="none" aria-hidden="true" tabindex="-1"></video></div>
  <button class="hero-pausa" type="button" hidden>Pausar vídeo</button>
  <div class="arco" aria-hidden="true"></div>
  <div class="container">
    <span class="selo">{icone("relogio").replace('<svg', '<svg width="18" height="18"')} Assistência técnica 24 horas</span>
    <h1>Galpões <span>infláveis</span> e estruturados sob medida</h1>
    <p class="lead">Mais espaço para guardar sua safra ou seus produtos, com montagem rápida, sem fundação e sem IPTU.</p>
    <div class="botoes">{botao_whats()}{botao_ligar(classe="botao-contorno-claro")}</div>
  </div>
</section>

<section class="secao secao-creme">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">O que você procura?</span>
      <h2>Escolha uma opção para saber mais</h2>
    </div>
    <div class="escolha">
      <a class="cartao" href="/galpoes/">
        {foto("galpao-inflavel-lateral", "Galpão inflável branco em formato de cúpula alongada", tamanhos="(max-width: 640px) 100vw, 33vw")}
        <div class="cartao-corpo"><h3>Galpão inflável</h3><p>Lona que fica em pé com ar. Sem ferro, com todo o espaço livre por dentro. Montagem de até 1.000 m² por dia.</p><span class="cartao-link">Ver galpão inflável</span></div>
      </a>
      <a class="cartao" href="/estruturados/">
        {foto("galpao-estruturado", "Galpão estruturado com treliças metálicas e cobertura em lona branca", tamanhos="(max-width: 640px) 100vw, 33vw")}
        <div class="cartao-corpo"><h3>Galpão estruturado</h3><p>Estrutura de aço carbono com lona de alta durabilidade, para grandes áreas de armazenagem.</p><span class="cartao-link">Ver galpão estruturado</span></div>
      </a>
      <a class="cartao" href="/assistencia-tecnica/">
        {foto("galpao-inflavel-entrada", "Entrada de galpão inflável com porta e motor de emergência", tamanhos="(max-width: 640px) 100vw, 33vw")}
        <div class="cartao-corpo"><h3>Assistência técnica 24h</h3><p>Equipe pronta para atender em todo o Brasil, a qualquer hora, por terra ou de avião.</p><span class="cartao-link">Ver assistência</span></div>
      </a>
    </div>
  </div>
</section>

<section class="secao secao-preta">
  <div class="container">
    <div class="numeros">
      <div class="numero"><strong>1.000 m²</strong><span>montados por dia</span></div>
      <div class="numero"><strong>até 14 m</strong><span>de altura no centro</span></div>
      <div class="numero"><strong>≈ 8 anos</strong><span>de vida útil da lona</span></div>
      <div class="numero"><strong>24 horas</strong><span>de assistência técnica</span></div>
    </div>
  </div>
</section>

<section class="secao">
  <div class="container duas-colunas">
    <div class="foto-recortada">{foto("galpao-inflavel-interno", "Interior de galpão inflável vazio, com arcos de lona e piso amplo")}</div>
    <div>
      <span class="etiqueta">Quem somos</span>
      <h2>A Lider Coberturas cuida de tudo, do projeto à assistência</h2>
      <p>Atuando na área de armazenagem, a Lider Coberturas faz a <strong>confecção, venda, locação e assistência técnica</strong> de galpões e armazéns infláveis e estruturados.</p>
      <p>Fazemos projetos sob medida para cada cliente, com estudo completo e análise do terreno onde o galpão vai ser instalado, considerando a finalidade e as características da obra.</p>
      <ul class="lista-check">
        <li>Venda direta, com preço competitivo de mercado</li>
        <li>Equipe de montagem própria e treinada</li>
        <li>Todas as garantias do produto mantidas</li>
      </ul>
      {botao_whats("Falar com a Lider")}
    </div>
  </div>
</section>

<section class="secao secao-creme">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Vantagens</span>
      <h2>Por que escolher um galpão inflável ou estruturado?</h2>
      <p>Comparado a um barracão de alvenaria, você economiza tempo, dinheiro e ainda ganha flexibilidade.</p>
    </div>
    <div class="vantagens">{"".join(vantagem(*v) for v in VANTAGENS)}</div>
  </div>
</section>

<section class="secao">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Para quem é</span>
      <h2>Serve para guardar quase tudo</h2>
      <p>Ideal para armazenamento temporário ou permanente de:</p>
    </div>
    <ul class="setores">
      <li>Grãos e safras</li><li>Fertilizantes</li><li>Alimentos</li><li>Madeira</li><li>Cargas portuárias</li>
      <li>Embalagens</li><li>Vestuário</li><li>Calçados</li><li>Máquinas e insumos</li><li>Indústrias</li>
    </ul>
  </div>
</section>

<section class="secao secao-preta">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Como funciona</span>
      <h2>Do primeiro contato ao galpão pronto</h2>
      <p>Simples e sem complicação. A gente acompanha você em cada etapa.</p>
    </div>
    <ol class="passos">
      <li class="passo"><h3>Você chama</h3><p>Pelo WhatsApp ou telefone, conte o que precisa guardar e onde.</p></li>
      <li class="passo"><h3>Análise do terreno</h3><p>Estudamos o local e a finalidade da obra.</p></li>
      <li class="passo"><h3>Projeto sob medida</h3><p>Você recebe o projeto e o orçamento, para comprar ou alugar.</p></li>
      <li class="passo"><h3>Montagem e suporte</h3><p>Nossa equipe monta e dá assistência 24 horas.</p></li>
    </ol>
  </div>
</section>

<section class="secao">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Obras reais</span>
      <h2>Galpões que já montamos</h2>
      <p>Fotos reais de galpões da Lider Coberturas. Toque na foto para ampliar.</p>
    </div>
    {galeria([
        ("galpao-inflavel-industria", "Galpão inflável instalado em área industrial"),
        ("galpao-inflavel-interno-arcos", "Por dentro: vão livre, sem colunas"),
        ("galpao-inflavel-vista-superior", "Vista de cima do galpão inflável"),
        ("galpoes-inflaveis-entrada-amarela", "Galpões infláveis com entradas amarelas"),
        ("galpao-inflavel-entrada", "Porta de acesso e motor de emergência"),
        ("galpao-estruturado-lateral", "Galpão estruturado com lona"),
    ])}
    <p style="margin-top:2rem"><a class="botao botao-contorno" href="/projetos/">Ver todas as obras</a></p>
  </div>
</section>

<section class="secao secao-creme">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Dúvidas</span>
      <h2>Perguntas frequentes</h2>
      <p>Toque na pergunta para ver a resposta.</p>
    </div>
    {bloco_perguntas()}
  </div>
</section>
{chamada_final()}
"""
    pagina("/", "Galpões Infláveis e Estruturados sob Medida | Lider Coberturas",
           "Galpões e armazéns infláveis e estruturados para armazenagem de grãos, safras e produtos. Venda, locação e assistência técnica 24h em todo o Brasil. Ibaté/SP.",
           corpo, schema=[SCHEMA_EMPRESA, schema_perguntas()], pre_carregar="video-home-capa")


def galpoes() -> None:
    corpo = hero_pagina("Galpão inflável", "Galpões e armazéns infláveis",
                        "Mantido em pé por um insuflador de ar, é a forma mais rápida e econômica de ganhar espaço para armazenar.",
                        "galpao-inflavel-lateral", "Galpão inflável branco de cúpula alongada visto de cima", "Galpão inflável") + f"""
<section class="secao">
  <div class="container duas-colunas">
    <div>
      <span class="etiqueta">Como funciona</span>
      <h2>Lona inflada, sem estrutura de ferro</h2>
      <p>O galpão inflável é um equipamento de <strong>montagem instantânea</strong> com lona inflada. O que mantém o galpão de pé é a entrada constante de ar entre as lonas, feita por um motor elétrico, com motor a diesel de reserva para quando faltar energia.</p>
      <p>Como não tem colunas nem estruturas metálicas, <strong>o vão livre é 100% aproveitável</strong> para estocagem e empilhamento.</p>
      <ul class="lista-check">
        <li>Armazenamento temporário de colheitas e safras</li>
        <li>Estocagem de alimentos, fertilizantes, madeira e cargas portuárias</li>
        <li>Embalagens, vestuário, calçados e muito mais</li>
      </ul>
      {botao_whats("Pedir orçamento")}
    </div>
    <div class="foto-recortada">{foto("galpao-inflavel-interno-arcos", "Interior do galpão inflável com arcos de lona e vão livre")}</div>
  </div>
</section>

<section class="secao secao-preta" id="video">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Vídeo</span>
      <h2>Veja o galpão inflável por fora e por dentro</h2>
    </div>
    <video class="video-galpao" controls playsinline preload="none" width="1280" height="720" poster="/assets/img/fotos/video-galpao-capa.webp" aria-label="Vídeo do galpão inflável da Lider Coberturas, por fora e por dentro">
      <source src="/assets/video/galpao-inflavel.mp4" type="video/mp4">
      <a href="/assets/video/galpao-inflavel.mp4">Assistir ao vídeo do galpão inflável</a>
    </video>
  </div>
</section>

<section class="secao secao-creme">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Ficha técnica</span>
      <h2>Características do galpão inflável</h2>
    </div>
    <table class="ficha">
      <tr><th>Tamanho</th><td>De 20 a 40 metros de frente, altura central de até 14 metros e o comprimento que você precisar</td></tr>
      <tr><th>Montagem</th><td>Instantânea: até 1.000 m² por dia</td></tr>
      <tr><th>Fundação</th><td>Não precisa de fundação, amarrações ou estruturas metálicas. Basta piso nivelado</td></tr>
      <tr><th>Material</th><td>Tecido sintético com tratamento químico contra raios UV/IV, fungos e mofo, com bloqueador solar</td></tr>
      <tr><th>Segurança</th><td>Lona auto-extinguível: não propaga chamas</td></tr>
      <tr><th>Ventilação</th><td>Renovação constante do ar</td></tr>
      <tr><th>Energia de emergência</th><td>Armazém completo com motor a diesel de emergência</td></tr>
      <tr><th>Acesso</th><td>Eclusa de acesso para empilhadeiras, caminhões e carretas, e sistema de acesso manual</td></tr>
      <tr><th>Iluminação</th><td>Iluminação interna (opcional)</td></tr>
      <tr><th>Vida útil</th><td>Aproximadamente oito anos</td></tr>
      <tr><th>Manutenção</th><td>Custo baixo de manutenção</td></tr>
    </table>
  </div>
</section>

<section class="secao">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Vantagens</span>
      <h2>Por que vale a pena</h2>
    </div>
    <div class="vantagens">{"".join(vantagem(*v) for v in VANTAGENS)}</div>
  </div>
</section>

<section class="secao secao-creme">
  <div class="container">
    <div class="titulo-secao"><span class="etiqueta">Fotos reais</span><h2>Galpões infláveis da Lider</h2></div>
    {galeria([
        ("galpao-inflavel-vista-aerea", "Galpão inflável ao lado de barracão"),
        ("galpao-inflavel-entrada", "Porta de acesso e motor de emergência"),
        ("galpao-inflavel-interno", "Interior amplo e livre"),
        ("galpao-inflavel-com-eclusa", "Galpão inflável com eclusa amarela"),
        ("galpao-inflavel-industria", "Instalado em área industrial"),
        ("galpoes-inflaveis-entrada-amarela", "Dois galpões infláveis lado a lado"),
    ])}
  </div>
</section>
{chamada_final("Quer um galpão inflável?", "Diga o tamanho aproximado e o que vai guardar. Mandamos um orçamento sob medida, para comprar ou alugar.")}
"""
    pagina("/galpoes/", "Galpão Inflável: Armazém Inflável sob Medida | Lider Coberturas",
           "Galpões e armazéns infláveis de 20 a 40 m de frente e até 14 m de altura. Montagem de 1.000 m² por dia, sem fundação, sem IPTU. Venda e locação.",
           corpo)


def estruturados() -> None:
    corpo = hero_pagina("Galpão estruturado", "Galpões estruturados de aço e lona",
                        "Projetados sob medida para grandes áreas de armazenagem, com aço carbono e lona de alta durabilidade.",
                        "galpao-estruturado", "Galpão estruturado com treliças metálicas e cobertura em lona branca", "Galpão estruturado") + f"""
<section class="secao">
  <div class="container duas-colunas">
    <div class="foto-recortada">{foto("galpao-estruturado-interno", "Interior de galpão estruturado com treliças metálicas, cobertura em lona e vão livre")}</div>
    <div>
      <span class="etiqueta">O que é</span>
      <h2>Estrutura firme, montagem rápida</h2>
      <p>O galpão estruturado é feito de <strong>aço carbono e lona de alta qualidade</strong>, projetado para dimensões amplas de armazenagem.</p>
      <p>Assim como o inflável, é feito sob medida e montado rapidamente. É uma excelente escolha para armazenamento de colheitas, estocagem e empilhamento de safras, madeira, cargas portuárias e muito mais.</p>
      <h3>Venda direta</h3>
      <p>Nossos preços são competitivos com o mercado. Oferecemos a melhor qualidade e a última tecnologia a um custo justo, com equipe de montagem qualificada e todas as garantias do produto.</p>
      {botao_whats("Pedir orçamento")}
    </div>
  </div>
</section>

<section class="secao secao-creme">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Vantagens</span>
      <h2>Vantagens do galpão estruturado</h2>
    </div>
    <ul class="lista-check lista-colunas">
      <li>Projeto sob medida para armazenamento em geral</li>
      <li>Melhor relação custo x benefício para armazenagem</li>
      <li>Não agrega IPTU</li>
      <li>Não precisa de fundação: basta o piso nivelado</li>
      <li>Montado em módulos: pode aumentar ou diminuir a qualquer tempo</li>
      <li>Construção econômica em relação à alvenaria</li>
      <li>Pode mudar de endereço junto com a empresa</li>
      <li>Melhor aproveitamento da área e da altura para empilhamento</li>
    </ul>
  </div>
</section>

<section class="secao">
  <div class="container">
    <div class="titulo-secao">
      <span class="etiqueta">Comparativo</span>
      <h2>Inflável ou estruturado?</h2>
      <p>Os dois são feitos sob medida. Na dúvida, chame a gente que indicamos o melhor para o seu caso.</p>
    </div>
    <div class="tabela-rolagem">
    <table class="comparativo">
      <thead><tr><th></th><th class="destaque">Galpão inflável</th><th>Galpão estruturado</th></tr></thead>
      <tbody>
        <tr><th>Como fica em pé</th><td class="destaque">Ar soprado entre as lonas</td><td>Estrutura de aço carbono</td></tr>
        <tr><th>Espaço interno</th><td class="destaque">Vão 100% livre, sem colunas</td><td>Dimensões amplas</td></tr>
        <tr><th>Montagem</th><td class="destaque">Até 1.000 m² por dia</td><td>Rápida, em módulos</td></tr>
        <tr><th>Fundação</th><td class="destaque">Não precisa</td><td>Não precisa</td></tr>
        <tr><th>IPTU</th><td class="destaque">Não agrega</td><td>Não agrega</td></tr>
      </tbody>
    </table>
    </div>
  </div>
</section>
{chamada_final("Quer um galpão estruturado?", "Conte o tamanho da área e o que vai armazenar. Fazemos o projeto sob medida.")}
"""
    pagina("/estruturados/", "Galpão Estruturado de Aço e Lona sob Medida | Lider Coberturas",
           "Galpões estruturados de aço carbono e lona de alta durabilidade, sob medida para grandes áreas de armazenagem. Sem fundação, sem IPTU, venda direta.",
           corpo)


def assistencia() -> None:
    corpo = hero_pagina("Assistência técnica 24h", "Assistência técnica 24 horas, em todo o Brasil",
                        "Qualquer problema com o seu galpão, a gente atende. Dia e noite, todos os dias.",
                        "galpao-inflavel-entrada", "Porta de acesso de galpão inflável com motor de emergência azul", "Assistência técnica") + f"""
<section class="secao">
  <div class="container duas-colunas">
    <div>
      <span class="etiqueta">Sempre de prontidão</span>
      <h2>Tranquilidade para você, segurança para a sua safra</h2>
      <p>A Lider Coberturas conta com <strong>equipe de técnicos capacitados e equipamentos de última geração</strong>, o que faz da Lider uma empresa completa no setor de armazenagem.</p>
      <p>Atendemos em todo o Brasil, <strong>24 horas por dia</strong>, pelo telefone, WhatsApp, e-mail e site.</p>
      <p>O deslocamento dos técnicos é feito <strong>por via aérea ou terrestre</strong>, com agilidade, para levar tranquilidade ao cliente em situações de emergência.</p>
      <p><strong>Conte com a Lider Coberturas, líder no mercado!</strong></p>
    </div>
    <div class="canais">
      <a class="canal" href="{EMPRESA['celular_link']}"><span class="icone">{icone("tel")}</span><span><small>Assistência 24 horas (ligação)</small><strong>{EMPRESA['celular']}</strong></span></a>
      <a class="canal" href="{WHATS}" target="_blank" rel="noopener" data-whats><span class="icone">{icone("whats")}</span><span><small>WhatsApp</small><strong>{EMPRESA['celular']}</strong></span></a>
      <a class="canal" href="{EMPRESA['fixo_link']}"><span class="icone">{icone("tel")}</span><span><small>Telefone do escritório</small><strong>{EMPRESA['fixo']}</strong></span></a>
      <a class="canal" href="{EMPRESA['fixo2_link']}"><span class="icone">{icone("tel")}</span><span><small>Telefone do escritório</small><strong>{EMPRESA['fixo2']}</strong></span></a>
      <a class="canal" href="mailto:{EMPRESA['email']}"><span class="icone">{icone("email")}</span><span><small>E-mail</small><strong>{EMPRESA['email']}</strong></span></a>
    </div>
  </div>
</section>

<section class="secao secao-creme">
  <div class="container">
    <div class="vantagens">
      {vantagem("relogio", "24 horas por dia", "Plantão todos os dias, inclusive fins de semana e feriados.")}
      {vantagem("brasil", "Todo o Brasil", "Atendemos clientes em qualquer estado, por terra ou de avião.")}
      {vantagem("ferramenta", "Montagem e manutenção", "Equipe própria e treinada, mantendo todas as garantias do produto.")}
    </div>
  </div>
</section>
{chamada_final("Precisa de assistência agora?", "Ligue para o plantão 24 horas ou mande uma mensagem no WhatsApp.")}
"""
    pagina("/assistencia-tecnica/", "Assistência Técnica 24h para Galpões Infláveis | Lider Coberturas",
           "Assistência técnica 24 horas para galpões infláveis e estruturados em todo o Brasil. Técnicos capacitados, deslocamento por via aérea ou terrestre.",
           corpo)


def projetos() -> None:
    corpo = hero_pagina("Obras realizadas", "Nossas obras",
                        "Fotos reais de galpões infláveis e estruturados montados pela Lider Coberturas.",
                        "galpao-inflavel-industria", "Vista aérea de galpão inflável em área industrial", "Obras") + f"""
<section class="secao">
  <div class="container">
    <div class="titulo-secao"><span class="etiqueta">Galpões infláveis</span><h2>Galpões infláveis</h2><p>Toque na foto para ampliar.</p></div>
    {galeria([
        ("galpao-inflavel-vista-aerea", "Galpão inflável ao lado de barracão"),
        ("galpao-inflavel-lateral", "Cúpula alongada, vista lateral"),
        ("galpao-inflavel-vista-superior", "Vista de cima"),
        ("galpao-inflavel-industria", "Em área industrial"),
        ("galpao-inflavel-entrada", "Porta de acesso e motor de emergência"),
        ("galpao-inflavel-interno", "Interior com vão livre"),
        ("galpao-inflavel-interno-arcos", "Arcos internos"),
        ("galpoes-inflaveis-entrada-amarela", "Galpões com entradas amarelas"),
        ("galpao-inflavel-com-eclusa", "Galpão com eclusa de acesso"),
    ])}
  </div>
</section>
<section class="secao secao-creme">
  <div class="container">
    <div class="titulo-secao"><span class="etiqueta">Galpões estruturados</span><h2>Galpões estruturados</h2></div>
    {galeria([
        ("galpao-estruturado-interno", "Interior de galpão estruturado"),
        ("galpao-estruturado-lateral", "Galpão estruturado com lona"),
    ])}
  </div>
</section>
{chamada_final()}
"""
    pagina("/projetos/", "Obras e Projetos de Galpões Infláveis | Lider Coberturas",
           "Veja fotos reais de galpões infláveis e estruturados montados pela Lider Coberturas.", corpo)


def contato() -> None:
    e = EMPRESA
    corpo = f"""
<section class="hero hero-pagina">
  <div class="arco" aria-hidden="true"></div>
  <div class="container">
    <p class="migalhas"><a href="/">Início</a> › Contato</p>
    <span class="selo">Contato</span>
    <h1>Fale com a Lider Coberturas</h1>
    <p class="lead">Escolha o jeito mais fácil para você. O WhatsApp é o caminho mais rápido.</p>
  </div>
</section>
<section class="secao secao-creme">
  <div class="container contato-grid">
    <div>
      <h2>Nossos contatos</h2>
      <div class="canais">
        <a class="canal" href="{WHATS}" target="_blank" rel="noopener" data-whats><span class="icone">{icone("whats")}</span><span><small>WhatsApp (toque para abrir)</small><strong>{e['celular']}</strong></span></a>
        <a class="canal" href="{e['fixo_link']}"><span class="icone">{icone("tel")}</span><span><small>Telefone (toque para ligar)</small><strong>{e['fixo']}</strong></span></a>
        <a class="canal" href="{e['fixo2_link']}"><span class="icone">{icone("tel")}</span><span><small>Telefone (toque para ligar)</small><strong>{e['fixo2']}</strong></span></a>
        <a class="canal" href="{e['celular_link']}"><span class="icone">{icone("relogio")}</span><span><small>Assistência 24 horas</small><strong>{e['celular']}</strong></span></a>
        <a class="canal" href="mailto:{e['email']}"><span class="icone">{icone("email")}</span><span><small>E-mail</small><strong>{e['email']}</strong></span></a>
        <a class="canal" href="{e['mapa']}" target="_blank" rel="noopener"><span class="icone">{icone("mapa")}</span><span><small>Endereço (toque para ver no mapa)</small><strong>{e['rua']} · {e['bairro']} · {e['cidade']}/{e['uf']}</strong></span></a>
        <a class="canal" href="{e['instagram']}" target="_blank" rel="noopener"><span class="icone">{icone("instagram")}</span><span><small>Instagram</small><strong>@lider.coberturas</strong></span></a>
      </div>
    </div>
    <form class="formulario" id="form-orcamento" novalidate>
      <h2>Pedir orçamento</h2>
      <p>Preencha e toque no botão. Sua mensagem abre pronta no WhatsApp.</p>
      <div class="campo"><label for="f-nome">Seu nome</label><input id="f-nome" name="nome" autocomplete="name" required></div>
      <div class="campo"><label for="f-empresa">Empresa ou fazenda (opcional)</label><input id="f-empresa" name="empresa" autocomplete="organization"></div>
      <div class="campo"><label for="f-cidade">Cidade e estado</label><input id="f-cidade" name="cidade" autocomplete="address-level2" placeholder="Ex.: Ibaté/SP"></div>
      <div class="campo"><label for="f-tipo">O que você precisa?</label>
        <select id="f-tipo" name="tipo">
          <option>Galpão inflável</option><option>Galpão estruturado</option><option>Locação de galpão</option>
          <option>Assistência técnica</option><option>Ainda não sei, quero orientação</option>
        </select></div>
      <div class="campo"><label for="f-msg">Conte um pouco (tamanho, o que vai guardar)</label><textarea id="f-msg" name="mensagem"></textarea></div>
      <button class="botao botao-amarelo" type="submit" style="width:100%">{icone("whats")}Enviar pelo WhatsApp</button>
      <p class="ajuda">Prefere e-mail? Escreva para <a href="mailto:{e['email']}">{e['email']}</a>.</p>
    </form>
  </div>
</section>
"""
    pagina("/contato/", "Contato e Orçamento | Lider Coberturas",
           f"Peça seu orçamento de galpão inflável ou estruturado. WhatsApp {e['celular']}, telefones {e['fixo']} e {e['fixo2']}, Ibaté/SP. Atendemos todo o Brasil.",
           corpo, schema=[SCHEMA_EMPRESA])


ARTIGOS = [
    {
        "slug": "o-que-sao-galpoes-inflaveis-e-estruturados",
        "titulo": "O que são Galpões Infláveis e Estruturados",
        "data": "2019-06-27",
        "resumo": "Veja o que é cada um, as vantagens, as funcionalidades e onde encontrá-los.",
        "img": ("galpao-inflavel-interno-arcos", "Interior de galpão inflável"),
        "corpo": """
<p>Você sabe o que são galpões infláveis e estruturados? Veja aqui o que é cada um, as vantagens, as funcionalidades e particularidades de ambos e onde encontrá-los.</p>
<h2>O que são Galpões Infláveis</h2>
<p>O galpão inflável é um equipamento de montagem instantânea com lona inflada e, por isso, não necessita de estruturas de ferro. O que mantém o galpão inflado de pé é a entrada constante de ar entre as lonas, feita por um motor movido a energia elétrica, ou a diesel no caso de falta de energia.</p>
<h2>Quais as vantagens do Galpão Inflável</h2>
<p>Entre as vantagens estão o custo baixo de manutenção e os vãos livres 100% aproveitáveis, além de dispensar amarrações ou estruturas metálicas. A renovação de ar é constante, e a vida útil chega a aproximadamente 8 anos. As lonas são feitas de tecido sintético com tratamentos químicos contra raios UV/IV, fungos e mofo.</p>
<p>Os galpões infláveis também possuem eclusas de acesso para empilhadeiras, caminhões e carretas, além de um sistema de acesso manual. Por possuir bloqueador solar e ser auto-extinguível (não propaga chamas), a segurança também é um diferencial.</p>
<h2>O que são Estruturados</h2>
<p>O estruturado é projetado para dimensões amplas de armazenagem, de aço carbono e lona de alta qualidade. Pela montagem rápida de ambos, são excelentes escolhas para armazenamento temporário de colheitas, estocagem e empilhamento de safras de alimentos, madeira, cargas portuárias e muitos outros.</p>
<h2>Por que optar por Galpão Inflável ou Estruturado</h2>
<p>Tanto os galpões infláveis quanto os estruturados são feitos sob medida, para atender as necessidades de cada cliente. O diferencial de ambos está na relação custo x benefício e no fato de não agregarem IPTU. Além disso, ambos dispensam fundação: basta o piso nivelado para a instalação. A construção econômica em relação à alvenaria e a mobilidade em caso de mudança de endereço também são pontos positivos.</p>
<h2>Onde encontrar</h2>
<p>A Lider Coberturas é referência em soluções de armazenamento com galpões infláveis e estruturados. Com equipe de montagem especializada e suporte 24h em todo o país, oferecemos a melhor qualidade e a última tecnologia do mercado a custo competitivo, mantendo todas as garantias de nossos produtos.</p>
""",
    },
    {
        "slug": "galpoes-inflaveis-e-estruturados-auxiliam-na-flexibilidade-das-safras",
        "titulo": "Galpões Infláveis e Estruturados auxiliam na flexibilidade das safras",
        "data": "2019-09-05",
        "resumo": "Construir ou contratar? Entenda por que a armazenagem flexível faz diferença na safra.",
        "img": ("galpao-inflavel-industria", "Galpão inflável em área industrial"),
        "corpo": """
<p>Flexibilidade é um termo importante para as safras. A agilidade de produção e as flutuações do mercado são fatores determinantes para uma boa temporada, da mesma forma que a capacidade de estocagem precisa ser flexível, como os galpões infláveis e estruturados.</p>
<h2>O que é melhor: construir ou contratar?</h2>
<p>Hoje existem quatro opções para a estocagem de safras: galpões próprios de alvenaria, contratação de estocagem externa, galpões infláveis e galpões estruturados.</p>
<p>A primeira opção tem a única vantagem de poder ser de qualquer tamanho. Porém, galpões de alvenaria não podem ser desmontados e ficam com espaço ocioso em períodos de menor produção, além do alto valor de investimento e da demora para ficarem prontos.</p>
<p>Já os galpões infláveis e estruturados têm agilidade na montagem, além da praticidade para montar, desmontar, aumentar ou diminuir o galpão ao longo do tempo. O tempo de resposta rápido para qualquer alteração na armazenagem impacta diretamente na economia.</p>
<p>Além disso, a variação no volume de produção ao longo do tempo é incerta. Em anos de pouca safra, o galpão de alvenaria fica com área ociosa em parte do ano, e esse ativo continua se depreciando.</p>
<h2>Outras vantagens</h2>
<p>A locação de galpões infláveis e estruturados também traz economia nas despesas da empresa, já que eles não agregam IPTU.</p>
<p>Em comparação com a locação de armazéns externos, a economia também é grande. Em momentos de pico, às vezes é preciso segurar o produto esperando um preço melhor. Contratar armazenagem externa gera custos altos, além do frete, o que deixa de existir com galpões infláveis e estruturados.</p>
<h2>Como contratar</h2>
<p>A Lider Coberturas é referência em armazenamento inflável e estruturado. Com equipe de montagem especializada e suporte 24h em todo o país, oferecemos qualidade e tecnologia a custo competitivo, mantendo todas as garantias dos nossos produtos.</p>
""",
    },
]


def noticias() -> None:
    cards = "".join(f"""
<a class="cartao" href="/{a['slug']}/">
  {foto(a['img'][0], a['img'][1], tamanhos="(max-width: 640px) 100vw, 50vw")}
  <div class="cartao-corpo"><h3>{a['titulo']}</h3><p>{a['resumo']}</p><span class="cartao-link">Ler artigo</span></div>
</a>""" for a in ARTIGOS)
    corpo = f"""
<section class="hero hero-pagina">
  <div class="arco" aria-hidden="true"></div>
  <div class="container">
    <p class="migalhas"><a href="/">Início</a> › Dicas e notícias</p>
    <span class="selo">Dicas e notícias</span>
    <h1>Aprenda sobre armazenagem</h1>
    <p class="lead">Artigos simples para ajudar você a escolher o melhor galpão.</p>
  </div>
</section>
<section class="secao secao-creme"><div class="container"><div class="lista-noticias">{cards}</div></div></section>
{chamada_final()}
"""
    pagina("/noticias/", "Dicas e Notícias sobre Armazenagem | Lider Coberturas",
           "Artigos sobre galpões infláveis e estruturados, armazenagem de safras e dicas para escolher o melhor galpão.", corpo)

    for a in ARTIGOS:
        data_br = "/".join(reversed(a["data"].split("-")))
        corpo = f"""
<section class="hero hero-pagina">
  <div class="arco" aria-hidden="true"></div>
  <div class="container">
    <p class="migalhas"><a href="/">Início</a> › <a href="/noticias/">Dicas e notícias</a></p>
    <h1>{a['titulo']}</h1>
  </div>
</section>
<section class="secao">
  <article class="container artigo">
    <p class="data">Publicado em {data_br}</p>
    {foto(a['img'][0], a['img'][1], tamanhos="(max-width: 820px) 100vw, 780px")}
    {a['corpo']}
    <div class="botoes" style="margin-top:2rem">{botao_whats("Pedir orçamento")}{botao_ligar()}</div>
  </article>
</section>
"""
        schema = {"@context": "https://schema.org", "@type": "Article", "headline": a["titulo"],
                  "datePublished": a["data"], "image": f"{SITE}/assets/img/fotos/{a['img'][0]}.webp",
                  "author": {"@type": "Organization", "name": "Lider Coberturas"},
                  "publisher": {"@id": SITE + "/#empresa"}}
        pagina(f"/{a['slug']}/", f"{a['titulo']} | Lider Coberturas", a["resumo"], corpo,
               menu_atual="", schema=[schema])


def privacidade() -> None:
    corpo = """
<section class="hero hero-pagina">
  <div class="arco" aria-hidden="true"></div>
  <div class="container"><p class="migalhas"><a href="/">Início</a> › Política de privacidade</p><h1>Política de privacidade</h1></div>
</section>
<section class="secao"><article class="container artigo">
<p>Na Lider Coberturas seus dados pessoais estão guardados e protegidos.</p>
<p>Este documento visa registrar ao Titular como é o tratamento de seus dados pessoais, em conformidade com a Lei nº 13.709/18 – Lei Geral de Proteção de Dados Pessoais (LGPD).</p>
<p>Esclareceremos a seguir a forma que coletamos, usamos, armazenamos e tratamos os dados pessoais do Titular.</p>
<h2>Dados pessoais</h2>
<p>A Lider Coberturas realiza o tratamento dos seguintes dados pessoais do Titular:</p>
<ul>
<li>Nome completo;</li><li>Data de nascimento;</li><li>Número, dados e imagem da Carteira de Identidade (RG);</li>
<li>Número, dados e imagem do Cadastro de Pessoas Físicas (CPF);</li><li>Número, dados e imagem da Carteira Nacional de Habilitação (CNH);</li>
<li>Estado civil;</li><li>Certidão de Nascimento ou Casamento;</li><li>Comprovante de endereço completo;</li>
<li>Números de telefone, WhatsApp e endereços de e-mail;</li><li>Comunicação, verbal e escrita, mantida entre o Titular e a Controladora.</li>
</ul>
<p>A Lider Coberturas apenas utiliza os dados inseridos pelo Titular com a intenção de obter a prestação dos serviços ofertados, como por exemplo: análise de crédito, confecção de contratos, divulgação de material através de e-mail e redes sociais.</p>
<h2>Finalidades do tratamento dos dados</h2>
<ul>
<li>Possibilitar que a Lider Coberturas identifique e entre em contato com o Titular para fins de relacionamento comercial.</li>
<li>Possibilitar que a Lider Coberturas elabore contratos comerciais e emita cobranças contra o Titular.</li>
<li>Possibilitar que a Lider Coberturas envie ou forneça ao Titular seus serviços.</li>
<li>Possibilitar que a Lider Coberturas estruture, teste, promova e faça propaganda de serviços, personalizados ou não ao perfil do Titular.</li>
</ul>
<h2>Compartilhamento de dados</h2>
<p>Quando necessário, a Lider Coberturas compartilhará os dados pessoais do Titular com empresas do mesmo grupo, parceiros com quem podemos desenvolver promoções e ações conjuntas, empresas de avaliação de crédito, autoridades policiais e órgãos governamentais, sempre observando os princípios e as garantias estabelecidas pela Lei nº 13.709/18.</p>
<h2>Segurança dos dados</h2>
<p>A Lider Coberturas responsabiliza-se pela manutenção de medidas de segurança, técnicas e administrativas aptas a proteger os dados pessoais de acessos não autorizados e de situações acidentais ou ilícitas de destruição, perda, alteração, comunicação ou qualquer forma de tratamento inadequado ou ilícito.</p>
<p>Em conformidade ao artigo 48 da Lei nº 13.709/18, a Lider Coberturas comunicará ao Titular e à Autoridade Nacional de Proteção de Dados (ANPD) a ocorrência de incidente de segurança que possa acarretar risco ou dano relevante ao Titular.</p>
<h2>Término do tratamento dos dados</h2>
<p>A Lider Coberturas poderá manter e tratar os dados pessoais do Titular durante todo o período em que forem pertinentes ao alcance das finalidades listadas neste termo. Dados pessoais anonimizados, sem possibilidade de associação ao indivíduo, poderão ser mantidos por período indefinido.</p>
<p>O Titular poderá solicitar via e-mail ou correspondência à Lider Coberturas, a qualquer momento, que sejam eliminados os dados pessoais não anonimizados do Titular, exceto nos casos em que a utilização dos dados seja essencial para a manutenção dos negócios entabulados entre o Titular e a Lider Coberturas e, ainda, na necessidade de guarda em decorrência de exigência das legislações brasileiras (Código Tributário Nacional, Lei n. 8.245/91, entre outras).</p>
<h2>Cookies e ferramentas de medição</h2>
<p>Este site usa ferramentas do Google e da Meta (Facebook) para medir visitas e a eficiência dos anúncios. Elas podem usar cookies no seu navegador.</p>
<p>Contato: <a href="mailto:contato@lidercoberturas.com.br">contato@lidercoberturas.com.br</a></p>
</article></section>
"""
    pagina("/politica-de-privacidade/", "Política de Privacidade | Lider Coberturas",
           "Como a Lider Coberturas coleta, usa e protege os seus dados pessoais, conforme a LGPD.", corpo, menu_atual="")


def landing() -> None:
    """Página de anúncios (/lp/), com a conversão do Google Ads que já existia."""
    corpo = f"""
<section class="hero">
  <div class="hero-img">{foto("galpao-inflavel-lateral", "Galpão inflável branco da Lider Coberturas", prioridade=True, tamanhos="100vw")}</div>
  <div class="arco" aria-hidden="true"></div>
  <div class="container">
    <span class="selo">Galpões sob medida</span>
    <h1>Mais espaço, <span>menos custos</span></h1>
    <p class="lead">Galpões infláveis com montagem rápida e fácil, instalados onde você precisar. Para armazenar produtos agrícolas, realizar eventos ou criar um espaço de trabalho temporário.</p>
    <div class="botoes">{botao_whats()}{botao_ligar(classe="botao-contorno-claro")}</div>
  </div>
</section>
<section class="secao secao-creme">
  <div class="container">
    <div class="vantagens">{"".join(vantagem(*v) for v in VANTAGENS)}</div>
  </div>
</section>
<section class="secao">
  <div class="container">
    <div class="titulo-secao"><span class="etiqueta">Fotos reais</span><h2>Galpões da Lider Coberturas</h2></div>
    {galeria([
        ("galpao-inflavel-vista-aerea", "Galpão inflável ao lado de barracão"),
        ("galpao-inflavel-interno", "Interior com vão livre"),
        ("galpao-inflavel-industria", "Em área industrial"),
    ])}
  </div>
</section>
{chamada_final()}
<script>window.LIDER_CONVERSAO='AW-16693767236/qGo6COzYrdAZEMTYmpg-';</script>
"""
    pagina("/lp/", "Galpões Infláveis e Coberturas | Lider Coberturas",
           "Galpões infláveis sob medida: mais espaço, menos custos. Montagem rápida, sem fundação e sem IPTU. Fale no WhatsApp.",
           corpo, menu_atual="", pre_carregar="galpao-inflavel-lateral")


def whatsapp() -> None:
    destino = RAIZ / "whatsapp" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(relativo(f"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Abrindo o WhatsApp | Lider Coberturas</title><meta name="robots" content="noindex">
<link rel="stylesheet" href="/assets/css/site.css">
<script>
!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','{PIXEL}');fbq('track','PageView');fbq('track','WhatsApp Redirect Page');
setTimeout(function(){{window.location.href="{WHATS}";}},1500);
</script></head>
<body><main class="secao chamada"><div class="container">
<img src="/assets/img/logo-lider.svg" alt="Lider Coberturas" width="180" height="68" style="margin:0 auto 2rem">
<h1>Abrindo o WhatsApp…</h1>
<p>Se não abrir sozinho, toque no botão abaixo.</p>
<div class="botoes">{botao_whats("Abrir o WhatsApp")}</div>
<p style="margin-top:1.5rem">{EMPRESA['celular']}</p>
</div></main></body></html>
""", "/whatsapp/"), encoding="utf-8")


def pagina_404() -> None:
    corpo = f"""
<section class="secao chamada">
  <div class="container">
    <span class="etiqueta">Página não encontrada</span>
    <h1>Ops! Esta página não existe</h1>
    <p>Ela pode ter mudado de lugar. Use os botões abaixo para continuar.</p>
    <div class="botoes"><a class="botao botao-preto" href="/">Ir para o início</a>{botao_whats()}</div>
  </div>
</section>"""
    pagina("/404/", "Página não encontrada | Lider Coberturas", "Página não encontrada.", corpo, menu_atual="")
    (RAIZ / "404" / "index.html").rename(RAIZ / "404.html")
    (RAIZ / "404").rmdir()
    PAGINAS.remove("/404/")


def extras() -> None:
    urls = "".join(f"<url><loc>{SITE}{u}</loc><lastmod>{HOJE}</lastmod></url>" for u in PAGINAS if u != "/lp/")
    (RAIZ / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
        encoding="utf-8")
    (RAIZ / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /whatsapp/\nDisallow: /lp/\n\nSitemap: {SITE}/sitemap.xml\n",
                                     encoding="utf-8")
    (RAIZ / "llms.txt").write_text(f"""# Lider Coberturas

> Empresa de Ibaté/SP especializada em confecção, venda, locação e assistência técnica 24h de galpões e armazéns infláveis e estruturados, sob medida, com atendimento em todo o Brasil.

- Galpão inflável: lona inflada por insuflador, sem estrutura metálica; 20 a 40 m de frente, altura central até 14 m, comprimento sob medida; montagem de até 1.000 m² por dia; vida útil aproximada de 8 anos; motor a diesel de emergência; eclusa para caminhões, carretas e empilhadeiras; lona com tratamento UV/IV, antifungo e auto-extinguível.
- Galpão estruturado: aço carbono e lona de alta durabilidade, sob medida para grandes áreas.
- Ambos: sem fundação (basta piso nivelado), não agregam IPTU, montados em módulos.
- Contato: WhatsApp e assistência 24h {EMPRESA['celular']}; telefones {EMPRESA['fixo']} e {EMPRESA['fixo2']}; {EMPRESA['email']}; {EMPRESA['rua']}, {EMPRESA['bairro']}, {EMPRESA['cidade']}/{EMPRESA['uf']}, CEP {EMPRESA['cep']}.

## Páginas
- [Galpão inflável]({SITE}/galpoes/)
- [Galpão estruturado]({SITE}/estruturados/)
- [Assistência técnica 24h]({SITE}/assistencia-tecnica/)
- [Obras]({SITE}/projetos/)
- [Contato]({SITE}/contato/)
""", encoding="utf-8")


def main() -> None:
    inicio(); galpoes(); estruturados(); assistencia(); projetos(); contato(); noticias()
    privacidade(); landing(); whatsapp(); pagina_404()
    # URLs antigas do WordPress que deixaram de existir
    for de, para in {
        "/home/": "/", "/formulario-tecnico/": "/contato/", "/newsletter/": "/contato/",
        "/categoria/noticias/": "/noticias/", "/vantagens-comprovadas/": "/",
        "/assistencia-tecnica-24-horas/": "/assistencia-tecnica/",
        "/tecnologia-de-ponta-e-precos-competitivos-com-o-mercado/": "/",
        "/onde-quer-que-voce-esteja/": "/assistencia-tecnica/",
    }.items():
        redirecionar(de, para)
    extras()
    print(f"{len(PAGINAS)} páginas geradas.")


if __name__ == "__main__":
    main()
