#!/usr/bin/env python3
"""Build the Brazilian Portuguese pages under /pt-br/ from scripts/pt_br/*.py.

    python3 scripts/pt_br/build.py && python3 scripts/apply_dark.py pt-br/
    # then i18n_hreflang.py and seo_registry.py, both twice (the first pass only registers new pages)

Scope is deliberate: only pages whose Portuguese search term was confirmed.
This is not a mirror of the English site. Rules enforced here:
  * body links go to /pt-br/ pages that exist, or to external sources;
  * self canonical, lang=pt-BR; hreflang is written by scripts/i18n_hreflang.py
    from scripts/data/i18n.json, which this script keeps in step;
  * the language switch is a plain link, never a redirect."""
import html, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from guides_more import PAGES as GUIDES, SECTIONS
from tools import CALC
ROOT = Path(__file__).resolve().parents[2]
SITE, PRE, DATE = "https://www.fishcareai.com", "/pt-br", "2026-12-12"
ALL = [CALC] + GUIDES
e = lambda s: html.escape(s, quote=True)
NAV = [(f"{PRE}/", "Início"), (CALC["path"], "Calculadora de litros"), ("/guides/how-to-cycle-a-fish-tank/", "Ciclagem"),
       ("/guides/ich-treatment/", "Íctio"), (f"{PRE}/#guias", "Todos os guias")]
NAV = [(h if h.startswith(PRE) else PRE + h, t) for h, t in NAV]
CARDS = {
 CALC["path"]: "Digite as medidas em cm e veja o volume total, os litros úteis e o peso da água.",
 "/guides/how-to-cycle-a-fish-tank/": "Passo a passo sem peixes, calculadora de amônia e tabela semana a semana.",
 "/guides/cloudy-aquarium-water/": "Branca, verde, cinza ou amarelada: o que cada cor indica e como resolver.",
 "/guides/ich-treatment/": "Cronograma de tratamento dos pontos brancos e quando é seguro parar.",
 "/guides/betta-fish-care/tank-mates/": "20 espécies separadas pelos litros do aquário, com as que você deve evitar.",
}
CARDS.update({p["path"]: p["card"] for p in GUIDES if "card" in p})
CSS = (Path(__file__).resolve().parent / "pt-br.css").read_text()

def ld(o): return '<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace("</", "<\\/") + "</script>"

def head(p, url, blocks, ads):
    img = SITE + p["image"]
    return f"""<!DOCTYPE html>
<html lang="pt-BR" data-global-chrome="false"{' data-content-page="true"' if ads else ''} data-cms-sync="off">
<head>
<meta charset="utf-8"/>
<link href="/favicon.svg" rel="icon" type="image/svg+xml"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{e(p['title'])}</title>
<meta name="description" content="{e(p['description'])}"/>
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"/>
<link rel="canonical" href="{url}"/>
<meta property="og:type" content="{'website' if p.get('kind') else 'article'}"/>
<meta property="og:site_name" content="FishCare AI"/>
<meta property="og:title" content="{e(p['title'])}"/>
<meta property="og:description" content="{e(p['description'])}"/>
<meta property="og:url" content="{url}"/>
<meta property="og:image" content="{img}"/>
<meta name="twitter:card" content="summary_large_image"/>
{chr(10).join(ld(b) for b in blocks)}
<link rel="preconnect" href="https://fonts.googleapis.com"/><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin/>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&amp;family=Plus+Jakarta+Sans:wght@400;500;600;700;800&amp;display=swap"/>
<style>{CSS}</style>
<link rel="stylesheet" href="/assets/fc-clearwater.css?v=20261212"/>
<script defer src="/assets/site-compliance.js?v=20261219"></script>
</head>
"""

def nav(cur, en):
    links = "".join(f'<a class="nl{" act" if h == cur else ""}" href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == cur else ""}>{t}</a>' for h, t in NAV)
    return f"""<nav class="nb fishcare-global-nav" aria-label="Menu principal"><a class="brand" href="{PRE}/" aria-label="FishCare AI, início"><img class="fishcare-logo-img" src="/assets/fishcare-logo.svg" alt="FishCare AI" width="142" height="36"></a><div class="nlinks" id="pt-nav">{links}<a class="nl lang" href="{en}" hreflang="en" lang="en">English</a></div><button type="button" class="hbg" aria-label="Abrir menu" aria-controls="pt-nav" aria-expanded="false"><span></span><span></span><span></span></button></nav>
"""
NAVJS = "(function(){var b=document.querySelector('.hbg'),n=document.getElementById('pt-nav');b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false');b.setAttribute('aria-label',o?'Fechar menu':'Abrir menu');});})();"

def footer():
    links = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV[1:])
    legal = "".join(f'<a href="{h}" hreflang="en">{t}</a>' for h, t in [("/about/", "Sobre"), ("/contact/", "Contato"), ("/editorial-policy/", "Política editorial"), ("/privacy/", "Privacidade"), ("/terms/", "Termos"), ("/disclaimer/", "Aviso legal"), ("/image-credits/", "Créditos das imagens")])
    return f"""<footer class="ft" data-global-footer="1"><div class="con"><p class="ft-about"><strong>FishCare AI</strong> Guias e ferramentas gratuitas para cuidar do seu aquário.</p><nav class="ft-links" aria-label="Páginas em português">{links}</nav><nav class="legal-links" aria-label="Informações legais (em inglês)"><span>Em inglês:</span>{legal}</nav><div class="ftb">© 2026 EverTrend LLC. Todos os direitos reservados.</div></div></footer>
"""

BY = {p["path"]: p for p in ALL}
def grid(paths): return '<div class="pt-cards">' + "".join(f'<a class="pt-card" href="{PRE}{x}"><strong>{e(BY[x]["crumb"])}</strong><span>{e(CARDS[x])}</span></a>' for x in paths) + "</div>"
def cards(cur):
    """Same section first, then the setup basics; six at most."""
    own = next(s for _, s in SECTIONS if cur in s)
    return grid([x for x in dict.fromkeys(own + SECTIONS[0][1]) if x != cur][:6])

def date_br(p):
    y, m, d = p.get("date", DATE).split("-")
    return f"{int(d)} de dezembro de {y}" if m == "12" else sys.exit("date_br: add month " + m)

def page(p):
    url = SITE + PRE + p["path"]
    org = {"@type": "Organization", "name": "FishCare AI", "url": SITE + "/"}
    blocks = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE}{PRE}/"},
        {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": url}]}]
    if p.get("kind") == "tool":
        blocks.append({"@context": "https://schema.org", "@type": "WebApplication", "name": p["h1"], "url": url, "description": p["description"], "inLanguage": "pt-BR", "applicationCategory": "UtilityApplication", "operatingSystem": "Web", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "BRL"}, "publisher": org})
    else:
        blocks.append({"@context": "https://schema.org", "@type": "Article", "headline": p["h1"], "description": p["description"], "inLanguage": "pt-BR", "datePublished": p.get("date", DATE), "dateModified": p.get("date", DATE), "image": SITE + p["image"], "mainEntityOfPage": url,
            "author": {"@type": "Organization", "name": "Equipe editorial FishCare AI", "url": SITE + "/editorial-policy/"},
            "publisher": {**org, "logo": {"@type": "ImageObject", "url": SITE + "/assets/fishcare-logo.svg"}}})
    blocks.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "pt-BR", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]})
    faq = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in p["faq"])
    refs = ('<h2 id="fontes">Fontes</h2><ul>' + "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{e(t)}</a></li>' for t, u in p["refs"]) + "</ul>") if p["refs"] else ""
    toc = "".join(f'<a href="#{i}">{e(t)}</a>' for i, t in p["toc"])
    lede = f'<p>{e(p["lede"])}</p>' if p.get("lede") else ""
    out = head(p, url, blocks, True) + "<body>\n" + nav(PRE + p["path"], p["path"]) + f"""<main>
<section class="guide-hero"><div class="con">
<div class="breadcrumb"><a href="{PRE}/">Início</a><span>/</span><span>{e(p['crumb'])}</span></div>
<div class="tag">{p['tag']}</div>
<h1>{e(p['h1'])}</h1>
{lede}<div class="guide-meta">{"".join(f"<span>{m}</span>" for m in p['meta'])}<span>Atualizado em {date_br(p)}</span></div>
</div></section>
<div class="artlay"><article class="artc">{p['body']}
<h2 id="faq">Perguntas frequentes</h2>{faq}
<h2 id="metodo">Como conferimos esta página</h2><p>{e(p['method'])}</p>
{refs}
<h2 id="veja">Veja também</h2>{cards(p['path'])}
</article>
<aside class="sidebar"><div class="toc"><p class="sb-h">Nesta página</p>{toc}</div></aside></div>
</main>
""" + footer() + f"<script>{NAVJS}</script>\n" + (f"<script>{p['script']}</script>\n" if p.get("script") else "") + "</body>\n</html>\n"
    return out

HOME = {"title": "FishCare AI em português: guias e calculadora de aquário", "kind": "home", "path": "/",
        "description": "Guias de aquarismo em português e calculadora de litros: ciclagem, algas, betta, kinguio, oscar, acará-bandeira, acará-disco, molinésia e carpa koi.",
        "h1": "Cuide melhor do seu aquário", "image": "/assets/encyclopedia/real/betta-fish-wikimedia-real.jpg"}
def home():
    url = f"{SITE}{PRE}/"
    blocks = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": HOME["title"], "description": HOME["description"], "url": url, "inLanguage": "pt-BR",
               "hasPart": [{"@type": "WebPage", "name": p["h1"], "url": SITE + PRE + p["path"]} for p in ALL]}]
    return head(HOME, url, blocks, False) + "<body>\n" + nav(f"{PRE}/", "/") + f"""<main>
<section class="guide-hero"><div class="con"><div class="tag">🇧🇷 Em português</div><h1>{HOME['h1']}</h1>
<p>Guias diretos e ferramentas gratuitas para montar, manter e resolver problemas no aquário, com medidas em litros, centímetros e graus Celsius.</p></div></section>
<div class="pt-home con">
<h2 id="guias">O que você precisa resolver?</h2>{"".join(f"<h3>{e(t)}</h3>{grid(x)}" for t, x in SECTIONS)}
<h2>Vai montar o primeiro aquário?</h2>
<ol><li>Descubra quantos litros de água cabem de verdade na <a href="{PRE}{CALC['path']}">calculadora de litros do aquário</a>.</li>
<li>Siga o passo a passo de <a href="{PRE}/guides/how-to-set-up-a-fish-tank/">como montar um aquário</a> e faça a <a href="{PRE}/guides/how-to-cycle-a-fish-tank/">ciclagem do aquário</a> antes de comprar os peixes. Do zero, leva de 4 a 8 semanas.</li>
<li>Se a <a href="{PRE}/guides/cloudy-aquarium-water/">água ficar turva</a> no caminho, veja pela cor se é normal.</li>
<li>Escolha espécies que combinam. Se a ideia é ter um betta, veja <a href="{PRE}/guides/betta-fish-care/">como cuidar de peixe betta</a> e os <a href="{PRE}/guides/betta-fish-care/tank-mates/">peixes compatíveis</a>.</li>
<li>Faça quarentena dos peixes novos e aprenda a reconhecer o <a href="{PRE}/guides/ich-treatment/">íctio, a doença dos pontos brancos</a>.</li></ol>
<h2>Como escrevemos</h2>
<p>Cada guia mostra as fontes consultadas e separa o que vem de publicação técnica do que é prática comum entre aquaristas. Nosso conteúdo não substitui um veterinário.</p>
</div></main>
""" + footer() + f"<script>{NAVJS}</script>\n</body>\n</html>\n"

H1LINK = '<!--lang-switch--><a class="fc-lang" data-h1 href="{}" hreflang="pt-BR" lang="pt-BR" style="display:table;margin:.4rem 0;color:inherit;text-decoration:underline;font-size:.95rem">Português (BR)</a><!--/lang-switch-->'

def main():
    paths = {PRE + p["path"] for p in ALL} | {PRE + "/"}
    if sorted(x for _, s in SECTIONS for x in s) != sorted(p["path"] for p in ALL): sys.exit("SECTIONS must list every page exactly once")
    for p in ALL:
        if not (ROOT / p["image"].lstrip("/")).exists(): print("image not in this checkout:", p["image"])
    built = {PRE + "/": home(), **{PRE + p["path"]: page(p) for p in ALL}}
    for path, t in built.items():
        m = t[t.index("<main>"):t.index("</main>")]
        for h in re.findall(r'href="([^"]+)"', m):
            if h.startswith("/") and h not in paths: sys.exit(f"{path}: body link to a non-Portuguese page: {h}")
            if h.startswith("#") and f'id="{h[1:]}"' not in m: sys.exit(f"{path}: dead anchor {h}")
        if len(re.search("<title>(.*?)</title>", t)[1]) > 65: sys.exit(f"{path}: title too long")
        f = ROOT / path.strip("/") / "index.html"; f.parent.mkdir(parents=True, exist_ok=True)
        old = f.read_text() if f.exists() else ""
        keep = re.search(r"<!--i18n:-->.*?<!--/i18n-->\n?", old, re.S)
        f.write_text(t.replace("</head>", (keep.group(0) if keep else "") + "</head>", 1))
    cfgp = ROOT / "scripts/data/i18n.json"; cfg = json.loads(cfgp.read_text())
    cfg["locales"]["pt-BR"] = {"prefix": "pt-br", "hreflang": "pt-BR", "og_locale": "pt_BR", "name": "Português (Brasil)",
        "ui": {"home": "Início", "breadcrumb": "Trilha de navegação", "guides": "Guias", "tools": "Ferramentas", "faq": "Perguntas frequentes"}}
    for path in sorted(paths): cfg["alternates"].setdefault(path[len(PRE):], {})["pt-BR"] = path
    cfgp.write_text(json.dumps(cfg, ensure_ascii=False, indent=1) + "\n")
    # Plain language link in the header band of each English counterpart (the navbar is re-rendered by JS).
    for path in sorted(paths):
        f = ROOT / path[len(PRE):].strip("/") / "index.html"; t = f.read_text()
        cls = 'nl' if path == PRE + '/' else 'phero-badge' if '/tools/' in path else 'fc-lang'
        style = ' style="margin-left:auto"' if cls == 'fc-lang' else ''
        link = f'<!--lang-switch--><a class="{cls}" href="{path}" hreflang="pt-BR" lang="pt-BR"{style}>Português (BR)</a><!--/lang-switch-->'
        t2 = re.sub(r"<!--lang-switch-->.*?<!--/lang-switch-->", link, t, flags=re.S)
        if "<!--lang-switch-->" not in t:  # first build: put it under the H1, where every guide layout has room
            t2 = t.replace("</h1>", "</h1>" + H1LINK.format(path), 1)
        elif 'data-h1' in t: t2 = re.sub(r"<!--lang-switch-->.*?<!--/lang-switch-->", H1LINK.format(path), t, flags=re.S)
        if t2 != t: f.write_text(t2)
    print(len(built), "pages built")
if __name__ == "__main__": main()
