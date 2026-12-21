# lidercoberturas.com.br

Site estático da Lider Coberturas (galpões infláveis e estruturados). Sem WordPress, sem banco de dados: só HTML, CSS e um JS pequeno.

## Como editar

Todo o conteúdo fica em `_fonte/gerar.py` (textos, telefones, menu, páginas). Depois de editar:

```bash
python3 _fonte/gerar.py      # precisa do Pillow (pip install pillow)
```

O comando reescreve os `index.html` de cada pasta, o `sitemap.xml`, o `robots.txt` e o `llms.txt`.
Estilo: `assets/css/site.css`. Interações (menu, ampliar fotos, formulário → WhatsApp): `assets/js/site.js`.

Para ver no computador: `python3 -m http.server 8000` e abra http://localhost:8000

## Publicação

Publique a raiz do repositório em qualquer hospedagem estática (a pasta `_fonte` pode ficar de fora).
Configure a hospedagem para usar `404.html` como página de erro.

## Fotos

As fotos em `assets/img/fotos/` são fotos reais do cliente (pasta "Material Enviado pelo Cliente" no Drive),
tratadas para deixar a lona limpa e o branco correto, sem alterar o formato do galpão. Não usar fotos com pessoas da equipe.

## O que foi mantido do site antigo

- Mesmas URLs (`/galpoes/`, `/estruturados/`, `/assistencia-tecnica/`, `/projetos/`, `/contato/`, artigos, `/lp/`, `/whatsapp/`).
- URLs antigas que deixaram de existir redirecionam para a página certa.
- Rastreamento: Google Tag Manager `GTM-KRJ3JRZK`, Google Ads `AW-999777572`, Pixel da Meta `1532816907877309`
  (carregados depois da página abrir, para não deixar o site lento). A `/lp/` dispara a conversão `AW-16693767236`.
