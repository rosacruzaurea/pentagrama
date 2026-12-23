"""Static, script-free Lectio redirect; never accepts a visitor-provided target."""
from html import escape
from content_search import content_security_policy

DESTINATION = 'https://lectio.apppentagramapublicacoes.workers.dev/'


def render(base):
    """Keep the destination fixed across production and subpath previews."""
    base = escape(base, quote=True)
    destination = escape(DESTINATION, quote=True)
    return f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{content_security_policy()}">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex,follow">
<title>Lectio | Pentagrama</title>
<meta name="description" content="Acesse o Lectio pelo endereço da biblioteca digital.">
<link rel="canonical" href="{destination}">
<meta http-equiv="refresh" content="0; url={destination}">
<link rel="stylesheet" href="{base}/assets/styles.css">
</head><body>
<main class="reading about" id="conteudo">
<p class="eyebrow">PENTAGRAMA PUBLICAÇÕES</p>
<h1>Lectio</h1>
<p>Você será direcionado para a biblioteca digital Lectio.</p>
<p>Se o redirecionamento não ocorrer, use o link abaixo.</p>
<p><a class="button" href="{destination}" rel="noreferrer">Acessar o Lectio</a></p>
<p><a href="{base}/">Voltar ao site Pentagrama</a></p>
</main></body></html>
'''
