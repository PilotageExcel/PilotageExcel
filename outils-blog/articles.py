# Usage : python3 articles.py lots/AAAA-MM-JJ.py (relançable sans doublon)
import json,re,html,sys,os
ICI=os.path.dirname(os.path.abspath(__file__));R=os.path.join(ICI,'..','site','')
nb=lambda t:re.sub(r'(?<=[\w»)\d%€]) (?=[:;?!»€%])','\u00a0',re.sub(r'(?<=«) ','\u00a0',re.sub(r'(?<=\d) (?=\d{3}(?!\d))','\u00a0',t)))
def p(*a):return ''.join(f'<p>{x}</p>' for x in a)
def ul(*a):return '<ul>'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
def ol(*a):return '<ol>'+''.join(f'<li>{x}</li>' for x in a)+'</ol>'
def tb(h,*rows):return '<div class="tbl"><table><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in h)+'</tr></thead><tbody>'+''.join('<tr>'+''.join((f'<th scope="row">{c}</th>' if i==0 else f'<td>{c}</td>') for i,c in enumerate(r))+'</tr>' for r in rows)+'</tbody></table></div>'
def fig(k,alt,cap=''):return f'<figure class="schema"><img src="/assets/blog/{k}.webp" alt="{alt}" width="1200" height="760" loading="lazy" decoding="async">'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
def sec(t,*b,i=''):return f'<section{" id=%s%s%s"%(chr(34),i,chr(34)) if i else ""}><h2>{t}</h2>'+''.join(b)+'</section>'
F={'f01': ('Trésorerie', 'F01', '6 vidéos', '34,80 €'), 'f02': ('Marges', 'F02', '6 vidéos', '34,80 €'), 'f03': ('Compte de résultat', 'F03', '5 vidéos', '34,80 €'), 'f04': ('Rentabilité', 'F04', '8 vidéos', '46,80 €'), 'f05': ('Budget', 'F05', '8 vidéos', '46,80 €'), 'f06': ('Pilotage financier', 'F06', '12 vidéos', '82,80 €'), 'f07': ('Stocks', 'F07', '3 vidéos', '34,80 €'), 'f08': ('Coûts et prix', 'F08', '3 vidéos', '46,80 €'), 'f09': ('Délais clients', 'F09', '3 vidéos', '34,80 €'), 'f10': ("Chiffre d'affaires", 'F10', '3 vidéos', '46,80 €'), 'f11': ('Investissement', 'F11', '3 vidéos', '58,80 €'), 'f12': ('Croissance', 'F12', '3 vidéos', '58,80 €')}
K={'essentiel':('Essentiel','Pack_Essentiel_couverture','149 €'),'performance':('Performance','Pack_Performance_couverture','249 €'),'entrepreneur':('Entrepreneur Complet','Pack_Entrepreneur_Complet_couverture','349 €')}
def cards(pack,sect,pt,f,ft):
    a=K[pack];b=F[f];sl={'commerce':'Commerce','services':'Services'}[sect]
    return f'''<section class="offres"><h2>Pour aller plus loin</h2><div class="duo"><article><img src="/assets/blog/{a[1]}.webp" alt="Aperçu du pack Excel {a[0]}, avec des données fictives" width="800" height="600" loading="lazy" decoding="async"><div><p class="eyebrow">Pack Excel</p><h3>{a[0]} {sl}</h3><p>{pt}</p><p class="prix">{a[2]} TTC, paiement unique</p><a class="button" href="/{pack}-{sect}">Voir le pack</a></div></article><article class="form"><img src="/assets/formations/{b[1]}.webp" alt="" width="280" height="280" loading="lazy" decoding="async"><div><p class="eyebrow">Formation vidéo</p><h3>{b[0]}</h3><p>{ft}</p><p class="prix">{b[2]}, {b[3]} TTC</p><a class="button" href="/formations#{f}">Voir la formation</a></div></article></div></section>'''
def gift(pour,t):return f'<aside class="note cadeau"><h2>Votre pack Excel gratuit</h2><p>{t}</p><a class="button" href="/decouvrir/?pour={pour}&amp;utm_source=blog&amp;utm_medium=article">Recevoir mon pack Excel gratuit</a></aside>'
A=[];LIENS=()
exec(open(sys.argv[1]).read())
base=open(R+'blog-seuil-rentabilite-restaurant-excel.html').read()
foot=re.search(r'<footer>.*?</footer>',base,re.S).group(0);hd=re.search(r'<a class="skip".*?</header>',base,re.S).group(0)
blog=open(R+'blog.html').read()
T={m[1]:html.unescape(m[2]) for m in re.finditer(r'href="/blog-([a-z-]+)" tabindex.*?<h2>(.*?)</h2>',blog,re.S)};T.update({a['slug']:a['t'] for a in A})
cards_=''
for a in A:
    u='https://pilotageexcel.fr/blog-'+a['slug'];im=f'https://pilotageexcel.fr/assets/blog/{a["slug"]}.webp'
    e=lambda x:html.escape(x,quote=True)
    ld=[{"@context":"https://schema.org","@type":"Article","headline":a['t'],"description":a['d'],"datePublished":DATE,"dateModified":DATE,"mainEntityOfPage":u,"author":{"@type":"Organization","name":"PilotageExcel","url":"https://pilotageexcel.fr"},"publisher":{"@type":"Organization","name":"PilotageExcel","url":"https://pilotageexcel.fr"},"image":[im],"inLanguage":"fr"},{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Blog","item":"https://pilotageexcel.fr/blog"},{"@type":"ListItem","position":2,"name":a['t'],"item":u}]}]
    secs=re.split(r'(?=<section)',a['body']);mid=len(secs)//2+1
    bd=''.join(secs[:mid])+gift(*a['gift'])+''.join(secs[mid:])
    mots=len(re.sub(r'<[^>]+>',' ',a['body']).split());mn=max(4,round(mots/200))
    rel='<section><h2>À lire également</h2><ul>'+''.join(f'<li><a href="/blog-{s}">{T[s]}</a></li>' for s in a['rel'])+'</ul></section>'
    pg=f'''<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{a['seo']}</title><meta name="description" content="{e(a['d'])}"><link rel="stylesheet" href="assets/site.css"><meta name="theme-color" content="#122b3b"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><script defer src="assets/panier.js?v=2"></script><link rel="stylesheet" href="assets/boutique.css"><link rel="stylesheet" href="assets/blog.css"><script defer src="assets/mesure-config.js"></script><script defer src="assets/mesure.js"></script><script defer src="/assets/assistant.js"></script><link rel="canonical" href="{u}"><meta property="og:url" content="{u}"><meta property="og:title" content="{e(a['t'])}"><meta property="og:description" content="{e(a['d'])}"><meta property="og:image" content="{im}"><meta property="og:type" content="article"><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script><script defer src="/assets/parrain.js"></script></head><body>{hd}<main id="contenu"><article class="wrap post guide"><nav class="crumb" aria-label="Fil d’Ariane"><a href="/blog">Tous les guides</a></nav><p class="eyebrow">{a['cat']}</p><h1>{a['t']}</h1><p class="fine"><time datetime="{DATE}">{DATE_FR}</time>, équipe PilotageExcel, {mn} minutes de lecture</p><p class="lead">{a['lead']}</p><figure class="post-cover"><img src="/assets/blog/{a['slug']}.webp" alt="{a['alt']}" width="1200" height="675" decoding="async" fetchpriority="high"></figure>{bd}<p class="fine">Les exemples sont fictifs et servent à expliquer la méthode. Ils ne remplacent pas l’avis de votre expert-comptable.</p>{cards(*a['cards'])}{rel}</article></main>{foot}</body></html>'''
    h,b=pg.split('</head>',1);b=re.sub(r'(>)([^<]+)(<)',lambda m:m[1]+nb(m[2])+m[3],b)
    open(R+f'blog-{a["slug"]}.html','w').write(h+'</head>'+b)
    print(a['slug'],mots,'mots, titre',len(a['seo'])+16,'desc',len(a['d']))
    if 'data-seo-post="'+a['slug']+'"' not in blog:cards_+=f'<article class="card journal-card" data-seo-post="{a["slug"]}"><a class="journal-cover" href="/blog-{a["slug"]}" tabindex="-1" aria-hidden="true"><img src="/assets/blog/{a["slug"]}.webp" alt="" width="1200" height="675" loading="lazy" decoding="async"></a><div class="cardbody"><p class="eyebrow">{a["cat"]}</p><h2>{nb(a["t"])}</h2><p>{nb(a["d"])}</p><a class="button secondary" href="/blog-{a["slug"]}">Lire le guide</a></div></article>'
if cards_:
    blog=blog.replace('<div class="journal-grid">','<div class="journal-grid">'+cards_,1);open(R+'blog.html','w').write(blog)
sm=open(R+'sitemap.xml').read()
for a in A:
    if f'/blog-{a["slug"]}<' not in sm:sm=sm.replace('</urlset>',f'  <url><loc>https://pilotageexcel.fr/blog-{a["slug"]}</loc><lastmod>{DATE}</lastmod></url>\n</urlset>')
if cards_:sm=re.sub(r'(fr/blog</loc><lastmod>)[\d-]+',r'\g<1>'+DATE,sm)
open(R+'sitemap.xml','w').write(sm)
# liens depuis les anciens guides et les packs vers les nouveaux
def lien(f,s):
    t=open(R+f).read()
    if f'/blog-{s}"' in t:return
    m=re.search(r'(<h2>À lire également</h2><ul>.*?)(</ul>)',t,re.S)
    if m:t=t[:m.end(1)]+f'<li><a href="/blog-{s}">{nb(T[s])}</a></li>'+t[m.end(1):];open(R+f,'w').write(t);print('lien',f,'->',s)
    else:
        assert t.count('</article></main>')==1;t=t.replace('</article></main>',f'<section><h2>À lire également</h2><ul><li><a href="/blog-{s}">{nb(T[s])}</a></li></ul></section></article></main>');open(R+f,'w').write(t);print('bloc ajoute',f)
for f,s in LIENS:lien(f,s)
from PIL import Image
for a in K.values():Image.open(R+f'assets/{a[1]}.png').convert('RGB').resize((800,600),Image.LANCZOS).save(R+f'assets/blog/{a[1]}.webp',quality=84,method=6)
open(R+'assets/blog.css','w').write('''.guide{max-width:800px}.guide h1{text-wrap:balance}.guide .lead{max-width:60ch}.guide section p,.guide section li{max-width:68ch}.guide li{margin:.45rem 0}.guide a:not(.button){text-underline-offset:3px}
.schema{margin:1.6rem 0;border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#f5f9f7}.schema img{display:block;width:100%;height:auto}
.tbl{overflow-x:auto;margin:1.2rem 0;border:1px solid var(--line);border-radius:12px;background:#fff}.tbl table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}.tbl th,.tbl td{padding:.65rem .85rem;text-align:left;border-bottom:1px solid var(--line);white-space:nowrap}.tbl tr:last-child>*{border-bottom:0}.tbl thead th{background:#14305a;color:#fff}.tbl tbody th{font-weight:650}
.guide code{background:#e8f4ee;color:#0d3b2c;border-radius:6px;padding:.15em .4em;font-size:.93em;overflow-wrap:anywhere}.tbl code{overflow-wrap:normal}
.cadeau{background:#e8f4ee!important;border-color:#bfe0d1!important}.cadeau h2{margin-top:0;font-size:1.4rem}.extrait{width:100%;aspect-ratio:16/9;border-radius:12px;background:#14305a;display:block}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:1.1rem;margin-top:1rem}.duo article{border:1px solid var(--line);border-radius:14px;overflow:hidden;background:#fff;display:flex;flex-direction:column}.duo img{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover}.duo .form img{object-fit:contain;background:#fff}.duo article>div{padding:1.1rem 1.2rem 1.25rem;display:flex;flex-direction:column;flex:1}.duo h3{margin:0 0 .5rem;font-size:1.3rem}.duo p{margin:0 0 .7rem}.duo .prix{font-weight:700}.duo .button{margin-top:auto;text-align:center}
@media(max-width:640px){.duo{grid-template-columns:1fr}.tbl th,.tbl td{padding:.55rem .6rem;font-size:.93rem}}
''')
