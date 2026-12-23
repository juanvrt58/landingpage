# -*- coding: utf-8 -*-
"""Genera el sitio estático de Roble Pizzas (roblepizzas.cl).

Uso:  python _herramientas/generar_paginas.py

- Cada página se publica como carpeta (/pizzas-por-mayor/ → pizzas-por-mayor/index.html).
- Precios y mínimos: P_MAY/P_OCA/MIN_MAY (selladas: compra constante / compra ocasional). También en script.js.
- Los servicios (pizzero, horno, gas y garzón) no muestran precio: se cotizan. MIN_SERV es su mínimo de pizzas.
- Al final revisa titles (≤60), descriptions (≤155), un solo H1, la keyword principal en
  title/H1/primer párrafo/H2 y que todos los enlaces internos existan.
- Escribe _herramientas/PENDIENTES.md con los marcadores [FOTO], [CONFIRMAR] y <!-- FOTO COME SALVAJE -->.
"""
import json, os, html, re, unicodedata
from urllib.parse import urlencode
from PIL import Image

WEB = os.path.dirname(os.path.dirname(os.path.abspath(__file__))).replace('\\', '/') + '/'
SITE = 'https://roblepizzas.cl'
PHONE = '+56 9 9199 9301'
WA = '56991999301'
import datetime
TODAY = datetime.date.today().isoformat()   # fecha real del día en que se regenera

MIN_SERV = 35   # mínimo de pizzas con servicio (pizzero, horno, gas y garzón). Sin precio publicado: se cotiza.
# Las pizzas selladas se venden solo desde 40 unidades y tienen dos precios netos (+ IVA), definidos por Juan el 23-12-2026:
#   P_MAY: compra constante, 40 pizzas o más cada semana o cada mes.
#   P_OCA: compra ocasional (una sola vez o de vez en cuando), también para eventos.
# Si cambian, cámbialos también en script.js.
P_MAY, P_OCA, MIN_MAY = 4600, 5500, 40
ASSETS_V = '20261223f'   # versión de script.js y cotizar.js: súbela al cambiarlos, para que el navegador no use la copia anterior
MIN_EVT = min(MIN_SERV, MIN_MAY)   # pedido mínimo para un evento (35, con horno y pizzero)
PORC = 6
def iva_de(neto): return (neto * 19 + 50) // 100
def sell_total(q, precio=P_OCA):
    """Total con IVA de q pizzas selladas (mínimo MIN_MAY). Por defecto, precio de compra ocasional (eventos)."""
    q = max(q, MIN_MAY)
    return q * precio + iva_de(q * precio)
MAYOR_TXT = f'${P_MAY:,}'.replace(',', '.') + ' + IVA'   # compra constante
OCA_TXT = f'${P_OCA:,}'.replace(',', '.') + ' + IVA'     # compra ocasional

# Páginas que esperan confirmación del negocio. Mientras estén en False se publican con un
# aviso [CONFIRMAR] visible, con noindex y fuera del sitemap. Cámbialas a True al confirmar.
CONFIRMADO = {
    'pizzas-por-mayor/coctel': False,   # ¿ofrecemos porciones tipo cóctel?
    'pizzas-por-mayor/reventa': False,  # ¿vendemos a revendedores y distribuidores?
}

def clp(n): return '$' + f'{int(round(n)):,}'.replace(',', '.')
def miles(n): return f'{int(n):,}'.replace(',', '.')
def npz(g):
    """Pizzas recomendadas: 4 porciones por persona + margen = 0,7 por invitado (hacia arriba)."""
    return -(-g * 7 // 10)
def tsell(p): return clp(sell_total(p))
SERV_PREG = '¿Necesitas servicios con tus pizzas?'
SERV_QUE = 'pizzero, horno, gas y garzón'
SERV_TXT = f'El servicio con {SERV_QUE} se cotiza según tu evento, desde {MIN_SERV} pizzas.'

def con_iva(neto): return neto + iva_de(neto)
MAYOR_CON_IVA, OCA_CON_IVA = clp(con_iva(P_MAY)), clp(con_iva(P_OCA))   # $5.474 y $6.545
def por_porcion_de(p): return f'{clp(p / PORC)} + IVA ({clp(con_iva(p) / PORC)} con IVA)'
MAYOR_POR_PORCION, OCA_POR_PORCION = por_porcion_de(P_MAY), por_porcion_de(P_OCA)
CONSTANTE = f'{MIN_MAY} pizzas o más cada semana o cada mes'
DOS_PRECIOS = f'{MAYOR_TXT} por pizza si compras {CONSTANTE}, y {OCA_TXT} en compras ocasionales desde {MIN_MAY} pizzas'

# Envío: incluido en 6 comunas del sector oriente; resto de la RM, a cotizar. (También en cotizar.js.)
COMUNAS_ENVIO = ['Las Condes', 'Vitacura', 'Lo Barnechea', 'Providencia', 'La Reina', 'Ñuñoa']
COMUNAS_TXT = ', '.join(COMUNAS_ENVIO[:-1]) + ' y ' + COMUNAS_ENVIO[-1]
ENVIO = f'Envío incluido en {COMUNAS_TXT}. Resto de la RM: despacho a cotizar.'
FOTO_PEND = '<!-- FOTO COME SALVAJE: pendiente permiso -->'

# Textos B2B que se repiten igual en varias páginas
COMPRA_MENSUAL = f'Si compras {CONSTANTE}, pagas <strong>{MAYOR_TXT}</strong> por pizza. Define cuántas necesitas y te las despachamos en la fecha que acordemos. Puedes cambiar la mezcla de sabores en cada pedido.'
MUESTRAS = 'Si tu negocio proyecta una compra mensual, te llevamos muestras para que las pruebes con tu equipo. La cantidad depende del volumen que esperas comprar cada mes. Cuéntanos tu volumen en el formulario.'
FAQ_B2B = [
    ('¿Cuál es la diferencia entre compra constante y ocasional?', f'Compra constante es pedir {CONSTANTE}: pagas {MAYOR_TXT} por pizza ({MAYOR_CON_IVA} con IVA). Compra ocasional es un pedido puntual, por una sola vez o de vez en cuando: pagas {OCA_TXT} por pizza ({OCA_CON_IVA} con IVA), también desde {MIN_MAY} pizzas.'),
    ('¿Cuál es el mínimo de compra?', f'{MIN_MAY} pizzas por pedido, en la mezcla de sabores que quieras. Pides por cantidad: no necesitas calcular por persona.'),
    ('¿El envío tiene costo?', f'En {COMUNAS_TXT} va incluido; para otras comunas de la RM lo cotizamos.'),
    ('¿Puedo pedir muestras?', 'Sí, según la cantidad que esperas comprar al mes.'),
]
Q_MUESTRAS = lambda tipo='Compra por mayor': dict(modalidad='selladas', compra='constante', tipo=tipo, muestras='si')
RULE = 'Calculamos 4 porciones por persona y sumamos un margen para que nada falte: 0,7 pizzas por invitado. Para 100 personas, unas 70 pizzas.'

# El pedido es por cantidad; el cálculo por invitados es solo una referencia opcional.
REF_SUB = 'Puedes pedir las pizzas por cantidad, sin calcular por persona. Si te sirve una referencia, sugerimos 0,7 pizzas por invitado: para 100 personas, 70 pizzas.'

DIMS = {f: Image.open(WEB + 'img/' + f).size for f in os.listdir(WEB + 'img') if f.endswith(('.webp', '.jpg'))}

def img(name, alt, eager=False):
    w, h = DIMS[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="/img/{name}" alt="{html.escape(alt)}" width="{w}" height="{h}" {load}>'

def ph(text, wide=False):
    """Marcador visible de contenido pendiente: [FOTO: …], [TESTIMONIO REAL], [CONFIRMAR: …]."""
    return f'<div class="ph{" ph--wide" if wide else ""}" role="note">{text}</div>'

WSP_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'

FLAVORS = [
    ('pepperoni', 'Pepperoni', 'Infaltable', 'Queso y pepperoni en abundancia. La clásica que no puede faltar.'),
    ('pollo-bbq', 'Pollo BBQ', 'Un hit siempre', 'Pollo desmenuzado con salsa barbecue sobre queso gratinado.'),
    ('mechada', 'Mechada', 'Bien nuestra', 'Carne mechada con cebolla crispy.'),
    ('capresse', 'Capresse', 'Para paladares refinados', 'Pesto y tomate deshidratado sobre queso gratinado.'),
    ('vegetariana', 'Vegetariana', 'Sin carne', 'Tomate deshidratado, alcachofa, champiñón y aceitunas.'),
    ('queso', 'Queso', 'Ideal para niños', 'Queso gratinado, simple y perfecta para los más chicos.'),
]

# ───────────────────────── mapa del sitio ─────────────────────────
# slug → miga de pan, texto de enlace (keyword de la página destino), descripción de tarjeta, padre
PAGES = {}
def reg(slug, crumb, anchor, desc, parent=None, url=None, file=None):
    # url: dirección pública (canonical, sitemap y enlaces). file: archivo que se escribe, si no es <slug>/index.html.
    # Cloudflare Pages redirige /x.html a /x, así que la dirección pública va sin .html.
    PAGES[slug] = dict(slug=slug, crumb=crumb, anchor=anchor, desc=desc, parent=parent, url=url or f'/{slug}/', file=file)

reg('index', 'Inicio', 'Roble Pizzas', '', url='/')
reg('cotizar', 'Cotizar', 'Cotizar', '', url='/cotizar', file='cotizar.html')
reg('nosotros', 'Nosotros', 'Nosotros', '', url='/nosotros', file='nosotros.html')
reg('archivo', 'Galería', 'Galería', '', url='/archivo', file='archivo.html')

M = 'pizzas-por-mayor'
reg(M, 'Pizzas por mayor', 'Pizzas congeladas por mayor', f'Desde {MAYOR_TXT} c/u, mínimo {MIN_MAY}. Listas y selladas, no son prepizzas.')
reg(f'{M}/hoteles', 'Hoteles', 'Pizzas congeladas para hoteles', 'Room service, bar y piscina: listas en 7 minutos, sin pizzero.', M)
reg(f'{M}/casinos-y-restaurantes', 'Casinos y restaurantes', 'Pizzas congeladas para restaurantes', 'Porciones parejas, 7 minutos de horno y cero preparación en tu cocina.', M)
reg(f'{M}/coctel', 'Pizzas para cóctel', 'Mini pizzas para cóctel por mayor', 'El formato rectangular se corta en porciones chicas para pasar en bandeja.', M)
reg(f'{M}/reventa', 'Reventa y distribución', 'Proveedor de pizzas congeladas', 'Para almacenes, minimarkets y distribuidoras que quieren vender pizzas.', M)

E = 'pizzas-para-eventos'
reg(E, 'Pizzas para eventos', 'Pizzas para eventos', f'Con horno y pizzero desde {MIN_SERV} pizzas o selladas desde {MIN_MAY}.')
reg('pizzas-con-horno-para-eventos', 'Con horno y pizzero', 'Servicio de pizzas con horno y pizzero', f'Llevamos el horno y un pizzero que hornea y sirve en tu evento. Cotiza con nosotros.', E)
reg('pizzas-congeladas-para-eventos', 'Pizzas selladas', 'Pizzas congeladas para eventos', f'Selladas para que las hornees tú en 7 minutos. {OCA_TXT} c/u, mínimo {MIN_MAY}.', E)
reg('pizza-party-santiago', 'Pizza party', 'Pizza party en Santiago', 'Horno, pizzero y pizzas saliendo cada 7 minutos en tu evento.', E)
reg('pizza-party-precios', 'Precios pizza party', 'Precios de pizza party', 'Precio de las pizzas por cantidad y ejemplos por invitados.', E)
reg('catering-para-eventos-santiago', 'Catering de pizzas', 'Catering de pizzas', 'Una alternativa simple al catering tradicional, con precio por pizza.', E)
reg('pizzas-para-cumpleanos', 'Cumpleaños', 'Pizzas para cumpleaños', 'Infantiles, de 15, de 50… con calculadora de cantidades.', E)
reg('pizzas-eventos-corporativos', 'Eventos corporativos', 'Pizzas para eventos corporativos', 'After office, aniversarios de empresa y capacitaciones.', E)
reg('pizza-para-matrimonios', 'Matrimonios', 'Pizzas para matrimonios', 'Coordinado con tu centro de eventos y tu banquetero.', E)
reg('pizzas-fiesta-fin-de-ano', 'Fiesta de fin de año', 'Pizzas para fiesta de fin de año', 'Empresas, condominios, clubes y cursos en diciembre.', E)
reg('pizzas-para-colegios', 'Colegios', 'Pizzas para colegios', 'Kermés, licenciaturas y actividades de curso.', E)
reg('pizza-para-graduaciones', 'Graduaciones', 'Pizzas para graduaciones', 'Ceremonias universitarias, fiestas de egreso y titulaciones.', E)
reg('pizzas-para-trasnoche', 'Trasnoche', 'Pizzas para trasnoche', 'Matrimonios y fiestas: pizzas calientes a medianoche.', E)
reg('pizza-para-fiestas', 'Fiestas', 'Pizzas para fiestas', 'Fiestas en casa, de 18 y celebraciones familiares.', E)
reg('pizzas-eventos-masivos', 'Eventos masivos', 'Pizzas para eventos masivos', 'Ferias, colegios y empresas de 100 a 1.000+ personas.', E)

G = 'cuantas-pizzas-por-persona'
reg(G, 'Cuántas pizzas por persona', '¿Cuántas pizzas por persona?', 'Calculadora y tabla para no quedarte corto ni comprar de más.')
reg('como-organizar-comida-evento-50-personas', 'Evento de 50 personas', 'Comida para un evento de 50 personas', 'Cuántas pizzas pedir y cuánto cuesta para 50 invitados.', G)
reg('pizzas-para-100-personas', 'Evento de 100 personas', 'Pizzas para 100 personas', 'Cantidad, sabores y precio para 100 invitados.', G)

MAYOR_HIJAS = [f'{M}/hoteles', f'{M}/casinos-y-restaurantes', f'{M}/coctel', f'{M}/reventa']
MODALIDADES = ['pizzas-con-horno-para-eventos', 'pizzas-congeladas-para-eventos']
EVENTOS = ['pizzas-para-cumpleanos', 'pizzas-eventos-corporativos', 'pizza-para-matrimonios', 'pizzas-fiesta-fin-de-ano',
           'pizzas-para-colegios', 'pizza-para-graduaciones', 'pizzas-para-trasnoche', 'pizza-para-fiestas', 'pizzas-eventos-masivos']
SERVICIOS_EVT = MODALIDADES + ['pizza-party-santiago', 'pizza-party-precios', 'catering-para-eventos-santiago']
GUIAS = [G, 'como-organizar-comida-evento-50-personas', 'pizzas-para-100-personas']

def U(slug): return PAGES[slug]['url']
def A(slug, text=None): return f'<a class="lnk" href="{U(slug)}">{text or PAGES[slug]["anchor"]}</a>'

def qs(**kw):
    kw = {k: v for k, v in kw.items() if v not in (None, '')}
    return ('?' + urlencode(kw)) if kw else ''

CUR = 'index'
def begin(slug):
    global CUR
    CUR = slug

# ───────────────────────── piezas comunes ─────────────────────────

SEEN_TITLES, SEEN_DESCS = {}, {}

def head(title, desc, slug, schemas=(), robots=None):
    if len(title) > 60: print(f'  aviso: title de {len(title)} caracteres en {slug} (Google suele cortar sobre 60): {title}')
    if len(desc) > 155: print(f'  aviso: description de {len(desc)} caracteres en {slug} (Google suele cortar sobre 155)')
    assert title not in SEEN_TITLES, f'title repetido: {title}'
    assert desc not in SEEN_DESCS, f'description repetida en {slug}'
    SEEN_TITLES[title] = SEEN_DESCS[desc] = slug
    url = SITE + U(slug)
    robots = robots or 'index, follow, max-image-preview:large'
    sch = '\n'.join(f'  <script type="application/ld+json">\n{json.dumps(s, ensure_ascii=False, indent=1)}\n  </script>' for s in schemas)
    t, d = html.escape(title), html.escape(desc)
    return f'''<!DOCTYPE html>
<html lang="es-CL">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t}</title>
  <meta name="description" content="{d}">
  <meta name="robots" content="{robots}">
  <meta name="theme-color" content="#F7F2EA">
  <meta name="geo.region" content="CL-RM">
  <meta name="geo.placename" content="Santiago, Chile">
  <link rel="canonical" href="{url}">
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
  <link rel="manifest" href="/site.webmanifest">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_CL">
  <meta property="og:site_name" content="Roble Pizzas">
  <meta property="og:title" content="{t}">
  <meta property="og:description" content="{d}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/img/og-roble-pizzas.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,700;12..96,800&family=Inter:wght@400;500;600;700&display=swap">
  <link rel="stylesheet" href="/style.css">
{sch}
</head>
'''

NAV = [(M, 'Por mayor'), (E, 'Eventos'), ('pizza-party-santiago', 'Pizza party')]

def nav(active=''):
    lis = ''.join(f'<li><a href="{U(s)}"{" class=\"active\" aria-current=\"page\"" if s == active else ""}>{t}</a></li>' for s, t in NAV)
    lis += '<li><a href="/#sabores">Sabores</a></li>'
    return f'''<body>
  <a class="promo" href="{U(M)}">Pizzas congeladas por mayor: <strong>desde {MAYOR_TXT}</strong> c/u con compra semanal o mensual <span aria-hidden="true">→</span></a>
  <nav class="nav" aria-label="Principal">
    <div class="container nav__inner">
      <a href="/" class="nav__logo" aria-label="Roble Pizzas, inicio">
        <img src="/img/logo-roble-pizzas.webp" alt="Roble Pizzas" width="48" height="48">
        <span class="nav__logo-text">Roble Pizzas<small>Pizzas por cantidad</small></span>
      </a>
      <ul class="nav__links">
        {lis}
        <li><a href="/cotizar" class="btn btn-primary">Cotizar</a></li>
      </ul>
      <button class="hamburger" aria-label="Abrir menú" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </nav>
'''

def footer(extra_js=''):
    def col(title, slugs):
        return f'<div><h4>{title}</h4><ul>' + ''.join(f'<li><a href="{U(s)}">{PAGES[s]["anchor"]}</a></li>' for s in slugs) + '</ul></div>'
    return f'''
  <footer class="footer">
    <div class="container">
      <div class="footer__grid">
        <div>
          <div class="footer__brand"><img src="/img/logo-roble-pizzas.webp" alt="Roble Pizzas" width="52" height="52" loading="lazy"><strong>Roble Pizzas</strong></div>
          <p>Pizzas congeladas por mayor para hoteles, restaurantes y casinos, y pizzas para eventos en Santiago.</p>
          <ul style="margin-top:1rem">
            <li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {PHONE}</a></li>
            <li><a href="tel:+{WA}">Llamar al {PHONE}</a></li>
            <li><a href="https://www.instagram.com/roblepizzas" target="_blank" rel="noopener">Instagram @roblepizzas</a></li>
            <li>{ENVIO}</li>
          </ul>
        </div>
        {col('Servicios', [M] + MAYOR_HIJAS + [E] + SERVICIOS_EVT)}
        {col('Tipos de evento', EVENTOS)}
        {col('Guías', GUIAS)}
        {col('Roble Pizzas', ['nosotros', 'archivo', 'cotizar'])}
      </div>
      <div class="footer__bottom">
        <span>© 2026 Roble Pizzas · Juan Vial</span>
        <span>Precios referenciales en pesos chilenos (CLP)</span>
      </div>
    </div>
  </footer>

  <a class="wsp-float" href="https://wa.me/{WA}?text=Hola%20Roble%20Pizzas%2C%20quiero%20cotizar%20pizzas" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WSP_SVG}</a>

  <script src="/script.js?v={ASSETS_V}" defer></script>{extra_js}
</body>
</html>
'''

def chain(slug):
    out, s = [], slug
    while s and s != 'index':
        out.append(PAGES[s]); s = PAGES[s]['parent']
    return [PAGES['index']] + out[::-1]

def breadcrumb(slug):
    c = chain(slug)
    parts = [f'<a href="{p["url"]}">{p["crumb"]}</a>' for p in c[:-1]] + [f'<span aria-current="page">{c[-1]["crumb"]}</span>']
    return '<nav class="breadcrumb" aria-label="Migas de pan">' + '<span class="sep" aria-hidden="true">›</span>'.join(parts) + '</nav>'

def crumb_schema(slug):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": p['crumb'], "item": SITE + p['url']} for i, p in enumerate(chain(slug))]}

def strip_tags(s): return html.unescape(re.sub(r'<[^>]+>', '', s))

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in faqs]}

ORG_ID = f"{SITE}/#org"
ORG_REF = {"@type": "Organization", "@id": ORG_ID, "name": "Roble Pizzas"}
OG_IMG = f"{SITE}/img/og-roble-pizzas.jpg"
INSTAGRAM = 'https://www.instagram.com/roblepizzas'
AREA = [{"@type": "City", "name": c} for c in COMUNAS_ENVIO] + [{"@type": "AdministrativeArea", "name": "Región Metropolitana de Santiago"}]

def org_schema():
    return {"@context": "https://schema.org", "@type": "Organization", "@id": ORG_ID, "name": "Roble Pizzas",
            "description": "Pizzas congeladas por mayor para hoteles, restaurantes y casinos en Santiago, y pizzas para eventos.",
            "url": SITE + "/", "logo": f"{SITE}/logo-roble-pizzas.png", "image": OG_IMG, "telephone": "+56991999301",
            "areaServed": AREA, "sameAs": [INSTAGRAM]}

def product_schema(key):
    if key in ('mayor', 'selladas'):
        return {"@context": "https://schema.org", "@type": "Product", "name": "Pizza congelada por mayor 14×34 cm",
                "description": f"Pizza rectangular de 14×34 cm (6 porciones), congelada y sellada, lista para hornear en 7 minutos. {DOS_PRECIOS}.",
                "image": OG_IMG, "brand": {"@type": "Brand", "name": "Come Salvaje"}, "category": "Pizza congelada",
                "offers": [{"@type": "Offer", "name": nombre, "description": desc, "price": str(precio), "priceCurrency": "CLP", "availability": "https://schema.org/InStock",
                            "url": SITE + U(M), "areaServed": AREA, "seller": ORG_REF,
                            "priceSpecification": {"@type": "UnitPriceSpecification", "price": precio, "priceCurrency": "CLP", "valueAddedTaxIncluded": False},
                            "eligibleQuantity": {"@type": "QuantitativeValue", "minValue": MIN_MAY, "unitText": "pizzas"}}
                           for nombre, desc, precio in (('Compra constante', f'Para clientes que compran {CONSTANTE}.', P_MAY),
                                                        ('Compra ocasional', f'Para pedidos puntuales desde {MIN_MAY} pizzas.', P_OCA))]}
    return {"@context": "https://schema.org", "@type": "Service", "name": "Pizzas para eventos con horno y pizzero", "serviceType": "Pizzas con horno y pizzero para eventos",
            "description": f'Pizzas rectangulares de 14×34 cm horneadas en tu evento, con {SERV_QUE}. Desde {MIN_SERV} pizzas; se cotiza según el evento.',
            "image": f"{SITE}/img/pizza-pollo-bbq-pepperoni-manos.webp", "url": SITE + U('pizzas-con-horno-para-eventos'), "areaServed": AREA, "provider": ORG_REF}

def confirm_bar(slug):
    if CONFIRMADO.get(slug) is False:
        return '<div class="confirm-bar" role="note">[CONFIRMAR] Página pendiente de confirmar por Roble Pizzas. Mientras tanto está oculta para Google (noindex) y fuera del sitemap.</div>\n'
    return ''

# ───────────────────────── secciones ─────────────────────────

def sec(inner, alt=False, id_='', dark=False, narrow=False):
    cls = 'section' + (' section--alt' if alt else '') + (' section--dark' if dark else '')
    i = f' id="{id_}"' if id_ else ''
    st = ' style="max-width:960px"' if narrow else ''
    return f'\n  <section class="{cls}"{i}>\n    <div class="container"{st}>{inner}\n    </div>\n  </section>\n'

def shead(eyebrow, title, sub=''):
    return f'\n      <div class="section-head text-center fade-up"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2>{f"<p>{sub}</p>" if sub else ""}</div>'

def plans(lead='mayor', title='Precios por cantidad', sub=None, alt=False, tipo='', eyebrow='Precios'):
    sub = sub or f'Pides por cantidad, sin calcular por persona: selladas a {OCA_TXT} desde {MIN_MAY}. {SERV_PREG} Cotiza con nosotros.'
    more = lambda s, t: '' if CUR == s else f'<a class="plan__more" href="{U(s)}">{t}</a>'
    evento = CUR == E or PAGES[CUR]['parent'] == E or not CUR.startswith(M)   # páginas de evento y guías: compra ocasional
    otro = (f'Si compras {CONSTANTE}: {MAYOR_TXT}' if evento else f'Compra ocasional desde {MIN_MAY} pizzas: {OCA_TXT}')
    serv = f'''
        <article class="plan fade-up">
          <span class="plan__badge">Servicios</span>
          <h3>{SERV_PREG}</h3>
          <p>Cotiza con nosotros y te armamos el servicio completo para tu evento.</p>
          <ul style="margin-top:1.4rem">
            <li>Pizzero que hornea y sirve</li>
            <li>Horno clásico industrial y gas</li>
            <li>Garzón</li>
            <li>Desde {MIN_SERV} pizzas, con los sabores que quieras</li>
          </ul>
          <a href="/cotizar{qs(modalidad='servicio', tipo=tipo)}" class="btn btn-dark btn-block">Cotiza con nosotros</a>
          {more('pizzas-con-horno-para-eventos', 'Servicio de pizzas con horno y pizzero')}
        </article>'''
    may = f'''
        <article class="plan plan--dark plan--mayor fade-up">
          <span class="plan__badge">{'Tú las horneas' if evento else 'Mejor precio'}</span>
          <h3>{'Pizzas selladas' if evento else 'Pizzas selladas por mayor'}</h3>
          <p>{'Congeladas y selladas para que las hornees tú en 7 minutos, en cualquier horno.' if evento else 'Pizzas selladas y congeladas para hoteles, restaurantes y casinos. Listas en 7 minutos.'}</p>
          <div class="plan__price">{clp(P_OCA if evento else P_MAY)} <small>+ IVA</small></div>
          <div class="plan__unit">por pizza ({OCA_CON_IVA if evento else MAYOR_CON_IVA} con IVA) · <strong>{f'desde {MIN_MAY} pizzas' if evento else f'{MIN_MAY} o más cada semana o mes'}</strong></div>
          <ul>
            <li>Cada porción sale a {OCA_POR_PORCION if evento else MAYOR_POR_PORCION}</li>
            <li>{otro}</li>
            <li>No son prepizzas: listas para hornear</li>
            <li>6 sabores para combinar en el pedido</li>
            <li>Envío incluido en el sector oriente de Santiago</li>
          </ul>
          <a href="/cotizar{qs(modalidad='selladas', compra='ocasional' if evento else 'constante', pizzas=MIN_MAY, tipo=tipo or ('' if evento else 'Compra por mayor'))}" class="btn btn-primary btn-block">Cotizar pizzas selladas</a>
          {more('pizzas-congeladas-para-eventos', 'Pizzas congeladas para eventos') if evento else more(M, 'Pizzas congeladas por mayor')}
        </article>'''
    cards = serv + may if lead == 'servicio' else may + serv
    return sec(shead(eyebrow, title, sub) + f'''
      <div class="plans">{cards}
      </div>
      <p class="plans-note fade-up"><strong>Precios referenciales.</strong> Selladas: {DOS_PRECIOS}. {SERV_TXT} {ENVIO} Cuando nos envíes tu cotización, agendamos una llamada para afinar cantidades, sabores y logística.</p>''', alt=alt, id_='modalidades')

def steps(alt=False):
    return sec(shead('Cómo funciona', 'De la cotización a la mesa, en 4 pasos') + '''
      <div class="steps">
        <div class="step fade-up"><h3>Cotizas en línea</h3><p>Eliges cantidad y sabores. Con pizzas selladas ves el precio al instante; los servicios te los cotizamos.</p></div>
        <div class="step fade-up"><h3>Agendamos una llamada</h3><p>Afinamos contigo cantidades, sabores y logística: lugar, horarios y acceso.</p></div>
        <div class="step fade-up"><h3>Reservas tu fecha</h3><p>Con un anticipo del 40%. El saldo se paga antes del evento.</p></div>
        <div class="step fade-up"><h3>Llegamos</h3><p>Con horno y pizzero, o recibes tus pizzas selladas listas para hornear en 7 minutos.</p></div>
      </div>''', alt=alt, id_='como-funciona')

PRODUCT_BODY = '''<p>Trabajamos con las pizzas de <strong>Come Salvaje</strong>: rectangulares, sin bordes, de masa esponjosa por dentro y crujiente por fuera. Se congelan en su punto y se hornean en 7 minutos en cualquier horno.</p>
          <p>El formato rectangular se corta en porciones parejas, se toma con la mano y se sirve rápido en bandejas. Nadie se queda con el pedazo chico.</p>'''

def product(alt=False, title='El producto: pizza rectangular de 14×34 cm', body=PRODUCT_BODY, eyebrow='El producto'):
    return f'''
  <section class="section{' section--alt' if alt else ''}" id="producto">
    <div class="container split">
      <div class="media-card media-card--45 fade-up">{img('pizza-pollo-bbq-pepperoni-manos.webp', 'Pizza rectangular de pepperoni y de pollo BBQ sobre tabla de madera y papel a cuadros')}</div>
      <div class="fade-up">
        <span class="eyebrow">{eyebrow}</span>
        <h2>{title}</h2>
        <div class="prose" style="margin-top:1.2rem">
          {body}
        </div>
        <div class="stats">
          <div class="stat"><div class="stat__n">14×34 cm</div><div class="stat__l">Rectangular, sin bordes</div></div>
          <div class="stat"><div class="stat__n">7 min</div><div class="stat__l">En cualquier horno</div></div>
          <div class="stat"><div class="stat__n">6</div><div class="stat__l">Porciones por pizza</div></div>
          <div class="stat"><div class="stat__n">6 sabores</div><div class="stat__l">Para combinar</div></div>
        </div>
      </div>
    </div>
  </section>
'''

def flavors(alt=False, title='Seis sabores para todos los gustos'):
    cards = ''.join(f'''
        <article class="flavor fade-up">
          <div class="flavor__img">{img(f'sabor-{k}.webp', f'Pizza rectangular sabor {n}')}</div>
          <div class="flavor__body"><span class="flavor__tag">{tag}</span><h3>{n}</h3><p>{d}</p></div>
        </article>''' for k, n, tag, d in FLAVORS)
    return sec(shead('Sabores', title, 'Pide un <strong>surtido a tu gusto</strong>, eligiendo cuántas pizzas de cada sabor, o un <strong>aleatorio equitativo</strong>: repartimos tu pedido en partes iguales entre los 6 sabores.') + f'''
      <div class="flavors">{cards}
      </div>''', alt=alt, id_='sabores')

def calc(alt=False, title='¿Cuántas pizzas necesito?', value=50):
    return sec(shead('Calculadora', title, 'Puedes pedir directo la cantidad de pizzas que quieras. Si prefieres partir de una referencia por invitados, calcúlala aquí.') + f'''
      <div class="calc fade-up" id="calc">
        <div class="calc__form">
          <div class="field">
            <label for="calc-invitados">Número de invitados</label>
            <input type="number" id="calc-invitados" min="1" max="5000" value="{value}" inputmode="numeric">
          </div>
          <p class="hint">{RULE}</p>
        </div>
        <div class="calc__result" aria-live="polite">
          <p style="margin-bottom:.3rem">Te recomendamos</p>
          <div class="calc__big"><span id="calc-pizzas">—</span> <small>pizzas</small></div>
          <p id="calc-porciones" style="margin-top:.3rem">—</p>
          <div class="calc__rows">
            <div class="calc__row"><span>Pizzas selladas, con IVA</span><strong id="calc-selladas">—</strong></div>
            <div class="calc__row"><span>Con horno y pizzero</span><strong>Se cotiza</strong></div>
          </div>
          <a href="/cotizar" id="calc-link" data-calc-link class="btn btn-primary btn-block">Cotizar esta cantidad →</a>
        </div>
      </div>''', alt=alt, id_='calculadora')

def faq(faqs, alt=True, title='Preguntas frecuentes'):
    items = ''.join(f'<details class="fade-up"><summary>{html.escape(q)}</summary><p>{a}</p></details>' for q, a in faqs)
    return sec(shead('Dudas', title) + f'\n      <div class="faq">{items}</div>', alt=alt, id_='preguntas')

def cards(slugs, title, eyebrow='Según tu evento', alt=False, descs=None, cta_card=True):
    descs = descs or {}
    pool = [s for s in slugs if s != CUR]
    html_cards = ''.join(f'<a class="use fade-up" href="{U(s)}"><h3>{PAGES[s]["anchor"]}</h3><p>{descs.get(s, PAGES[s]["desc"])}</p></a>' for s in pool)
    if cta_card and len(pool) % 3:
        html_cards += '<a class="use use--cta fade-up" href="/cotizar"><h3>Cotizar</h3><p>¿No sabes cuál elegir? Cotiza y en la llamada te recomendamos la mejor opción.</p></a>'
    return sec(shead(eyebrow, title) + f'\n      <div class="uses">{html_cards}</div>', alt=alt)

def cta(title='¿Cuántas pizzas necesitas?', text='Cotiza en 2 minutos, ve el precio al instante y te llamamos para afinar los detalles.', calc_link=False, label='Cotizar ahora →', **q):
    attr = ' data-calc-link' if calc_link else ''
    return f'''
  <section class="cta-band">
    <div class="container fade-up">
      <h2>{title}</h2>
      <p>{text}</p>
      <div class="cta-band__btns">
        <a href="/cotizar{qs(**q)}" class="btn btn-primary"{attr}>{label}</a>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="btn btn-light">Escribir por WhatsApp</a>
      </div>
    </div>
  </section>
'''

NO_PREPIZZA = '<p class="notice" role="note"><strong>Pizzas listas y selladas, no prepizzas.</strong>No vendemos masas ni bases sueltas: son pizzas completas, con queso e ingredientes, que solo tienes que hornear 7 minutos.</p>'

def hero(h1, lead, eyebrow, image, alt, q=None, second=('Ver precios', '#modalidades'), facts=(), notice='', cta_label='Cotizar ahora →', mayor=False):
    fl = ''.join(f'<li>{f}</li>' for f in facts)
    q = q or {}
    sec_btn = f'<a href="{second[1]}" class="btn btn-ghost">{second[0]}</a>' if second else ''
    return f'''
  <header class="hero hero--landing">
    <div class="container hero__grid">
      <div class="fade-up">
        {breadcrumb(CUR)}
        <span class="eyebrow">{eyebrow}</span>
        <h1>{h1}</h1>
        <p class="hero__lead">{lead}</p>
        {notice}
        <div class="hero__btns">
          <a href="/cotizar{qs(**q)}" class="btn btn-primary">{cta_label}</a>
          {sec_btn}
        </div>
        <ul class="hero__facts">{fl}</ul>
      </div>
      <div class="hero__media fade-up">
        <div class="hero__img">{img(image, alt, eager=True)}</div>
        {price_tag(mayor)}
      </div>
    </div>
  </header>
  <div class="checker" aria-hidden="true"></div>
'''

def price_tag(mayor):
    if mayor:
        return f'<div class="price-tag"><div class="price-tag__label">Compra constante</div><div class="price-tag__value">{clp(P_MAY)} <small>+ IVA</small></div><div class="price-tag__note">{MIN_MAY}+ por semana o mes · ocasional {clp(P_OCA)} + IVA</div></div>'
    if CUR in ('pizzas-con-horno-para-eventos', 'pizza-party-santiago', 'pizza-para-matrimonios'):
        return f'<div class="price-tag"><div class="price-tag__label">¿Necesitas servicios?</div><div class="price-tag__value" style="font-size:1.5rem">Cotiza con nosotros</div><div class="price-tag__note">{SERV_QUE}</div></div>'
    return f'<div class="price-tag"><div class="price-tag__label">Selladas</div><div class="price-tag__value">{clp(P_OCA)} <small>+ IVA</small></div><div class="price-tag__note">por pizza desde {MIN_MAY} · servicios a cotizar</div></div>'

def photo_band(alt=False, fotos=(('tabla-capresse-mechada-ancho.webp', 'Tabla con porciones de pizza Capresse y Mechada sobre papel a cuadros'),
                                  ('porciones-coctel.webp', 'Porciones de pizza de pepperoni y capresse cortadas en trozos parejos'),
                                  ('pizza-pepperoni-pollo-bbq.webp', 'Pizza de pepperoni y pizza de pollo BBQ enteras sobre tabla de madera'))):
    figs = ''.join(f'<figure class="fade-up">{img(f, a)}</figure>' for f, a in fotos)
    return f'''
  <section class="section section--tight{' section--alt' if alt else ''}">
    <div class="container"><div class="photo-band">{figs}</div></div>
  </section>
'''

def text_section(eyebrow, title, body, image=None, alt='', alt_bg=False, reverse=False, media=None):
    if image or media:
        m = media if media else f'<div class="media-card media-card--45 fade-up">{img(image, alt)}</div>'
        return f'''
  <section class="section{' section--alt' if alt_bg else ''}">
    <div class="container split{' split--reverse' if reverse else ''}">
      {m}
      <div class="fade-up"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2><div class="prose" style="margin-top:1.2rem">{body}</div></div>
    </div>
  </section>
'''
    return f'''
  <section class="section{' section--alt' if alt_bg else ''}">
    <div class="container" style="max-width:860px">
      <div class="fade-up"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2><div class="prose" style="margin-top:1.2rem">{body}</div></div>
    </div>
  </section>
'''

def tips(eyebrow, title, items, alt=False, sub=''):
    c = ''.join(f'<div class="step fade-up"><h3>{t}</h3><p>{d}</p></div>' for t, d in items)
    return sec(shead(eyebrow, title, sub) + f'\n      <div class="steps steps--plain">{c}</div>', alt=alt)

def simple_table(cols, rows, note):
    th = ''.join(f'<th>{c}</th>' for c in cols)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'''
      <div class="table-wrap fade-up"><table class="ref-table">
        <thead><tr>{th}</tr></thead>
        <tbody>{tr}</tbody></table></div>
      <p class="table-note">{note}</p>'''

def table_section(eyebrow, title, sub, inner, alt=False):
    return sec(shead(eyebrow, title, sub) + inner, alt=alt, narrow=True)

def ref_table(guests=(50, 100, 200, 300, 500, 1000), per_person=False):
    rows = []
    for g in guests:
        p, pv = npz(g), sell_total(npz(g))
        rows.append([f'{miles(g)} personas', miles(p) if p >= MIN_MAY else f'{p} (pides {MIN_MAY})', f'≈{miles(p * PORC)}', clp(pv)] + ([clp(pv / g)] if per_person else []))
    cols = ['Invitados', 'Pizzas', 'Porciones', 'Pizzas selladas, con IVA'] + (['Por persona'] if per_person else [])
    return simple_table(cols, rows, f'0,7 pizzas por invitado (4 porciones por persona más un margen). Pizzas selladas a precio de compra ocasional: {OCA_TXT} ({OCA_CON_IVA} con IVA), con un mínimo de {MIN_MAY}. Totales referenciales. {ENVIO} <strong>{SERV_PREG}</strong> <a href="/cotizar{qs(modalidad="servicio")}">Cotiza con nosotros</a>.')

def scenario_table(g):
    p = npz(g)
    rows = [('Pizzas selladas', max(p, MIN_MAY), f'≈{max(p, MIN_MAY) * PORC}', tsell(p), clp(sell_total(p) / g)),
            ('Con horno y pizzero', max(p, MIN_SERV), f'≈{max(p, MIN_SERV) * PORC}', 'A cotizar', 'A cotizar')]
    return simple_table(('Modalidad', 'Pizzas', 'Porciones', 'Total', 'Por persona'), rows, f'{RULE} Selladas: {OCA_TXT} por pizza, mínimo {MIN_MAY}. Totales con IVA, referenciales. {SERV_TXT}')


def mayor_table(qtys=(40, 60, 100, 200, 500)):
    rows = []
    for q in qtys:
        rows.append((f'{miles(q)} pizzas', f'{clp(q * P_OCA)} + IVA', clp(sell_total(q, P_OCA)), f'{clp(q * P_MAY)} + IVA', clp(sell_total(q, P_MAY)), f'{miles(q * PORC)}'))
    return simple_table(('Cantidad por pedido', 'Compra ocasional', 'Con IVA', 'Compra constante', 'Con IVA', 'Porciones'), rows,
                        f'Compra constante: {MAYOR_TXT} por pizza ({MAYOR_CON_IVA} con IVA) si pides {CONSTANTE}. Compra ocasional: {OCA_TXT} por pizza ({OCA_CON_IVA} con IVA) desde {MIN_MAY} pizzas. El total con IVA suma el 19%. Precios referenciales. {ENVIO}')

def dos_precios(tipo='Compra por mayor'):
    """Las dos tarifas de pizzas selladas, lado a lado: compra constante y compra ocasional."""
    def card(cls, badge, title, text, p, con, porcion, unit, items, compra, btn, label):
        lis = ''.join(f'<li>{i}</li>' for i in items)
        return f'''
        <article class="plan {cls} fade-up">
          <span class="plan__badge">{badge}</span>
          <h3>{title}</h3>
          <p>{text}</p>
          <div class="plan__price">{clp(p)} <small>+ IVA</small></div>
          <div class="plan__unit">por pizza ({con} con IVA) · <strong>{unit}</strong></div>
          <ul><li>Cada porción sale a {porcion}</li>{lis}</ul>
          <a href="/cotizar{qs(modalidad='selladas', compra=compra, pizzas=MIN_MAY, tipo=tipo)}" class="btn {btn} btn-block">{label}</a>
        </article>'''
    return '''
      <div class="plans" style="margin-bottom:2.6rem">''' + \
        card('plan--dark', 'Pedido puntual', 'Compra ocasional', 'Para una sola vez o de vez en cuando, por ejemplo, un evento.', P_OCA, OCA_CON_IVA, OCA_POR_PORCION,
             f'desde {MIN_MAY} pizzas', ('Sin compromiso de volver a comprar', 'Las mismas pizzas y los mismos 6 sabores'), 'ocasional', 'btn-primary', 'Cotizar compra ocasional') + \
        card('', 'Mejor precio', 'Compra constante', 'Para negocios que compran todas las semanas o todos los meses.', P_MAY, MAYOR_CON_IVA, MAYOR_POR_PORCION,
             f'{MIN_MAY} o más cada semana o mes', ('Despacho en la fecha que acordemos', 'Cambias la mezcla de sabores en cada pedido'), 'constante', 'btn-dark', 'Cotizar compra constante') + '''
      </div>'''

def flavor_modes(n, alt=False):
    base, extra = divmod(n, 6)
    reparto = f'{base} de cada sabor' if not extra else f'{base + 1} pizzas de {extra} sabores y {base} de los otros {6 - extra}'
    return text_section('Sabores', 'Surtido a tu gusto o aleatorio equitativo', f'''
          <ul class="checklist"><li><strong>Surtido a tu gusto:</strong> eliges cuántas pizzas quieres de cada sabor en el cotizador.</li><li><strong>Aleatorio equitativo:</strong> repartimos tu pedido en partes iguales entre los 6 sabores. Con {n} pizzas serían {reparto}.</li></ul>
          <p>Pepperoni, Pollo BBQ, Mechada, Capresse, Vegetariana y Queso.</p>''', alt_bg=alt)

def compra_mensual(alt=False, tipo='Compra por mayor', title='Compra semanal o mensual', muestras_title='Pide muestras', cta_label='Pedir muestras'):
    """Las dos secciones B2B que se repiten igual: Compra mensual y Pide muestras."""
    return f'''
  <section class="section{' section--alt' if alt else ''}" id="compra-mensual">
    <div class="container" style="max-width:860px">
      {FOTO_PEND}
      <div class="fade-up"><span class="eyebrow">Para negocios</span><h2>{title}</h2><div class="prose" style="margin-top:1.2rem"><p>{COMPRA_MENSUAL}</p></div></div>
      <div class="fade-up" id="muestras" style="margin-top:2.6rem"><h2>{muestras_title}</h2><div class="prose" style="margin-top:1.2rem"><p>{MUESTRAS}</p></div>
        <div class="b2b-actions">
          <a href="/cotizar{qs(**Q_MUESTRAS(tipo))}" class="btn btn-primary">{cta_label}</a>
          <a href="/cotizar{qs(modalidad='selladas', compra='constante', tipo=tipo)}" class="btn btn-ghost">Cotizar compra constante</a>
        </div>
      </div>
    </div>
  </section>
'''

def explore(extra=()):
    """Enlaces de cierre: el hub de la página, las 2 modalidades y Precios (en páginas de evento) y relacionadas."""
    parent = PAGES[CUR]['parent']
    base = [parent] if parent else []
    if parent == E:
        base += MODALIDADES + ['pizza-party-precios']
    seen, pool = set(), []
    for s in base + list(extra):
        if s and s != CUR and s not in seen:
            seen.add(s); pool.append(s)
    return cards(pool, 'Sigue explorando', eyebrow='Relacionado') if pool else ''

CHECKS = []

def landing(title, desc, kw, hero_html, sections, faqs, products=('mayor', 'servicio'), related=(), cta_html=None, extra_schemas=()):
    slug = CUR
    robots = 'noindex, follow' if CONFIRMADO.get(slug) is False else None
    schemas = [crumb_schema(slug)] + [product_schema(k) for k in products] + ([faq_schema(faqs)] if faqs else []) + list(extra_schemas)
    page = head(title, desc, slug, schemas, robots) + nav(slug) + confirm_bar(slug) + hero_html + ''.join(sections) + \
        (faq(faqs) if faqs else '') + explore(related) + (cta_html or cta()) + footer()
    write(slug, page)
    CHECKS.append((slug, kw))

WRITTEN = {}
CHANGED = {}

def write(slug, content):
    url = U(slug)
    path = PAGES[slug].get('file') or ('index.html' if url == '/' else url.strip('/') + '/index.html')
    os.makedirs(os.path.dirname(WEB + path), exist_ok=True)
    viejo = open(WEB + path, encoding='utf-8').read() if os.path.exists(WEB + path) else None
    CHANGED[slug] = viejo != content   # para que el sitemap solo cambie la fecha de lo que cambió
    with open(WEB + path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)
    WRITTEN[slug] = content
    print('ok', path, len(content) // 1024, 'KB')

# ───────────────────────── INICIO ─────────────────────────

FAQ_PRECIOS = ('¿Cuánto cuestan las pizzas?', f'Las pizzas selladas cuestan {DOS_PRECIOS}. {SERV_TXT} Son precios referenciales: después de tu cotización agendamos una llamada para confirmar el total.')
FAQ_MODALIDADES = ('¿Qué diferencia hay entre las dos modalidades?', 'Con horno y pizzero llegamos a tu evento con un horno clásico industrial, el gas y una persona que hornea y sirve. Con pizzas selladas recibes las pizzas congeladas y las horneas tú en 7 minutos; si no tienes horno, te lo podemos facilitar (se cotiza aparte).')
FAQ_CUANTAS = ('¿Cuántas pizzas necesito?', f'Las que quieras: pides por cantidad, desde {MIN_MAY} selladas o {MIN_SERV} con servicios, y no necesitas calcular por persona. Si te sirve una referencia, cada pizza de 14×34 cm rinde 6 porciones y sugerimos 0,7 pizzas por invitado (4 porciones por persona más un margen). Para 50 personas son 35 pizzas y para 100 personas, 70.')
FAQ_VENDEN = ('¿Venden pizzas congeladas por mayor?', f'Sí, desde {MIN_MAY} unidades, para hoteles, restaurantes, cafeterías, casinos, colegios y reventa. No son prepizzas: son pizzas completas, listas y selladas, que solo hay que hornear 7 minutos. Cuestan {DOS_PRECIOS}.')
FAQ_TAMANO = ('¿Qué tamaño tienen las pizzas?', 'Son rectangulares de 14×34 cm, sin bordes, de masa esponjosa por dentro y crujiente por fuera. Rinden 6 porciones cada una.')
FAQ_EVENTOS = ('¿También venden pizzas para eventos?', f'Sí, para cumpleaños, matrimonios y eventos de empresa: las mismas pizzas selladas a {OCA_TXT} desde {MIN_MAY}. {SERV_PREG} Cotiza con nosotros: llevamos {SERV_QUE}.')
FAQ_PRECIO_FINAL = ('¿El precio de la cotización es el final?', f'Es un precio referencial. Después de recibir tu cotización agendamos una llamada para conocer los detalles (lugar, horarios, cantidad) y confirmarte el valor final, que puede variar según requerimientos especiales. {ENVIO}')
FAQ_RESERVA = ('¿Cómo reservo mi fecha?', 'Con un anticipo del 40% del total; el saldo se paga antes del evento. Puedes reservar con al menos 4 días de anticipación.')
FAQ_ZONAS = ('¿En qué zonas trabajan?', f'En Santiago y la Región Metropolitana. {ENVIO}')
FAQ_HOME = [FAQ_PRECIOS] + FAQ_B2B + [FAQ_VENDEN, FAQ_TAMANO, FAQ_EVENTOS, FAQ_PRECIO_FINAL]

begin('index')
H = f'{M}/hoteles'
CR = f'{M}/casinos-y-restaurantes'
index = head('Pizzas congeladas por mayor en Santiago | Desde $4.600 + IVA',
             'Pizzas congeladas por mayor desde 40: $4.600 + IVA con compra semanal o mensual, $5.500 + IVA en compra ocasional. Envío incluido en Santiago oriente.',
             'index', [org_schema(), product_schema('mayor'), faq_schema(FAQ_HOME)]) + nav() + f'''
  <header class="hero">
    <div class="container hero__grid">
      <div class="fade-up">
        <span class="eyebrow">Roble Pizzas · Venta por mayor en Santiago</span>
        <h1>Pizzas congeladas por mayor para <em>hoteles, restaurantes y casinos</em></h1>
        <p class="hero__lead">Pizzas listas para hornear, selladas y congeladas: <strong>{MAYOR_TXT}</strong> cada una si compras {CONSTANTE}, o <strong>{OCA_TXT}</strong> en compras ocasionales desde {MIN_MAY}. El envío va incluido en {COMUNAS_TXT}. Para otras comunas de la Región Metropolitana, cotizamos el despacho.</p>
        <div class="hero__btns">
          <a href="/cotizar{qs(**Q_MUESTRAS())}" class="btn btn-primary">Pedir muestras</a>
          <a href="/cotizar{qs(modalidad='selladas', tipo='Compra por mayor')}" class="btn btn-ghost">Cotizar pizzas</a>
          <a href="https://wa.me/{WA}?text=Hola%20Roble%20Pizzas%2C%20quiero%20comprar%20pizzas%20por%20mayor" target="_blank" rel="noopener" class="btn btn-wsp">{WSP_SVG} WhatsApp</a>
        </div>
        <ul class="hero__facts"><li>Desde {MIN_MAY} pizzas</li><li>Envío incluido en el sector oriente</li><li>7 min de horno, 6 porciones</li></ul>
      </div>
      <div class="hero__media fade-up">
        <div class="hero__img">{img('hero-manos-pizzas.webp', 'Manos tomando porciones de pizza rectangular de una tabla de madera', eager=True)}</div>
        {price_tag(True)}
        <div class="sticker">6 porciones c/u</div>
      </div>
    </div>
  </header>

  <div class="strip" aria-hidden="true">
    <div class="strip__track">
      {''.join(f'<span class="strip__item">{t}</span>' for t in [f'Compra constante {MAYOR_TXT}', f'Compra ocasional {OCA_TXT}', f'Desde {MIN_MAY} pizzas', 'Envío incluido en el sector oriente', 'Listas en 7 minutos', 'No son prepizzas', '6 sabores'] * 2)}
    </div>
  </div>
''' + product(title='Hechas por Come Salvaje, despachadas por Roble Pizzas',
              body='<p>Trabajamos con las pizzas de <strong>Come Salvaje</strong>: masa, salsa y toppings listos, sellados y congelados. Tu equipo solo las hornea 7 minutos en cualquier horno.</p>') + \
    tips('Para negocios', 'Para quién son', [
        ('Hoteles', f'Room service, bar, piscina y menú de noche sin cocinero de pizza. Mira las {A(H, "pizzas congeladas para hoteles")}.'),
        ('Restaurantes y cafeterías', f'Un plato rentable que no ocupa tiempo de cocina. Mira las {A(CR, "pizzas congeladas para restaurantes")}.'),
        ('Casinos de empresa y colegios', 'Porciones iguales y costo fijo.'),
        ('Reventa y minimarkets', 'Formato plano que ocupa poco congelador.')], alt=True) + \
    table_section('Precios por mayor', 'Cuánto cuestan las pizzas por mayor', f'El precio depende de cada cuánto compras. En ambos casos el pedido es desde {MIN_MAY} pizzas.', dos_precios() + mayor_table()) + \
    compra_mensual(alt=True) + photo_band() + flavors(alt=True) + \
    text_section('Servicios', SERV_PREG, f'''
          <p>Cotiza con nosotros. Para tu evento llevamos {SERV_QUE}, desde {MIN_SERV} pizzas. Si tienes dónde hornearlas, también puedes comprar {A(E, 'pizzas para eventos')} selladas a {OCA_TXT} c/u (mínimo {MIN_MAY}).</p>
          <p><a href="/cotizar{qs(modalidad='servicio')}" class="btn btn-dark">Cotiza con nosotros →</a></p>''',
          image='invitados-evento.webp', alt='Invitados compartiendo pizzas en un evento', reverse=True) + \
    faq(FAQ_HOME, alt=True) + cta('¿Compras por mayor?', f'Pide muestras o cotiza tu compra: {DOS_PRECIOS}. {ENVIO}', **Q_MUESTRAS()) + footer()
write('index', index)

# ───────────────────────── POR MAYOR (hub B2B) ─────────────────────────

begin(M)
landing('Pizzas congeladas por mayor | Desde $4.600 + IVA',
    'Pizzas congeladas por mayor en Santiago: $4.600 + IVA si compras 40 o más por semana o mes, $5.500 + IVA en compras ocasionales. Pide muestras.',
    'pizzas congeladas por mayor',
    hero('Pizzas congeladas <em>por mayor</em> en Santiago',
         f'Vendemos pizzas congeladas por mayor en Santiago para hoteles, restaurantes y casinos: <strong>{MAYOR_TXT}</strong> cada una si compras {CONSTANTE}, o <strong>{OCA_TXT}</strong> en compras ocasionales desde {MIN_MAY}. Listas, selladas y para hornear en 7 minutos en cualquier horno, en 6 sabores. {ENVIO}',
         'Venta por mayor', 'tabla-capresse-mechada-ancho.webp', 'Muchas porciones de pizza rectangular Capresse y Mechada sobre una tabla',
         q=dict(modalidad='selladas', pizzas=MIN_MAY, tipo='Compra por mayor'), second=('Pedir muestras', '/cotizar' + qs(**Q_MUESTRAS())), notice=NO_PREPIZZA, mayor=True,
         cta_label=f'Cotizar {MIN_MAY} pizzas →', facts=(f'Constante {MAYOR_TXT}', f'Ocasional {OCA_TXT}', f'Desde {MIN_MAY} unidades', 'Envío incluido en el sector oriente')),
    [text_section('Para quién', '¿Para quién son nuestras pizzas congeladas por mayor?', f'''
          <ul class="checklist">
            <li><strong>Hoteles:</strong> room service, bar, piscina y menú de noche sin cocinero de pizza. Mira las {A(f'{M}/hoteles', 'pizzas congeladas para hoteles')}.</li>
            <li><strong>Restaurantes y cafeterías:</strong> un plato rentable que no ocupa tiempo de cocina: 7 minutos de horno y cero mermas de preparación.</li>
            <li><strong>Casinos de empresa y escolares:</strong> porciones iguales y costo fijo, sin preparación. Mira {A(f'{M}/casinos-y-restaurantes', 'pizzas congeladas para casinos y restaurantes')}.</li>
            <li><strong>Reventa y minimarkets:</strong> formato plano que ocupa poco congelador.</li>
            <li><strong>Empresas:</strong> after office, capacitaciones y celebraciones internas con {A('pizzas-eventos-corporativos', 'pizzas para eventos corporativos')}.</li>
            <li><strong>Colegios y centros de padres:</strong> kermés y actividades con {A('pizzas-para-colegios', 'pizzas para colegios')}.</li>
            <li><strong>Eventos:</strong> si organizas una celebración, revisa las {A(E, 'pizzas para eventos')}, con o sin pizzero.</li>
          </ul>''', image='hero-manos-pizzas.webp', alt='Varias personas tomando porciones de pizza de una tabla'),
     table_section('Precio por unidad', 'Precio de las pizzas congeladas por mayor',
                   f'El precio depende de cada cuánto compras. En ambos casos el pedido es desde {MIN_MAY} pizzas.', dos_precios() + mayor_table(), alt=True).replace('<section class="section section--alt">', '<section class="section section--alt" id="precios">', 1),
     text_section('Formato y almacenamiento', 'Formato plano que ahorra espacio en el congelador', '''
          <p>Cada pizza mide 14×34 cm, viene <strong>sellada y congelada</strong> y tiene un formato plano y rectangular que se apila fácil. Así entran más pizzas en el mismo congelador que con pizzas redondas en caja.</p>
          <ul class="checklist"><li>Guárdalas congeladas hasta el momento de hornear.</li><li>Sacas solo las que vas a usar; el resto sigue sellado.</li><li>Sin bordes: se aprovecha toda la pizza.</li></ul>''',
          image='pizza-pepperoni-pollo-bbq.webp', alt='Dos pizzas rectangulares enteras de 14×34 cm: pepperoni y pollo BBQ'),
     tips('Cómo se hornean', 'Cómo se hornean: 7 minutos en cualquier horno', [
         ('Del congelador', 'Mantenlas congeladas hasta el momento de hornear.'),
         ('Cualquier horno', 'Sirve un horno de casino, de restaurante, eléctrico o a gas.'),
         ('7 minutos', 'Hasta que el queso burbujee y la base quede crujiente.'),
         ('6 porciones', 'Se cortan en porciones parejas y se sirven en bandeja.')], alt=True),
     text_section('Pizzetas y prepizzas', '¿Buscas pizzetas por mayor o prepizzas por mayor?', f'''
          <p>Mucha gente busca pizzetas o prepizzas por mayor. Te lo aclaramos de entrada para que no pierdas tiempo:</p>
          <ul class="checklist"><li><strong>No vendemos prepizzas ni masas solas.</strong> Son pizzas completas, con queso e ingredientes, listas para hornear.</li><li><strong>Vendemos un solo formato:</strong> la pizza rectangular entera de 14×34 cm, que se corta en 6 porciones parejas.</li><li><strong>¿Necesitas porciones más chicas?</strong> El formato rectangular se puede cortar en trozos tipo cóctel: revisa las {A(f'{M}/coctel', 'mini pizzas para cóctel por mayor')}.</li></ul>''',
          image='porciones-coctel.webp', alt='Porciones de pizza rectangular cortadas en trozos parejos', reverse=True),
     photo_band(fotos=(('mesa-evento-pizzas.webp', 'Pizza rectangular cortada en porciones parejas sobre una tabla'),
                       ('pizza-pollo-bbq-pepperoni-manos.webp', 'Pizzas enteras de pollo BBQ y pepperoni recién horneadas'),
                       ('manos-pizzas-ancho.webp', 'Manos tomando porciones de pizza de una tabla'))),
     flavors(alt=True, title='Sabores de las pizzas por mayor'),
     text_section('Despacho', 'Despacho de pizzas congeladas por mayor en Santiago', f'''
          <p>Envío incluido en pedidos desde {MIN_MAY} pizzas en {COMUNAS_TXT}. Para otras comunas de la Región Metropolitana, cotizamos el despacho.</p>
          <p>Si compras todos los meses, te despachamos en la fecha que acordemos. Si además necesitas hornos para un evento puntual, te los podemos facilitar (se cotizan aparte).</p>'''),
     compra_mensual(alt=True),
     cards(MAYOR_HIJAS + ['pizzas-para-colegios', 'pizzas-congeladas-para-eventos'], 'Pizzas congeladas por mayor según tu negocio', eyebrow='Según tu negocio')],
    [('¿Cuánto cuestan las pizzas por mayor?', f'{DOS_PRECIOS}. Un pedido de {MIN_MAY} pizzas sale {clp(sell_total(MIN_MAY, P_MAY))} con IVA en compra constante y {clp(sell_total(MIN_MAY, P_OCA))} con IVA en compra ocasional.'),
     FAQ_B2B[0],
     ('¿Son prepizzas o masas?', 'No. Son pizzas completas, con queso e ingredientes, congeladas y selladas. Solo tienes que hornearlas 7 minutos.'),
     ('¿Cómo se conservan?', 'Congeladas hasta el momento de hornear. Su formato plano y rectangular está pensado para ocupar poco espacio en el congelador.'),
     ('¿En qué horno se hacen?', 'En cualquier horno: de casino, de restaurante, eléctrico o a gas. Están listas en unos 7 minutos.'),
     FAQ_B2B[1],
     FAQ_B2B[2],
     ('¿Puedo mezclar sabores en un pedido?', 'Sí. Puedes pedir un surtido a tu gusto, eligiendo cuántas pizzas de cada sabor, o un aleatorio equitativo entre los 6 sabores.'),
     ('¿Tienen precio para compras recurrentes?', 'Los precios publicados son referenciales. Si compras todos los meses o en volúmenes grandes, cuéntanos en la cotización y lo conversamos en la llamada.'),
     ('¿Cómo se paga?', 'Se reserva con un anticipo del 40% y el saldo se paga antes de la entrega.')],
    products=('mayor',),
    cta_html=cta('Cotiza tus pizzas congeladas por mayor', f'{DOS_PRECIOS}. Pide muestras o cotiza tu compra. {ENVIO}', **Q_MUESTRAS()))

# ── Hoteles
begin(f'{M}/hoteles')
landing('Pizzas congeladas para hoteles | Room service y bar',
    'Pizzas congeladas para hoteles: listas en 7 min para room service, bar y piscina. $4.600 + IVA si compras 40 o más por semana o mes. Pide muestras.',
    'pizzas congeladas para hoteles',
    hero('Pizzas congeladas para hoteles <em>en Santiago</em>',
         'Nuestras pizzas congeladas para hoteles, hechas por Come Salvaje, llegan selladas y congeladas, y se hornean en 7 minutos en el horno que ya tienes. Cada pizza de 14×34 cm da 6 porciones iguales: room service, bar, piscina o coffee break.',
         'Hoteles', 'mesa-evento-pizzas.webp', 'Pizza rectangular cortada en porciones iguales sobre una tabla',
         q=Q_MUESTRAS('Hotel'), second=('Ver costo por porción', '#costo'), notice=NO_PREPIZZA, mayor=True,
         cta_label='Pedir muestras para mi hotel', facts=(f'Compra constante {MAYOR_TXT}', '7 minutos de horno', 'Envío incluido en el sector oriente')),
    [tips('Room service, bar y piscina', 'Por qué funcionan en un hotel', [
         ('Sin pizzero', 'Cualquier persona del turno las hornea.'),
         ('Costo fijo', f'{MAYOR_TXT} por pizza con compra semanal o mensual, ≈ {clp(P_MAY / PORC)} + IVA por porción.'),
         ('Poco congelador', 'Formato plano que ocupa poco congelador.'),
         ('Seis sabores', 'Con vegetariana y solo queso.')]),
     table_section('Costos', 'Cuánto cuesta cada porción', f'Con compra constante ({MAYOR_TXT} por pizza) cada porción te sale a {MAYOR_POR_PORCION}. Con compra ocasional ({OCA_TXT} por pizza), a {OCA_POR_PORCION}.',
                   mayor_table(), alt=True).replace('<section class="section section--alt">', '<section class="section section--alt" id="costo">', 1),
     compra_mensual(tipo='Hotel', cta_label='Pedir muestras para mi hotel'),
     text_section('Despacho', 'Despacho', f'''
          <p>Envío incluido en pedidos desde {MIN_MAY} pizzas en {COMUNAS_TXT}. Hoteles de otras comunas de la RM: cotizamos el despacho.</p>''', alt_bg=True),
     flavors(title='Sabores de las pizzas congeladas para hoteles')],
    [('¿Necesito un horno especial o un pizzero?', 'No. Cualquier persona del turno las hornea en el horno que ya tienes; están listas en unos 7 minutos.'),
     ('¿Cuántas porciones salen de cada pizza?', f'6 porciones iguales. Con el precio de compra constante, {MAYOR_TXT} por pizza, cada porción sale a {MAYOR_POR_PORCION}.'),
     FAQ_B2B[0], FAQ_B2B[1], FAQ_B2B[2],
     ('¿Tienen opciones sin carne?', 'Sí: la Vegetariana (tomate deshidratado, alcachofa, champiñón y aceitunas) y la de solo queso.')],
    products=('mayor',), related=(f'{M}/casinos-y-restaurantes', 'pizzas-congeladas-para-eventos'),
    cta_html=cta('Pide muestras para tu hotel', f'Cuéntanos cuántas pizzas calculas comprar al mes. {DOS_PRECIOS}. {ENVIO}', label='Pedir muestras para mi hotel', **Q_MUESTRAS('Hotel')))

# ── Casinos y restaurantes
begin(f'{M}/casinos-y-restaurantes')
por_porcion = MAYOR_POR_PORCION
landing('Pizzas congeladas para casinos y restaurantes | Roble Pizzas',
    f'Pizzas congeladas para casinos y restaurantes: {MAYOR_TXT} c/u si compras {MIN_MAY} o más por semana o mes. 7 minutos de horno, cero preparación.',
    'pizzas congeladas para restaurantes',
    hero('Pizzas congeladas para <em>casinos y restaurantes</em>',
         f'Pizzas congeladas para restaurantes, cafeterías, casinos de empresa y casinos escolares: {MAYOR_TXT} cada una si compras {CONSTANTE}, o {OCA_TXT} en compras ocasionales desde {MIN_MAY}. Llegan listas y selladas: las horneas 7 minutos y las cortas en 6 porciones parejas. Cero preparación en tu cocina.',
         'Casinos y restaurantes', 'pizza-pepperoni-pollo-bbq-ancho.webp', 'Pizzas rectangulares de pepperoni y pollo BBQ recién horneadas',
         q=dict(modalidad='selladas', pizzas=MIN_MAY, tipo='Casino o restaurante'), second=('Ver costo por porción', '#costo'), notice=NO_PREPIZZA, mayor=True,
         facts=(f'Porción a {clp(P_MAY / PORC)} + IVA', '7 minutos de horno', 'Se guardan planas')),
    [tips('Por qué funcionan', 'Pizzas precocidas para tu negocio, sin preparación', [
         ('Porciones parejas', 'Cada pizza de 14×34 cm se corta en 6 porciones iguales: fácil de servir y de costear por porción.'),
         ('7 minutos de horno', 'De congelada a la bandeja en una tanda, en el horno que ya tienes.'),
         ('Cero preparación', 'Nada que amasar, cortar ni armar. Menos tiempo de cocina y menos mermas.'),
         ('Se guardan planas', 'El formato plano y sellado ocupa poco espacio en el congelador.')]),
     table_section('Costos', 'Cuánto cuesta cada porción', f'Con compra constante ({MAYOR_TXT} por pizza) cada porción te sale a {por_porcion}. Con compra ocasional ({OCA_TXT} por pizza), a {OCA_POR_PORCION}.',
                   mayor_table(), alt=True).replace('<section class="section section--alt">', '<section class="section section--alt" id="costo">', 1),
     text_section('Casinos', 'Pizzas congeladas para restaurantes, casinos de empresa y casinos escolares', f'''
          <p>En un casino el desafío es servir a mucha gente en poco tiempo. Las pizzas selladas se hornean por tandas de 7 minutos y salen en porciones iguales, así cada bandeja rinde lo mismo.</p>
          <ul class="checklist"><li><strong>Casinos de empresa:</strong> una alternativa distinta al menú del día, o para turnos y celebraciones internas.</li><li><strong>Casinos escolares:</strong> la de Queso es ideal para los más chicos y hay una Vegetariana para quienes no comen carne.</li><li><strong>Restaurantes y cafeterías:</strong> si buscas congelados por mayor para tu negocio, es un producto que no necesita preparación.</li></ul>
          <p>Es el mismo producto que vendemos como {A('pizzas-congeladas-para-eventos', 'pizzas congeladas para eventos')}; para compras de negocio revisa también el hub de {A(M, 'pizzas congeladas por mayor')}.</p>''',
          image='tabla-capresse-mechada.webp', alt='Pizzas rectangulares cortadas en porciones iguales, listas para servir en bandeja'),
     flavors(alt=True)],
    [('¿Necesito un horno especial?', 'No. Sirve el horno que ya tienes en tu cocina o casino; las pizzas están listas en unos 7 minutos.'),
     ('¿Cómo las guardo?', 'Congeladas hasta el momento de hornear. El formato plano y sellado ocupa poco espacio en el congelador.'),
     ('¿Cuántas porciones salen de cada pizza?', f'6 porciones parejas. Con el precio de compra constante, {MAYOR_TXT} por pizza, cada porción sale a {por_porcion}.'),
     ('¿Cuál es el pedido mínimo?', f'{MIN_MAY} pizzas, repartidas entre los 6 sabores como quieras.'),
     ('¿Pueden despachar todos los meses?', 'Si necesitas pedidos periódicos, cuéntanos tu volumen en la cotización y coordinamos frecuencia y despacho en la llamada.'),
     FAQ_B2B[1],
     FAQ_B2B[2]],
    products=('mayor',), related=(f'{M}/hoteles', 'pizzas-congeladas-para-eventos', 'pizzas-para-colegios'),
    cta_html=cta('Cotiza las pizzas para tu casino o restaurante', f'{DOS_PRECIOS}. Te llamamos para coordinar despacho y frecuencia.', modalidad='selladas', pizzas=MIN_MAY, tipo='Casino o restaurante'))

# ── Pizzas para cóctel [CONFIRMAR]
begin(f'{M}/coctel')
landing('Mini pizzas para cóctel por mayor | Roble Pizzas',
    'Mini pizzas para cóctel por mayor: pizza rectangular de 14×34 cm que se corta en porciones tipo cóctel. Selladas y listas en 7 minutos. Santiago.',
    'mini pizzetas por mayor',
    hero('Pizzas para <em>cóctel</em> por mayor',
         'Si buscas mini pizzetas por mayor para un cóctel, nuestra pizza rectangular de 14×34 cm es la alternativa: se corta en porciones chicas y parejas, ideales para pasar en bandeja. Llegan selladas y se hornean en 7 minutos.',
         'Cóctel', 'porciones-coctel.webp', 'Porciones de pizza cortadas en trozos tipo cóctel',
         q=dict(modalidad='selladas', compra='ocasional', tipo='Cóctel'), second=('Ver precios', '#modalidades'), mayor=True,
         facts=('Porciones tipo cóctel', '7 minutos de horno', f'Desde {MIN_MAY} pizzas')),
    [text_section('El formato', 'Mini pizzetas por mayor, cortadas de una pizza rectangular', f'''
          <p>No vendemos pizzetas individuales: vendemos una pizza rectangular sin bordes que, por su forma, se corta en trozos chicos y parejos. Así tienes bocados tipo mini pizza para cóctel sin pagar por pizzetas sueltas.</p>
          <ul class="checklist"><li><strong>Corte normal:</strong> 6 porciones por pizza.</li><li><strong>Corte cóctel:</strong> porciones más chicas para pasar en bandeja.</li><li><strong>Sin bordes:</strong> todos los trozos quedan con ingredientes.</li></ul>
          {ph("[CONFIRMAR: ¿ofrecemos el corte cóctel? ¿Cuántos trozos salen por pizza?]", wide=True)}''',
          image='tabla-capresse-mechada.webp', alt='Tabla con porciones chicas de pizza Capresse y Mechada'),
     table_section('Venta de pizzetas por mayor', 'Precio de las mini pizzas por mayor', f'Precio por pizza entera: {DOS_PRECIOS}. Tú decides el corte.', mayor_table(), alt=True),
     plans(tipo='Cóctel'),
     flavors(alt=True)],
    [('¿Venden pizzetas individuales?', 'No. Vendemos la pizza rectangular entera de 14×34 cm, que se corta en porciones chicas tipo cóctel.'),
     ('¿Cuántas pizzas necesito para un cóctel?', f'{RULE}'),
     ('¿Cuál es el pedido mínimo?', f'{MIN_MAY} pizzas selladas a {OCA_TXT} c/u en compra ocasional, o {MIN_SERV} con horno y pizzero (se cotiza).'),
     ('¿Sirven para pasar en bandeja?', 'Sí. Al no tener bordes, los trozos quedan parejos y se toman con la mano.')],
    related=(f'{M}/casinos-y-restaurantes', 'catering-para-eventos-santiago', 'pizzas-eventos-corporativos'),
    cta_html=cta('Cotiza tus pizzas para cóctel', 'Indica cantidad y sabores; en la llamada vemos el corte y la logística.', modalidad='selladas', compra='ocasional', tipo='Cóctel'))

# ── Reventa y distribución [CONFIRMAR]
begin(f'{M}/reventa')
b2b_form = f'''
  <section class="section section--alt" id="formulario">
    <div class="container">
      <div class="section-head text-center fade-up"><span class="eyebrow">Formulario B2B</span><h2>Proveedor de pizzas congeladas: cuéntanos de tu negocio</h2><p>¿Quieres pizzas congeladas para vender? Déjanos tus datos y tu volumen estimado, y te contactamos para conversar condiciones.</p></div>
      <form class="form-card fade-up" data-wsp-form="Reventa / distribución" novalidate>
        <div class="q-grid">
          <div class="field"><label for="b-empresa">Empresa *</label><input id="b-empresa" data-label="Empresa" required autocomplete="organization" placeholder="Razón social o nombre de fantasía"></div>
          <div class="field"><label for="b-rut">RUT de la empresa *</label><input id="b-rut" data-label="RUT" data-rut required placeholder="76.123.456-7"></div>
          <div class="field"><label for="b-volumen">Volumen mensual estimado (pizzas) *</label><input id="b-volumen" data-label="Volumen mensual estimado" type="number" min="1" inputmode="numeric" required placeholder="Ej: 80"></div>
          <div class="field"><label for="b-comuna">Comuna *</label><input id="b-comuna" data-label="Comuna" required autocomplete="address-level2" placeholder="Ej: Maipú"></div>
          <div class="field"><label for="b-nombre">Tu nombre *</label><input id="b-nombre" data-label="Contacto" required autocomplete="name"></div>
          <div class="field"><label for="b-wsp">WhatsApp *</label><input id="b-wsp" data-label="WhatsApp" type="tel" required autocomplete="tel" placeholder="+56 9 XXXX XXXX"></div>
          <div class="field full"><label for="b-email">Email</label><input id="b-email" data-label="Email" type="email" autocomplete="email" placeholder="nombre@empresa.cl"></div>
          <div class="field full"><label for="b-com">¿Qué tipo de negocio tienes?</label><textarea id="b-com" data-label="Comentarios" placeholder="Almacén, minimarket, distribuidora, cafetería…"></textarea></div>
        </div>
        <p class="form-err" data-form-err hidden></p>
        <button type="submit" class="btn btn-primary btn-block">Enviar solicitud</button>
        <div class="done-box" data-form-done hidden>
          <h3>¡Listo! Tu solicitud está preparada</h3>
          <p>Último paso: envíanosla por WhatsApp con el resumen ya escrito. Te contactamos para agendar una llamada y conversar condiciones.</p>
          <a href="#" class="btn btn-wsp" data-done-wsp target="_blank" rel="noopener">{WSP_SVG} Continuar por WhatsApp</a>
        </div>
      </form>
    </div>
  </section>
'''
landing('Proveedor de pizzas congeladas para reventa | Santiago',
    'Proveedor de pizzas congeladas para almacenes, minimarkets y distribuidoras en Santiago. Pizzas selladas en 6 sabores. Cuéntanos tu volumen mensual.',
    'proveedor de pizzas congeladas',
    hero('Proveedor de pizzas congeladas <em>para tu negocio</em>',
         'Somos proveedor de pizzas congeladas en Santiago: pizzas rectangulares de 14×34 cm, listas y selladas, en 6 sabores. Si tienes un almacén, minimarket, cafetería o distribuidora y quieres vender pizzas congeladas, cuéntanos tu volumen.',
         'Reventa y distribución', 'pizza-pepperoni-pollo-bbq.webp', 'Pizza de pepperoni y pizza de pollo BBQ enteras sobre tabla de madera',
         q=dict(modalidad='selladas', pizzas=MIN_MAY, tipo='Reventa o distribución'), second=('Ir al formulario', '#formulario'), notice=NO_PREPIZZA, mayor=True,
         cta_label='Cotizar ahora →', facts=('Pizzas selladas', '6 sabores', 'Santiago y RM')),
    [text_section('Distribuidor', '¿Buscas un distribuidor de pizzas congeladas?', f'''
          <ul class="checklist"><li><strong>Precio por mayor:</strong> {DOS_PRECIOS}.</li><li><strong>Producto listo:</strong> pizzas completas, congeladas y selladas, que tu cliente hornea en 7 minutos.</li><li><strong>Formato plano:</strong> ocupa poco espacio en tu congelador o vitrina.</li><li><strong>6 sabores:</strong> Pepperoni, Pollo BBQ, Mechada, Capresse, Vegetariana y Queso.</li><li><strong>Despacho:</strong> {ENVIO}</li></ul>
          {ph("[CONFIRMAR: ¿vendemos a revendedores? Condiciones, precio mayorista y rotulación del envase para venta a público]", wide=True)}''',
          image='pizza-pollo-bbq-pepperoni-manos.webp', alt='Pizzas rectangulares enteras de pollo BBQ y pepperoni'),
     b2b_form, flavors()],
    [('¿Venden pizzas congeladas para revender?', 'Sí, para negocios que quieran ofrecer pizzas congeladas a sus clientes. Completa el formulario con tu volumen estimado y conversamos condiciones.'),
     ('¿Cuál es el precio para reventa?', f'{DOS_PRECIOS}.'),
     ('¿Despachan a mi comuna?', FAQ_B2B[1][1]),
     ('¿Necesito RUT para comprar?', 'Para reventa te pedimos los datos de tu empresa, incluido el RUT, para emitir la documentación de la compra.')],
    products=('mayor',), related=(f'{M}/casinos-y-restaurantes', 'pizzas-congeladas-para-eventos'),
    cta_html=cta('¿Quieres vender nuestras pizzas?', 'Escríbenos con tu volumen estimado y te contactamos.', modalidad='selladas', tipo='Reventa o distribución'))

# ───────────────────────── PIZZAS PARA EVENTOS (hub) ─────────────────────────

begin(E)
compare = simple_table(('', 'Con horno y pizzero', 'Pizzas selladas'), [
    ('Precio', 'Se cotiza según tu evento', f'{OCA_TXT} por pizza ({OCA_CON_IVA} con IVA)'),
    ('Garzón', 'Si lo necesitas, se cotiza', 'No incluye'),
    ('Mínimo', f'{MIN_SERV} pizzas', f'{MIN_MAY} pizzas'),
    ('Horno', 'Horno clásico industrial y gas incluidos', 'El tuyo, o te lo facilitamos (se cotiza aparte)'),
    ('Quién hornea', 'Una persona de nuestro equipo', 'Tú o tu equipo, en 7 minutos'),
    ('Ideal para', 'Desentenderte de la comida', 'Lugares con cocina o casino')],
    f'Precios referenciales en CLP. {ENVIO}')
landing('Pizzas para eventos en Santiago | Con horno y pizzero',
    'Pizzas para eventos en Santiago: con horno y pizzero en tu evento desde 35 pizzas, o selladas para hornear tú desde 40. 6 sabores. Cotiza online.',
    'pizzas para eventos',
    hero('Pizzas para eventos en <em>Santiago</em>',
         f'Pizzas para eventos en Santiago, vendidas por cantidad: con horno y pizzero en tu evento, o selladas para que las hornees tú en 7 minutos. 6 sabores, desde {MIN_EVT} pizzas, y llegamos a domicilio en toda la Región Metropolitana.',
         'Eventos', 'manos-pizzas-ancho.webp', 'Invitados tomando porciones de pizza en un evento',
         facts=('Precio por pizza', f'Desde {MIN_EVT} pizzas', 'Santiago y RM')),
    [table_section('Compara', 'Pizzas para eventos: las 2 modalidades', 'El mismo producto, dos formas de servirlo.', compare),
     plans(alt=True, lead='servicio', title='Elige la modalidad para tu evento'),
     calc(),
     cards(EVENTOS, 'Pizzas para eventos según la ocasión', alt=True),
     text_section('Pizza party', 'Pizza party: el horno y el pizzero van a tu evento', f'''
          <p>Una {A('pizza-party-santiago', 'pizza party en Santiago')} es la forma más simple de tener pizzas recién salidas toda la noche: llevamos un horno clásico industrial, el gas y una persona que hornea, corta y sirve.</p>
          <p>{SERV_PREG} Cotiza con nosotros {SERV_QUE}, desde {MIN_SERV} pizzas. Los precios de las pizzas están en {A('pizza-party-precios', 'precios de pizza party')}.</p>''',
          image='pizza-pollo-bbq-pepperoni-manos.webp', alt='Pizzas recién horneadas de pollo BBQ y pepperoni en un evento'),
     text_section('Catering', 'Catering de pizzas, sin complicaciones', f'''
          <p>Si estás comparando banqueteras, el {A('catering-para-eventos-santiago', 'catering de pizzas')} es una alternativa más simple: pagas por pizza, eliges los sabores y no hay que montar una cocina.</p>
          <ul class="checklist"><li>Presupuesto claro: cantidad × precio por pizza.</li><li>Porciones que se comen de pie, sin platos ni cubiertos.</li><li>Para eventos grandes, revisa las {A('pizzas-eventos-masivos', 'pizzas para eventos masivos')}.</li></ul>''',
          image='mesa-evento-pizzas.webp', alt='Mesa de evento con tabla de pizzas, servilletas y vasos', alt_bg=True, reverse=True),
     flavors(), steps(alt=True)],
    [('¿Cuánto cuestan las pizzas para eventos?', f'Selladas, {OCA_TXT} por pizza (mínimo {MIN_MAY}). {SERV_TXT} Precios referenciales.'),
     ('¿Llevan pizzas para eventos a domicilio?', 'Sí, en Santiago y la Región Metropolitana. Con horno y pizzero llegamos con todo al lugar; con pizzas selladas te las llevamos congeladas. El día y la hora los coordinamos en la llamada.'),
     ('¿Cuántas pizzas necesito por persona?', FAQ_CUANTAS[1]),
     ('¿Con cuánta anticipación debo cotizar?', 'Con al menos 4 días. En temporada alta (noviembre a enero) conviene escribir antes para asegurar tu fecha.'),
     FAQ_PRECIO_FINAL],
    related=('pizza-party-santiago', 'catering-para-eventos-santiago', G),
    cta_html=cta('Cotiza las pizzas para tu evento'))

# ── Con horno y pizzero
begin('pizzas-con-horno-para-eventos')
landing('Pizzas con horno y pizzero para tu evento | Roble Pizzas',
    f'Servicio de pizzas para eventos: llevamos horno industrial y un pizzero que hornea y sirve. Desde {MIN_SERV} pizzas. Cotiza con nosotros.',
    'servicio de pizzas para eventos',
    hero('Pizzas con <em>horno y pizzero</em> en tu evento',
         f'Nuestro servicio de pizzas para eventos incluye un horno clásico industrial, el gas y una persona que hornea y sirve durante tu evento. Tú eliges cuántas pizzas y qué sabores, desde {MIN_SERV} pizzas. Cotiza con nosotros.',
         'Con horno y pizzero', 'manos-pizzas-ancho.webp', 'Invitados sirviéndose pizza recién horneada en un evento',
         q=dict(modalidad='servicio'), facts=('Pizzero, horno y gas', 'Garzón si lo necesitas', f'Desde {MIN_SERV} pizzas')),
    [text_section('Qué incluye', 'Qué incluye el servicio de pizzas para eventos', f'''
          <ul class="checklist"><li><strong>Las pizzas</strong> que elijas, repartidas entre los 6 sabores.</li><li><strong>Un horno clásico industrial</strong> instalado en el lugar del evento.</li><li><strong>Una persona</strong> que hornea, corta y sirve durante el servicio.</li></ul>
          <p><strong>El servicio se cotiza según tu evento</strong>, desde {MIN_SERV} pizzas. Cuéntanos el lugar, la fecha y cuántos van; en la llamada revisamos qué necesitas (pizzero, horno, gas, garzón) y te confirmamos el total.</p>''',
          image='equipo-roble-evento.webp', alt='Equipo de Roble Pizzas sirviendo pizza durante un evento', alt_bg=True),
     tips('El día del evento', 'Un pizzero para eventos que hornea y sirve', [
         ('Llegamos antes', 'Instalamos el horno con tiempo para tener todo listo antes del servicio.'),
         ('Primeras tandas', 'Cada tanda está lista en unos 7 minutos, así las primeras pizzas salen rápido.'),
         ('Servicio continuo', 'Se hornea, corta y sirve en porciones mientras dure el pedido.'),
         ('Cerramos', 'Al terminar retiramos el horno y dejamos el espacio ordenado.')]),
     text_section('Solo hornos', '¿Tienes quién hornee y te falta el horno?', f'''
          <p>Si compras {A('pizzas-congeladas-para-eventos', 'pizzas congeladas para eventos')} y prefieres hornearlas tú o tu equipo, también te podemos <strong>facilitar hornos</strong>. Se cotizan aparte según cantidad y fechas.</p>''', alt_bg=True),
     plans(lead='servicio'), flavors(alt=True)],
    [('¿Qué incluye el servicio de pizzas para eventos?', f'Las pizzas, un horno clásico industrial, el gas y una persona que hornea y sirve durante tu evento. Si lo necesitas, sumamos un garzón. {SERV_TXT}'),
     ('¿Es como un carrito de comida para eventos?', 'Es una experiencia parecida: hay pizzas saliendo del horno durante todo el evento, preparadas frente a tus invitados. La diferencia es que no llevamos un carro, sino un horno clásico industrial, el gas y una persona que hornea y sirve.'),
     ('¿Pueden facilitarme solo el horno?', 'Sí, para pedidos de pizzas selladas. Se cotiza aparte según la cantidad de hornos y las fechas.'),
     ('¿Qué necesito tener en el lugar?', 'Lo revisamos en la llamada: espacio para el horno, acceso y horarios. Así llegamos preparados.'),
     ('¿Cuánto demora cada pizza?', 'Unos 7 minutos por tanda, por eso el servicio mantiene un ritmo constante.'),
     FAQ_PRECIO_FINAL],
    products=('servicio',), related=('pizza-party-santiago', 'catering-para-eventos-santiago', 'pizzas-eventos-masivos'),
    cta_html=cta(SERV_PREG, f'Cotiza con nosotros {SERV_QUE} para tu evento, desde {MIN_SERV} pizzas. Te llamamos para coordinar.', label='Cotiza con nosotros →', modalidad='servicio'))

# ── Pizzas selladas
begin('pizzas-congeladas-para-eventos')
landing('Pizzas congeladas para eventos, listas en 7 minutos',
    f'Pizzas congeladas para eventos: selladas y listas en 7 minutos en cualquier horno. {OCA_TXT} c/u ({OCA_CON_IVA} con IVA) desde {MIN_MAY} pizzas.',
    'pizzas congeladas para eventos',
    hero('Pizzas congeladas para eventos: <em>tú las horneas</em>',
         f'Pizzas congeladas para eventos, listas y selladas: las horneas tú en 7 minutos en cualquier horno. Pizzas rectangulares de 14×34 cm a {OCA_TXT} cada una ({OCA_CON_IVA} con IVA), desde {MIN_MAY} unidades.',
         'Pizzas selladas', 'pizza-pepperoni-pollo-bbq-ancho.webp', 'Pizzas rectangulares de pepperoni y pollo BBQ recién horneadas',
         q=dict(modalidad='selladas'), facts=(f'Desde {MIN_MAY} pizzas', 'Cualquier horno', 'Formato que ahorra espacio')),
    [text_section('Paso a paso', 'Cómo se preparan las pizzas congeladas para eventos', '''
          <ul class="checklist"><li><strong>Guárdalas congeladas</strong> hasta el momento de hornear. Su formato plano ocupa poco espacio.</li><li><strong>Precalienta el horno</strong>: sirve cualquier tipo de horno.</li><li><strong>Hornea unos 7 minutos</strong>, hasta que el queso burbujee y la base quede crujiente.</li><li><strong>Corta en 6 porciones</strong> y sirve en tablas o bandejas.</li></ul>
          <p>Junto con tu pedido te enviamos las indicaciones de horneado.</p>''',
          image='pizza-pepperoni-pollo-bbq.webp', alt='Pizzas rectangulares enteras de pepperoni y pollo BBQ recién horneadas', alt_bg=True),
     text_section('Precocidas', '¿Son pizzas precocidas?', f'''
          <p>Sí: son pizzas precocidas y congeladas en su punto, con queso e ingredientes. No tienes que amasar ni armar nada, solo hornear 7 minutos.</p>
          <p>¿Compras para un casino, restaurante o empresa? Es el mismo producto que vendemos como {A(M, 'pizzas congeladas por mayor')}, con envío incluido en el sector oriente de Santiago.</p>''',
          image='tabla-capresse-mechada.webp', alt='Pizzas Capresse y Mechada cortadas en porciones sobre una tabla', reverse=True),
     plans(lead='selladas', alt=True, title='Selladas o con horno y pizzero'),
     text_section('¿No tienes horno?', 'Te facilitamos hornos', f'''
          <p>Si el lugar de tu evento no tiene horno, o tiene uno solo y necesitas más ritmo, <strong>te podemos facilitar hornos</strong>. Se cotizan aparte según cantidad y fechas.</p>
          <p>Y si prefieres desentenderte, elige el {A('pizzas-con-horno-para-eventos', 'servicio de pizzas con horno y pizzero')}.</p>''',
          image='porciones-coctel.webp', alt='Porciones de pizza recién horneadas sobre tabla de madera'),
     flavors(alt=True)],
    [('¿En qué horno se pueden hacer?', 'En cualquier tipo de horno. Están listas en unos 7 minutos, hasta que el queso burbujee y la base quede crujiente.'),
     ('¿Cuál es el pedido mínimo?', f'{MIN_MAY} pizzas, a {OCA_TXT} cada una ({OCA_CON_IVA} con IVA). Precio referencial.'),
     ('¿Cuánto rinde cada pizza?', 'Cada pizza de 14×34 cm rinde 6 porciones. Calculamos 4 porciones por persona más un margen: 0,7 pizzas por invitado.'),
     ('¿Cómo las mantengo hasta el evento?', 'Congeladas hasta el momento de hornear. Su formato plano está pensado para ocupar poco espacio en el congelador.'),
     ('¿Y si no tengo horno?', 'Te podemos facilitar hornos (se cotizan aparte) o puedes elegir la modalidad con horno y pizzero.')],
    products=('mayor',), related=(M, 'pizza-para-fiestas', 'pizzas-para-trasnoche'),
    cta_html=cta('Pide tus pizzas congeladas', f'Desde {MIN_MAY} pizzas. Elige sabores, ve el precio al instante y coordinamos la entrega en una llamada.', modalidad='selladas'))

# ── Pizza party
begin('pizza-party-santiago')
landing('Pizza party en Santiago | Horno y pizzero incluidos',
    f'Pizza party en Santiago con horno y pizzero en tu evento: pizzas saliendo cada 7 minutos, desde {MIN_SERV} pizzas. Cotiza con nosotros.',
    'pizza party',
    hero('Pizza party en <em>Santiago</em>',
         'Una pizza party en tu casa, oficina o salón: llegamos con un horno clásico industrial y un pizzero que hornea, corta y sirve pizzas recién salidas durante todo el evento. Tú solo eliges cuántas y de qué sabores.',
         'Pizza party', 'pizza-pollo-bbq-pepperoni-manos.webp', 'Pizzas recién salidas del horno en una pizza party',
         q=dict(modalidad='servicio', tipo='Pizza party'), facts=('Pizzero, horno y gas', f'Mínimo {MIN_SERV} pizzas', 'Tandas de 7 minutos')),
    [text_section('Qué incluye', 'Servicio de pizza party: qué incluye', f'''
          <ul class="checklist"><li>Horno clásico industrial en el lugar</li><li>Una persona que hornea, corta y sirve</li><li>Pizzas saliendo cada 7 minutos, en los sabores que elijas</li></ul>
          <p>El pedido mínimo es de <strong>{MIN_SERV} pizzas</strong> (≈{MIN_SERV * PORC} porciones), que alcanzan para unas <strong>{MIN_SERV * 10 // 7} personas</strong> con 4 porciones por persona más un margen. Desde ahí sumas las que necesites y te cotizamos el servicio completo.</p>''',
          image='manos-pizzas-ancho.webp', alt='Invitados tomando porciones de pizza en una pizza party', alt_bg=True),
     tips('Ocasiones', 'Catering pizza party para cada celebración', [
         ('Cumpleaños', f'Una pizza party en casa o en un salón. Mira las {A("pizzas-para-cumpleanos", "pizzas para cumpleaños")}.'),
         ('Empresas', f'After office y aniversarios: revisa las {A("pizzas-eventos-corporativos", "pizzas para eventos corporativos")}.'),
         ('Matrimonios', f'Para la fiesta o el trasnoche: {A("pizza-para-matrimonios", "pizzas para matrimonios")}.'),
         ('Fiestas', f'En la casa o la parcela: {A("pizza-para-fiestas", "pizzas para fiestas")}.')]),
     table_section('Referencia', 'Precio de una pizza party según invitados', REF_SUB, ref_table((50, 70, 100, 150, 200, 300)), alt=True),
     plans(lead='servicio'), flavors(alt=True)],
    [('¿Qué es una pizza party?', 'Es un servicio en que llevamos el horno y una persona que hornea las pizzas en tu evento, para que se sirvan recién salidas durante toda la celebración.'),
     ('¿Cuánto cuesta una pizza party?', f'{SERV_TXT} Si prefieres hornearlas tú, las pizzas selladas cuestan {OCA_TXT} cada una, desde {MIN_MAY}.'),
     ('¿Hacen pizza party a domicilio?', 'Sí, en Santiago y la Región Metropolitana: en tu casa, la oficina, un salón o una parcela. Revisamos espacio y acceso en la llamada.'),
     ('¿Qué sabores hay?', 'Pepperoni, Pollo BBQ, Mechada, Capresse, Vegetariana y Queso. Puedes pedir un surtido a tu gusto o aleatorio equitativo entre los 6.')],
    products=('servicio',), related=('catering-para-eventos-santiago', 'pizzas-para-cumpleanos'),
    cta_html=cta('Arma tu pizza party', f'Cotiza con nosotros {SERV_QUE}, desde {MIN_SERV} pizzas. Te llamamos para coordinar.', modalidad='servicio', tipo='Pizza party'))

# ── Precios pizza party
begin('pizza-party-precios')
landing('Precios de pizza party 2026 | Roble Pizzas',
    f'Precios de pizza party 2026 en Santiago: pizzas selladas a {OCA_TXT} c/u y servicio con horno y pizzero a cotizar. Tabla por invitados.',
    'precios de pizza party',
    hero('Precios de <em>pizza party</em>',
         f'Los precios de pizza party en Roble Pizzas se calculan por pizza, no por persona: {OCA_TXT} por pizza sellada (mínimo {MIN_MAY}). {SERV_PREG} Cotiza con nosotros {SERV_QUE}. Abajo tienes ejemplos por número de invitados.',
         'Precios 2026', 'tabla-capresse-mechada-ancho.webp', 'Tabla con porciones de pizza para un evento',
         second=('Ver tabla por invitados', '#por-invitados'), facts=(f'Selladas {OCA_TXT}', 'Servicios a cotizar', 'Anticipo 40%')),
    [table_section('Por modalidad', 'Precios de pizza party por modalidad', 'Precio por pizza, mínimo y qué incluye cada opción.', simple_table(
         ('Modalidad', 'Precio por pizza', 'Mínimo', 'Pedido mínimo', 'Incluye'),
         [('Con horno y pizzero', 'A cotizar', f'{MIN_SERV} pizzas', 'A cotizar', 'Pizzas, horno industrial, gas y una persona que hornea y sirve; garzón si lo necesitas'),
          ('Pizzas selladas', OCA_TXT, f'{MIN_MAY} pizzas', clp(sell_total(MIN_MAY)) + ' con IVA', 'Pizzas congeladas para hornear tú; hornos opcionales aparte')],
         f'Precios referenciales en CLP; pueden variar según requerimientos especiales. {ENVIO}')),
     table_section('Por persona', 'Pizza party: precios por persona según invitados', REF_SUB, ref_table((30, 50, 80, 100, 150, 200, 300, 500), per_person=True), alt=True).replace('<section class="section section--alt">', '<section class="section section--alt" id="por-invitados">', 1),
     text_section('Qué puede cambiar', '¿Por qué es un precio referencial?', f'''
          <p>El precio por pizza sellada es fijo, pero cada evento es distinto. Cuando nos envías tu cotización, agendamos una llamada para confirmar el total.</p>
          <ul class="checklist"><li><strong>Comuna del evento:</strong> trabajamos en Santiago y la Región Metropolitana.</li><li><strong>Hornos adicionales</strong> si compras pizzas selladas y no tienes horno.</li><li><strong>Requerimientos especiales</strong> de horario o del lugar.</li></ul>
          <p>¿No sabes cuántas pedir? Usa la guía {A(G, '¿cuántas pizzas por persona?')}</p>'''),
     plans(alt=True)],
    [('¿Cuánto cuesta una pizza party por persona?', f'Con 0,7 pizzas por invitado, para 100 personas las pizzas selladas salen unos {clp(sell_total(npz(100)) / 100)} por persona, con IVA. {SERV_TXT} El mínimo de selladas, {MIN_MAY} pizzas, alcanza para unos {next(g for g in range(1, 9999) if npz(g + 1) > MIN_MAY)} invitados.'),
     ('¿Cuál es el pedido mínimo en pesos?', f'Con pizzas selladas, {MIN_MAY} pizzas: {clp(sell_total(MIN_MAY))} con IVA. {SERV_TXT}'),
     ('¿Cobran por persona?', f'No, cobramos por pizza. Si sumas servicios, se cotizan según tu evento. Así ajustas la cantidad a tus invitados, y en la llamada te confirmamos el total.'),
     ('¿Cuánto cuestan los hornos si compro selladas?', 'Se cotizan aparte según la cantidad de hornos y las fechas. Márcalo en el cotizador y lo vemos en la llamada.'),
     ('¿Cómo se paga?', FAQ_RESERVA[1])],
    related=('pizza-party-santiago', G, 'pizzas-para-100-personas'),
    cta_html=cta('Cotiza tu pizza party', 'Elige cuántas pizzas quieres en el cotizador, sin calcular por persona: ves el total de las pizzas selladas al instante y te cotizamos los servicios que necesites.', tipo='Pizza party'))

# ── Catering de pizzas
begin('catering-para-eventos-santiago')
landing('Catering de pizzas para eventos en Santiago',
    f'Catering de pizzas para eventos en Santiago: servicio con pizzero, horno, gas y garzón a cotizar, o pizzas selladas a {OCA_TXT} c/u.',
    'catering de pizzas',
    hero('Catering de pizzas <em>para eventos</em>',
         'Nuestro catering de pizzas es una alternativa simple al catering tradicional: pagas por pizza, eliges los sabores y llevamos el horno y un pizzero a tu evento en Santiago. O te entregamos las pizzas selladas para que las hornees tú.',
         'Catering de pizzas', 'manos-pizzas-ancho.webp', 'Invitados sirviéndose pizza en un evento con catering',
         q=dict(modalidad='servicio'), facts=('Precio por pizza', 'Horno y pizzero', 'Santiago y RM')),
    [table_section('Qué incluye', 'Así es nuestro catering de pizzas', 'Dos modalidades, el mismo producto.', compare),
     tips('Buffet', 'Buffet de pizzas para eventos: así se sirve', [
         ('Tandas de 7 minutos', 'Las pizzas salen del horno en tandas, así la mesa nunca queda vacía.'),
         ('Porciones parejas', 'Cada pizza se corta en 6 porciones iguales, listas para tomar con la mano.'),
         ('Sin platos ni cubiertos', 'Se come de pie: ideal para cócteles, fiestas y after office.'),
         ('Para todos', '6 sabores, con una Vegetariana y una de Queso para los niños.')], alt=True),
     text_section('Por qué pizzas', 'Catering de pizzas para eventos: ventajas', f'''
          <ul class="checklist"><li><strong>Presupuesto simple:</strong> cantidad de pizzas × precio por pizza.</li><li><strong>Sin montar una cocina:</strong> llevamos el horno o las horneas tú en 7 minutos.</li><li><strong>Escala bien:</strong> de {MIN_EVT} pizzas a eventos de cientos de personas. Mira las {A('pizzas-eventos-masivos', 'pizzas para eventos masivos')}.</li></ul>''',
          image='hero-manos-pizzas.webp', alt='Invitados sirviéndose porciones de pizza en un evento'),
     plans(alt=True, lead='servicio'), calc()],
    [('¿Qué incluye el catering de pizzas?', f'Con horno y pizzero: las pizzas, un horno clásico industrial, el gas y una persona que hornea y sirve durante el evento, y garzón si lo necesitas. {SERV_TXT}'),
     ('¿Cuánto cuesta un catering de pizzas para 100 personas?', f'Para 100 personas son unas {npz(100)} pizzas: aprox. {tsell(npz(100))} con pizzas selladas. {SERV_TXT}'),
     ('¿Puedo agregar otras cosas además de pizza?', 'Nos especializamos en pizzas. Si necesitas algo más, coméntalo en la cotización y lo conversamos en la llamada.'),
     ('¿En qué zonas trabajan?', FAQ_ZONAS[1])],
    related=('pizza-party-santiago', 'pizzas-eventos-corporativos', 'pizza-para-matrimonios'),
    cta_html=cta('Cotiza tu catering de pizzas', f'Cuéntanos de tu evento y te cotizamos {SERV_QUE}.', label='Cotiza con nosotros →', modalidad='servicio'))

# ── Cumpleaños
begin('pizzas-para-cumpleanos')
landing('Pizzas para cumpleaños | Por cantidad, desde 35',
    'Pizzas para cumpleaños infantiles, de 15 y de 50 en Santiago. Calcula cuántas necesitas y cotiza con horno y pizzero o selladas.',
    'pizzas para cumpleaños',
    hero('Pizzas para <em>cumpleaños</em>',
         'Pizzas para cumpleaños infantiles, de 15, de 50 o de cualquier edad. Calcula cuántas necesitas, elige los sabores y cotiza en minutos; tú te dedicas a celebrar.',
         'Cumpleaños', 'hero-manos-pizzas.webp', 'Manos tomando porciones de pizza en una celebración de cumpleaños',
         q=dict(tipo='Cumpleaños'), second=('Calcular cantidad', '#calculadora'),
         facts=('Infantiles y adultos', 'Sabor Queso para niños', f'Desde {MIN_EVT} pizzas')),
    [calc(title='¿Cuántas pizzas para el cumpleaños?', value=30),
     tips('Según la edad', 'Pizzas para cumpleaños según la celebración', [
         ('Cumpleaños infantil', 'La de <strong>Queso</strong> es la favorita de los más chicos: simple y sin sorpresas. Suma también a los papás en los invitados.'),
         ('Cumpleaños de 15', 'Porciones que se comen de pie mientras siguen bailando; con horno y pizzero salen calientes toda la fiesta.'),
         ('Cumpleaños de 50', 'Una celebración grande sin cocinar: tú estás con tus invitados y nosotros horneamos.'),
         ('Cumpleaños en casa', 'Con pizzas selladas usas tu propio horno: tandas de 7 minutos a medida que llegan los invitados.')], alt=True),
     text_section('Fiestas infantiles', 'Pizza para fiestas infantiles, en porciones fáciles', f'''
          <p>En una fiesta infantil lo que importa es que sea fácil de comer. La pizza rectangular no tiene bordes y se corta en porciones parejas; si usas pizzas selladas, puedes cortarlas en trozos más chicos, tipo mini pizzas para fiestas infantiles.</p>
          <p>Elige un <strong>surtido a tu gusto</strong> (por ejemplo, con más pizzas de Queso) o un <strong>aleatorio equitativo</strong> entre los 6 sabores. ¿Fiesta para adultos? Revisa las {A('pizza-para-fiestas', 'pizzas para fiestas')}.</p>''',
          image='pizza-pollo-bbq-pepperoni-manos.webp', alt='Pizzas de pepperoni y pollo BBQ servidas en un cumpleaños'),
     plans(alt=True, tipo='Cumpleaños'), flavors()],
    [('¿Cuántas pizzas necesito para un cumpleaños infantil?', f'Calculamos 4 porciones por persona más un margen: 0,7 pizzas por invitado. Para 30 niños, unas {npz(30)} pizzas; suma también a los adultos.'),
     ('¿Qué pizza prefieren los niños?', 'La de Queso, gratinada y simple, es la más segura para los más chicos.'),
     ('¿Cuál es el pedido mínimo?', f'{MIN_SERV} pizzas con horno y pizzero (se cotiza) o {MIN_MAY} selladas ({OCA_TXT} c/u). Precios referenciales.'),
     ('¿Llegan a la casa?', 'Sí, en Santiago y la Región Metropolitana. Los detalles los coordinamos en la llamada.'),
     FAQ_RESERVA],
    related=('pizza-party-santiago', 'pizza-para-fiestas', G),
    cta_html=cta('Cotiza las pizzas del cumpleaños', 'Elige cantidad y sabores. Ves el total al instante y te llamamos para coordinar.', tipo='Cumpleaños'))

# ── Eventos corporativos
begin('pizzas-eventos-corporativos')
landing('Pizzas para eventos corporativos en Santiago | Roble Pizzas',
    f'Pizzas para eventos corporativos: after office, aniversarios y capacitaciones. Con horno y pizzero o selladas para hornear tú. Santiago.',
    'pizzas para eventos corporativos',
    hero('Pizzas para eventos <em>corporativos</em>',
         'Pizzas para eventos corporativos en Santiago: after office, aniversarios de empresa y capacitaciones. Precio por pizza fácil de presupuestar, con horno y pizzero en tu oficina o selladas para el casino.',
         'Empresas', 'pizza-pepperoni-pollo-bbq-ancho.webp', 'Pizzas de pepperoni y pollo BBQ sobre tabla para un evento de empresa',
         q=dict(tipo='Evento corporativo'), facts=('Precio por pizza', 'Opción vegetariana', 'Santiago y RM')),
    [text_section('Para quien organiza', 'Pizzas para eventos corporativos, fáciles de presupuestar', f'''
          <p>Organizar comida para un equipo no debería ser un proyecto aparte. Con un precio por pizza sabes desde el principio cuánto vas a gastar, y lo ajustas según los asistentes.</p>
          <ul class="checklist"><li><strong>Presupuesto claro:</strong> cantidad × precio por pizza.</li><li><strong>Para todos:</strong> 6 sabores, incluida una Vegetariana.</li><li><strong>Se come de pie:</strong> porciones parejas, ideales para conversar.</li><li><strong>¿Tienen casino?</strong> Mira las {A(f'{M}/casinos-y-restaurantes', 'pizzas congeladas para casinos y restaurantes')}.</li></ul>''',
          image='mesa-evento-pizzas.webp', alt='Mesa con tabla de pizzas lista para un after office', alt_bg=True),
     tips('Ocasiones', '¿Qué actividad estás organizando?', [
         ('After office', 'Pizzas saliendo del horno mientras el equipo conversa, en porciones fáciles de comer de pie.'),
         ('Aniversarios', 'La celebración de la empresa con horno y pizzero, sin que nadie del equipo cocine.'),
         ('Capacitaciones', 'Un almuerzo rápido entre jornadas, sin salir de la oficina.'),
         ('Fin de año', f'La fiesta de diciembre: revisa las {A("pizzas-fiesta-fin-de-ano", "pizzas para fiesta de fin de año")}.')]),
     plans(alt=True, tipo='Evento corporativo'), flavors()],
    [('¿Pueden llevar las pizzas a nuestra oficina?', 'Sí, en Santiago y la Región Metropolitana. Con horno y pizzero llegamos con todo; con pizzas selladas coordinamos la entrega en la llamada.'),
     ('¿Hay opciones vegetarianas?', 'Sí, la Vegetariana lleva tomate deshidratado, alcachofa, champiñón y aceitunas.'),
     ('¿Cuántas pizzas pido para un after office de 40 personas?', f'Unas {npz(40)} pizzas (4 porciones por persona más un margen). Recuerda que el mínimo con horno y pizzero es {MIN_SERV} pizzas y con selladas, {MIN_MAY}.'),
     ('¿Qué espacio necesita el horno?', 'Lo revisamos en la llamada según el lugar: espacio, horarios y acceso, para no interrumpir la actividad.'),
     FAQ_PRECIO_FINAL],
    related=('pizzas-fiesta-fin-de-ano', 'catering-para-eventos-santiago', M),
    cta_html=cta('Cotiza el evento de tu equipo', 'Indica asistentes y fecha. Ves el precio al instante y lo afinamos en una llamada.', tipo='Evento corporativo'))

# ── Matrimonios
begin('pizza-para-matrimonios')
p150 = npz(150)
landing('Pizzas para matrimonios en Santiago | Roble Pizzas',
    f'Pizzas para matrimonios en Santiago: horno industrial y pizzero coordinados con tu centro de eventos y banquetero. Desde {MIN_SERV} pizzas.',
    'pizzas para matrimonios',
    hero('Pizzas para <em>matrimonios</em>',
         'Pizzas para matrimonios en Santiago: llevamos un horno clásico industrial y un pizzero que hornea y sirve porciones calientes, coordinados con tu centro de eventos y tu banquetero. Ustedes solo celebran.',
         'Matrimonios', 'hero-manos-pizzas.webp', 'Invitados de una celebración tomando porciones de pizza',
         q=dict(modalidad='servicio', tipo='Matrimonio'), facts=('Horno y pizzero', 'Coordinado con tu banquetero', 'Para todos los invitados')),
    [text_section('Coordinación', 'Pizzas para matrimonios, sin trabajo para los novios', f'''
          <ul class="checklist"><li><strong>Con tu centro de eventos:</strong> antes del matrimonio revisamos espacio, acceso y horario para el horno.</li><li><strong>Con tu banquetero:</strong> las pizzas se suman a su servicio sin interferir; acordamos el momento exacto.</li><li><strong>Sin trabajo para ustedes:</strong> una persona de nuestro equipo hornea, corta y sirve.</li></ul>
          <p>El momento más pedido es la madrugada: revisa cómo funciona en {A('pizzas-para-trasnoche', 'pizzas para trasnoche')}.</p>''',
          image='manos-pizzas-ancho.webp', alt='Manos tomando porciones de pizza en una fiesta', alt_bg=True),
     tips('Según tu matrimonio', '¿Qué tipo de matrimonio están organizando?', [
         ('En centro de eventos', 'Horno y pizzero en el lugar, coordinados con el banquetero.'),
         ('Civil en casa', f'Para un grupo más chico, las {A("pizzas-congeladas-para-eventos", "pizzas congeladas para eventos")} se hornean en 7 minutos en tu horno.'),
         ('En parcela', 'Llevamos el horno; revisamos acceso y espacio en la llamada.'),
         ('Para todos', '6 sabores, incluida una Vegetariana y una de Queso para los niños.')]),
     table_section('Referencia', '¿Cuántas pizzas para un matrimonio?', REF_SUB, ref_table((80, 100, 150, 200, 250, 300)), alt=True),
     plans(tipo='Matrimonio'), flavors(alt=True)],
    [('¿Cuántas pizzas necesito para un matrimonio de 150 personas?', f'Unas {p150} pizzas: 4 porciones por persona más un margen. {SERV_TXT}'),
     ('¿El centro de eventos tiene que tener horno?', 'No. Con horno y pizzero llevamos un horno clásico industrial. Antes del evento revisamos con el centro de eventos el espacio y el acceso.'),
     ('¿Se puede contratar aunque ya tenga banquetero?', 'Sí. Las pizzas se suman a la comida de tu banquetero; coordinamos el horario para no interferir con su servicio.'),
     FAQ_PRECIO_FINAL],
    related=('pizzas-para-trasnoche', 'pizza-party-santiago', 'catering-para-eventos-santiago'),
    cta_html=cta('Cotiza las pizzas de tu matrimonio', 'Indica invitados y fecha, y te cotizamos el servicio completo en una llamada.', modalidad='servicio', tipo='Matrimonio'))

# ── Fiesta de fin de año
begin('pizzas-fiesta-fin-de-ano')
landing('Pizzas para fiesta de fin de año en Santiago | Roble Pizzas',
    f'Pizzas para la fiesta de fin de año de tu empresa, condominio, club o curso. Con horno y pizzero o selladas para hornear tú. Santiago.',
    'pizzas para fiesta de fin de año',
    hero('Pizzas para <em>fiesta de fin de año</em>',
         'Pizzas para fiesta de fin de año: para tu empresa, condominio, club deportivo o curso. Una celebración de diciembre sin cocinar, con un precio por pizza que se presupuesta en minutos.',
         'Fin de año', 'mesa-evento-pizzas.webp', 'Mesa con pizzas lista para una fiesta de fin de año',
         q=dict(tipo='Fiesta de fin de año'), facts=('Diciembre', 'Precio por pizza', 'Santiago y RM')),
    [tips('Para quién', 'Pizzas para fiesta de fin de año: ¿para quién?', [
         ('Empresas', 'La celebración del equipo en la oficina, el casino o un espacio arrendado.'),
         ('Condominios', 'La fiesta en el quincho o el espacio común.'),
         ('Clubes y equipos', 'El cierre de temporada con jugadores, familias y apoderados.'),
         ('Cursos y talleres', 'La última clase del año con todos los compañeros.')]),
     text_section('Diciembre', 'Reserva con tiempo', '''
          <p>Diciembre es el mes con más celebraciones. Puedes reservar con al menos 4 días de anticipación, pero si tu fiesta cae un viernes o sábado de diciembre, cotiza lo antes posible.</p>
          <ul class="checklist"><li><strong>Cotiza en 2 minutos</strong> y ve el total referencial al instante.</li><li><strong>Agendamos una llamada</strong> para afinar cantidades y horario.</li><li><strong>Reservas con un anticipo del 40%</strong>; el saldo se paga antes del evento.</li></ul>''',
          image='pizza-pepperoni-pollo-bbq.webp', alt='Pizzas de pepperoni y pollo BBQ para una fiesta de fin de año', alt_bg=True),
     table_section('Referencia', '¿Cuántas pizzas para tu fiesta?', REF_SUB, ref_table((30, 50, 80, 100, 150, 200))),
     plans(alt=True, tipo='Fiesta de fin de año'), flavors()],
    [('¿Cuántas pizzas necesito para una fiesta de fin de año de 80 personas?', f'Unas {npz(80)} pizzas: 4 porciones por persona más un margen para que nada falte.'),
     ('¿Atienden fiestas en el quincho de un condominio?', 'Sí. Con horno y pizzero llevamos un horno clásico industrial; revisamos espacio y acceso en la llamada.'),
     ('¿Con cuánta anticipación reservo?', 'Con al menos 4 días. En diciembre conviene cotizar antes, porque hay más eventos.'),
     FAQ_PRECIO_FINAL],
    related=('pizzas-eventos-corporativos', 'pizzas-para-trasnoche'),
    cta_html=cta('Cotiza tu fiesta de fin de año', tipo='Fiesta de fin de año'))

# ── Colegios
begin('pizzas-para-colegios')
landing('Pizzas para colegios en Santiago | Roble Pizzas',
    f'Pizzas para colegios: kermés, licenciaturas y actividades de curso. Desde {MIN_MAY} pizzas a {OCA_TXT} c/u, con hornos o pizzero si los necesitas. Santiago.',
    'pizzas para colegios',
    hero('Pizzas para <em>colegios</em>',
         'Pizzas para colegios y centros de padres: kermés, licenciaturas, aniversarios y actividades de curso. Pizzas por cantidad para un curso, un nivel o el colegio completo.',
         'Colegios', 'manos-pizzas-ancho.webp', 'Manos tomando porciones de pizza en una actividad',
         q=dict(tipo='Colegio / centro de padres'), facts=('Un curso o el colegio completo', 'Sabor Queso para niños', 'Hornos si los necesitas')),
    [tips('Kermés', 'Comida para kermés: pizzas en porciones parejas', [
         ('Porciones iguales', 'Cada pizza se corta en 6 porciones parejas: fácil de repartir y sin peleas por el pedazo más grande.'),
         ('Rápidas de hornear', 'Si el colegio tiene casino o cocina, las pizzas selladas salen en 7 minutos.'),
         ('Sin horno, igual', 'Te facilitamos hornos o llevamos horno y pizzero.'),
         ('Para todos', 'La de Queso para los más chicos y una Vegetariana para quien no come carne.')]),
     text_section('Actividades', 'Pizzas para colegios: licenciaturas y actividades', f'''
          <ul class="checklist"><li><strong>Licenciaturas:</strong> la celebración con alumnos y familias. Para graduaciones universitarias, mira las {A('pizza-para-graduaciones', 'pizzas para graduaciones')}.</li><li><strong>Día del alumno y aniversarios:</strong> pizzas para todo el colegio en una jornada.</li><li><strong>Actividades de curso:</strong> convivencias y cierres de semestre.</li><li><strong>Casino escolar:</strong> para compras recurrentes, revisa las {A(f'{M}/casinos-y-restaurantes', 'pizzas congeladas para casinos y restaurantes')}.</li></ul>''',
          image='tabla-capresse-mechada.webp', alt='Tabla con muchas porciones de pizza para una actividad escolar', alt_bg=True),
     table_section('Referencia', '¿Cuántas pizzas para una actividad del colegio?', REF_SUB, ref_table((40, 100, 200, 400, 600, 1000))),
     plans(alt=True, tipo='Colegio / centro de padres'), flavors()],
    [('¿Cuántas pizzas necesito para un curso de 40 alumnos?', f'Unas {npz(40)} pizzas (4 porciones por persona más un margen). Si participan profesores o apoderados, súmalos.'),
     ('¿Hacen catering para colegios en horario de clases?', 'Sí, coordinamos el horario y el acceso con el colegio en la llamada.'),
     ('¿Qué pasa si el colegio no tiene horno?', 'Te podemos facilitar hornos (se cotizan aparte) o puedes elegir la modalidad con horno y pizzero.'),
     ('¿Pueden atender a todo el colegio?', f'Sí. Para actividades de cientos de alumnos planificamos cantidad de pizzas, hornos y personas. Revisa también las {PAGES["pizzas-eventos-masivos"]["anchor"].lower()}.')],
    related=('pizza-para-graduaciones', 'pizzas-eventos-masivos', M),
    cta_html=cta('Cotiza las pizzas para tu colegio', tipo='Colegio / centro de padres'))

# ── Graduaciones
begin('pizza-para-graduaciones')
p120 = npz(120)
landing('Pizzas para graduaciones en Santiago | Roble Pizzas',
    f'Pizzas para graduaciones, titulaciones y fiestas de egreso: precio por pizza fácil de dividir. Con horno y pizzero o selladas a {OCA_TXT}. Santiago.',
    'pizzas para graduaciones',
    hero('Pizzas para <em>graduaciones</em>',
         'Pizzas para graduaciones universitarias, titulaciones, fiestas de egreso y cierres de carrera. Una comida que les gusta a graduados y familias, con un precio por pizza fácil de dividir entre todos.',
         'Graduaciones', 'mesa-evento-pizzas.webp', 'Mesa con tabla de pizzas lista para una celebración de graduación',
         q=dict(tipo='Graduación'), facts=('Graduados y familias', 'Precio por pizza', 'Santiago y RM')),
    [text_section('Para dividir', 'Pizzas para graduaciones, fáciles de organizar', f'''
          <p>La comida de una graduación suele quedar en manos de una comisión. Con precio por pizza el cálculo es simple: invitados, pizzas y total.</p>
          <p><strong>Ejemplo:</strong> una generación de 40 graduados con sus familias, unas 120 personas, necesita unas {p120} pizzas. Con pizzas selladas son aprox. {tsell(p120)}, unos {clp(sell_total(p120) / 120)} por persona.</p>
          <ul class="checklist"><li><strong>Total claro desde la cotización</strong>, para presentarlo a la comisión.</li><li><strong>Se come de pie</strong>, ideal después de la ceremonia.</li><li><strong>¿Licenciatura de colegio?</strong> Mira las {A('pizzas-para-colegios', 'pizzas para colegios')}.</li></ul>''',
          image='hero-manos-pizzas.webp', alt='Varias personas tomando porciones de pizza de una tabla', alt_bg=True),
     calc(), plans(alt=True, tipo='Graduación'), flavors()],
    [('¿Cuántas pizzas necesito para una graduación?', f'Calculamos 4 porciones por persona más un margen: 0,7 pizzas por invitado. Para 120 personas, unas {p120} pizzas.'),
     ('¿Pueden llevar las pizzas a la universidad o a un salón?', 'Sí, en Santiago y la Región Metropolitana. Coordinamos acceso y horario en la llamada.'),
     ('¿Hay opción vegetariana?', 'Sí, la Vegetariana. Puedes pedir un surtido a tu gusto o aleatorio equitativo entre los 6 sabores.'),
     FAQ_RESERVA],
    related=('pizzas-para-colegios', 'pizza-para-fiestas', 'pizzas-para-100-personas'),
    cta_html=cta('Cotiza las pizzas de la graduación', tipo='Graduación'))

# ── Trasnoche
begin('pizzas-para-trasnoche')
p100 = npz(100)
landing('Pizzas para trasnoche en Santiago | Roble Pizzas',
    f'Pizzas para el trasnoche de matrimonios y fiestas: calientes a medianoche, con horno y pizzero o selladas para hornear tú. Santiago y RM.',
    'pizzas para trasnoche',
    hero('Pizzas para <em>trasnoche</em>',
         'Pizzas para trasnoche de matrimonios y fiestas: cuando ya pasó la cena y la pista sigue llena, salen pizzas calientes a medianoche para recargar energía sin cortar la celebración.',
         'Trasnoche', 'porciones-coctel.webp', 'Porciones de pizza listas para servir en el trasnoche de una fiesta',
         facts=('A medianoche', 'Listas en 7 minutos', 'Con o sin pizzero')),
    [text_section('A medianoche', 'Pizzas para trasnoche: por qué funcionan', f'''
          <p>A esa hora nadie quiere volver a sentarse. La pizza rectangular se corta en porciones parejas, se toma con la mano y se come de pie: la fiesta no se detiene.</p>
          <ul class="checklist"><li><strong>En matrimonios:</strong> el clásico de la madrugada. Mira las {A('pizza-para-matrimonios', 'pizzas para matrimonios')}.</li><li><strong>En fiestas de 18, Año Nuevo y aniversarios</strong> que se alargan.</li><li><strong>Calientes de verdad:</strong> cada tanda sale en unos 7 minutos.</li></ul>''',
          image='pizza-pollo-bbq-pepperoni-manos.webp', alt='Pizzas de pollo BBQ y pepperoni recién horneadas', alt_bg=True),
     text_section('Dos formas', '¿Hay horno en el lugar?', f'''
          <p><strong>Si hay horno</strong> (tu casa, la parcela o el salón), las {A('pizzas-congeladas-para-eventos', 'pizzas congeladas para eventos')} son lo más simple: las mantienes congeladas y, a medianoche, horneas tandas de 7 minutos.</p>
          <p><strong>Si no hay horno o no quieres estar pendiente</strong>, elige el {A('pizzas-con-horno-para-eventos', 'servicio de pizzas con horno y pizzero')}: llegamos a la hora acordada y servimos.</p>'''),
     table_section('Referencia', '¿Cuántas pizzas para el trasnoche?', REF_SUB, ref_table((30, 50, 80, 100, 150, 200)), alt=True),
     plans(tipo='Trasnoche'), flavors(alt=True)],
    [('¿Cuántas pizzas necesito para el trasnoche de 100 personas?', f'Unas {p100} pizzas. Selladas serían aprox. {tsell(p100)}. {SERV_TXT}'),
     ('¿A qué hora llegan para el trasnoche?', 'A la hora que tú definas. En la llamada acordamos la hora de llegada para instalar el horno y la hora de inicio del servicio.'),
     ('¿Sirven para Año Nuevo?', 'Sí. Para fechas así te recomendamos cotizar con varios días de anticipación, porque hay mucha demanda.'),
     ('¿Cuál es el pedido mínimo?', f'{MIN_SERV} pizzas con horno y pizzero o {MIN_MAY} selladas. {MIN_SERV} pizzas alcanzan para unas {MIN_SERV * 10 // 7} personas.')],
    related=('pizza-para-matrimonios', 'pizza-para-fiestas', 'pizzas-fiesta-fin-de-ano'),
    cta_html=cta('Cotiza el trasnoche', tipo='Trasnoche'))

# ── Fiestas (absorbe Celebraciones familiares)
begin('pizza-para-fiestas')
landing('Pizzas para fiestas en Santiago | Roble Pizzas',
    f'Pizzas para fiestas en casa, fiestas de 18, bautizos y baby shower: selladas para tu horno ({OCA_TXT} c/u) o con horno y pizzero. Santiago y RM.',
    'pizzas para fiestas',
    hero('Pizzas para <em>fiestas</em>',
         'Pizzas para fiestas en casa, fiestas de 18, despedidas y celebraciones familiares como bautizos, comuniones y baby shower. Tú pones la música; las pizzas salen de tu horno en 7 minutos o las hornea nuestro pizzero.',
         'Fiestas', 'pizza-pepperoni-pollo-bbq-ancho.webp', 'Pizzas rectangulares de pepperoni y pollo BBQ para una fiesta',
         q=dict(tipo='Fiesta'), facts=('En tu horno o con pizzero', 'Listas en 7 minutos', f'Desde {MIN_EVT} pizzas')),
    [text_section('En casa', 'Pizzas para fiestas en casa, sin pasar la noche cocinando', f'''
          <ul class="checklist"><li><strong>Las recibes congeladas y selladas</strong> y las guardas en el congelador.</li><li><strong>Precalienta tu horno</strong>: sirve cualquier tipo de horno.</li><li><strong>Hornea tandas de 7 minutos</strong> a medida que llegan los invitados.</li><li><strong>Corta cada pizza en 6 porciones</strong> y a la mesa.</li></ul>
          <p>¿No quieres estar en la cocina? Elige el {A('pizzas-con-horno-para-eventos', 'servicio de pizzas con horno y pizzero')}.</p>''',
          image='pizza-pepperoni-pollo-bbq.webp', alt='Pizza de pepperoni y de pollo BBQ sobre papel a cuadros', alt_bg=True),
     tips('Celebraciones familiares', 'Pizzas para fiestas familiares', [
         ('Bautizos', 'Para la recepción después de la ceremonia, en casa o en un salón.'),
         ('Primeras comuniones', 'Almuerzo u once con la familia y los amigos.'),
         ('Baby shower', 'Porciones fáciles de comer mientras se abren los regalos.'),
         ('Aniversarios', 'Bodas de plata, de oro o reuniones grandes de la familia.')],
         sub='Gustan a abuelos, tíos y niños por igual: hay una de Queso para los más chicos y una Vegetariana.'),
     tips('Fiestas de amigos', 'Fiestas de 18, despedidas y juntas', [
         ('Fiestas de 18', f'Porciones que se comen de pie. Para la madrugada, mira las {A("pizzas-para-trasnoche", "pizzas para trasnoche")}.'),
         ('Despedidas', 'De soltero o soltera, en casa o en una parcela.'),
         ('Juntas grandes', 'El partido, el asado que se volvió fiesta o la junta del curso.'),
         ('Cumpleaños', f'Revisa las {A("pizzas-para-cumpleanos", "pizzas para cumpleaños")}, con calculadora.')], alt=True),
     table_section('Referencia', '¿Cuántas pizzas para tu fiesta?', REF_SUB, ref_table((30, 50, 60, 80, 100, 150))),
     plans(lead='selladas', alt=True, tipo='Fiesta'), flavors()],
    [('¿Para cuántas personas alcanza el pedido mínimo?', f'{MIN_EVT} pizzas son {MIN_EVT * PORC} porciones: alcanzan para unas {MIN_EVT * 10 // 7} personas, con 4 porciones por persona más un margen.'),
     ('¿Sirve el horno de mi casa?', 'Sí. Se hornean en cualquier tipo de horno en unos 7 minutos.'),
     ('¿Cuántas pizzas necesito para un bautizo de 60 personas?', f'Unas {npz(60)} pizzas. Con pizzas selladas serían aprox. {tsell(npz(60))}. {SERV_TXT}'),
     ('¿Qué hago con las que no alcance a hornear?', 'Mantenlas congeladas hasta usarlas. Su formato plano ocupa poco espacio en el congelador.'),
     ('¿Con cuánta anticipación pido?', 'Con al menos 4 días de anticipación.')],
    related=('pizzas-para-cumpleanos', 'pizzas-para-trasnoche', 'como-organizar-comida-evento-50-personas'),
    cta_html=cta('Cotiza las pizzas de tu fiesta', tipo='Fiesta'))

# ── Eventos masivos
begin('pizzas-eventos-masivos')
p300, p500 = npz(300), npz(500)
landing('Pizzas para eventos masivos en Santiago | Roble Pizzas',
    'Pizzas para eventos masivos: ferias, colegios y empresas de 100 a 1.000+ personas. Tandas de 7 minutos, porciones parejas y precio por pizza. Santiago.',
    'pizzas para eventos masivos',
    hero('Pizzas para <em>eventos masivos</em>',
         'Pizzas para eventos masivos de 100 a más de 1.000 personas: ferias, colegios, empresas y eventos deportivos. Pizzas que salen en tandas de 7 minutos, porciones parejas y una logística que planificamos contigo antes del evento.',
         'Eventos masivos', 'porciones-coctel.webp', 'Porciones de pizza rectangulares listas para servir en un evento masivo',
         q=dict(tipo='Evento masivo / feria'), facts=('100 a 1.000+ personas', 'Tandas de 7 minutos', 'Planificación previa')),
    [text_section('Volumen sin caos', 'Pizzas para eventos masivos: lo que hace que funcione', '''
          <p>En un evento grande el problema casi nunca es la comida: es el ritmo. Con pizzas que se hornean en <strong>7 minutos</strong>, la producción se ordena en tandas y siempre hay pizzas saliendo.</p>
          <ul class="checklist"><li><strong>Stock planificado:</strong> las pizzas llegan congeladas y selladas; sabes desde antes cuántas hay.</li><li><strong>Porciones parejas:</strong> cada pizza se corta en 6 porciones iguales, sin desperdicio.</li><li><strong>Hornos según tu ritmo:</strong> en la llamada definimos cuántos hornos y personas necesitas.</li></ul>''',
          image='tabla-capresse-mechada.webp', alt='Tabla con muchas porciones de pizza Capresse y Mechada'),
     table_section('300 y 500 personas', 'Pizzas para 300 y 500 personas (y más)', REF_SUB, ref_table((100, 200, 300, 500, 800, 1000)), alt=True),
     tips('Tipos de evento', 'Catering para ferias, eventos deportivos y empresas', [
         ('Ferias', 'Un producto rápido de servir para atender a mucho público.'),
         ('Eventos deportivos', 'Campeonatos, corridas y cierres de temporada con deportistas y familias.'),
         ('Colegios', f'Aniversarios y kermés de todo el colegio. Mira las {A("pizzas-para-colegios", "pizzas para colegios")}.'),
         ('Empresas', f'Celebraciones de cientos de trabajadores: {A("pizzas-eventos-corporativos", "pizzas para eventos corporativos")}.')]),
     plans(alt=True, tipo='Evento masivo / feria'), steps()],
    [('¿Pueden atender eventos de 500 o más personas?', 'Sí. Planificamos en la llamada la cantidad de pizzas, hornos y personas según los horarios de tu evento, para mantener un ritmo constante.'),
     ('¿Cuántas pizzas necesito para 300 personas?', f'Unas {p300} pizzas (≈{miles(p300 * PORC)} porciones). Con pizzas selladas serían aprox. {tsell(p300)}. {SERV_TXT}'),
     ('¿Cuántas pizzas necesito para 500 personas?', f'Unas {p500} pizzas (≈{miles(p500 * PORC)} porciones): aprox. {tsell(p500)} selladas. {SERV_TXT}'),
     ('¿Cuántos hornos se necesitan?', 'Depende de cuántas personas atiendas y en cuánto tiempo. Cada tanda está lista en unos 7 minutos; con esa base calculamos contigo los hornos necesarios.'),
     ('¿Con cuánta anticipación reservo?', 'Con al menos 4 días. Para eventos de cientos de personas, mientras antes mejor: así aseguramos stock, hornos y personal.')],
    related=('catering-para-eventos-santiago', 'pizzas-para-100-personas', M),
    cta_html=cta('Planifiquemos tu evento masivo', 'Cuéntanos cuántas personas esperas y en qué horario. Lo afinamos en una llamada.', tipo='Evento masivo / feria'))

# ───────────────────────── GUÍAS ─────────────────────────

begin(G)
qty_rows = [(f'{g} personas', f'{npz(g)} pizzas', f'≈{miles(npz(g) * PORC)}') for g in (5, 7, 10, 15, 20, 25, 30, 40, 50, 60, 80, 100, 150, 200, 300, 500)]
# Pizza familiar redonda de 8 trozos, 3 trozos por adulto (regla habitual; hacia arriba).
redondas = lambda g: -(-g * 3 // 8)
round_rows = [(f'{g} personas', f'{redondas(g)} pizzas', f'{g * 3}') for g in (5, 7, 10, 15, 20, 25, 30, 40, 50)]
landing('¿Cuántas pizzas por persona? Calculadora | Roble Pizzas',
    'Cuántas pizzas por persona: tabla de 5 a 500 invitados y calculadora. Cada pizza rinde 6 porciones; calculamos 4 por persona más un margen.',
    'cuantas pizzas por persona',
    hero('¿Cuántas pizzas <em>por persona</em>?',
         '¿Cuántas pizzas por persona necesitas para tu evento? Cada pizza de 14×34 cm rinde 6 porciones; calculamos 4 porciones por persona más un margen: 0,7 pizzas por invitado. Para 100 personas, unas 70 pizzas.',
         'Guía', 'porciones-coctel.webp', 'Porciones de pizza rectangular cortadas en partes iguales',
         second=('Usar la calculadora', '#calculadora'), facts=('6 porciones por pizza', '4 porciones por persona', '100 personas = 70 pizzas')),
    [calc(title='Calculadora: cuántas pizzas por persona'),
     table_section('Tabla rápida', 'Cuántas pizzas por persona: tabla según invitados', RULE, simple_table(
         ('Invitados', 'Pizzas mínimas', 'Porciones'), qty_rows,
         f'El pedido mínimo es de {MIN_MAY} pizzas selladas o {MIN_SERV} con horno y pizzero. Precios en {A("pizza-party-precios", "precios de pizza party")}.'), alt=True),
     table_section('Pizza redonda', '¿Y si son pizzas familiares redondas?', 'Si vas a pedir pizzas familiares redondas de 8 trozos, la regla habitual es 3 trozos por adulto. Es una estimación: con niños o con más comida en la mesa, alcanza con menos.', simple_table(
         ('Personas', 'Pizzas familiares (8 trozos)', 'Trozos'), round_rows,
         f'Nuestras pizzas son rectangulares de 14×34 cm y rinden {PORC} porciones; por eso la tabla de arriba usa otra cuenta. Vendemos desde {MIN_SERV} pizzas: para un grupo chico, usa esta tabla en tu pizzería de siempre.')),
     tips('Por qué calculamos así', 'Mejor que sobre a que falte', [
         ('4 porciones por persona', 'Es lo que come una persona en un evento cuando la pizza es protagonista.'),
         ('Siempre con margen', 'Sumamos pizzas para los que repiten y para que nadie se quede sin su porción.'),
         ('Nada se pierde', 'Las pizzas selladas que no hornees se guardan congeladas.'),
         ('Lo afinamos contigo', 'En la llamada revisamos horario y tipo de evento para confirmar la cantidad.')]),
     cards(GUIAS[1:] + ['pizzas-eventos-masivos'], 'Ejemplos con cantidades y precios', eyebrow='Guías', alt=True),
     plans()],
    [('¿Cuántas porciones tiene una pizza?', 'Cada pizza rectangular de 14×34 cm rinde 6 porciones.'),
     ('¿Cuántas pizzas necesito para 7 personas?', f'{npz(7)} pizzas rectangulares de 14×34 cm ({npz(7) * PORC} porciones) o {redondas(7)} pizzas familiares redondas de 8 trozos.'),
     ('¿Cuántas pizzas necesito para 15 personas?', f'{npz(15)} pizzas rectangulares de 14×34 cm ({npz(15) * PORC} porciones) o {redondas(15)} pizzas familiares redondas de 8 trozos.'),
     ('¿Cuántas pizzas necesito para 20 personas?', f'{npz(20)} pizzas rectangulares de 14×34 cm ({npz(20) * PORC} porciones) o {redondas(20)} pizzas familiares redondas de 8 trozos.'),
     ('¿Cuántas pizzas necesito para 25 personas?', f'{npz(25)} pizzas rectangulares de 14×34 cm ({npz(25) * PORC} porciones) o {redondas(25)} pizzas familiares redondas de 8 trozos.'),
     ('¿Cuántas pizzas necesito para 30 personas?', f'Unas {npz(30)} pizzas. Ojo: el pedido mínimo es de {MIN_MAY} pizzas selladas o {MIN_SERV} con horno y pizzero.'),
     ('¿Cuántas pizzas necesito para 40 personas?', f'Unas {npz(40)} pizzas ({npz(40) * PORC} porciones). Con horno y pizzero el pedido parte en {MIN_SERV} pizzas, así que quedas con margen.'),
     ('¿Cuántas pizzas necesito para 50 personas?', f'Unas {npz(50)} pizzas.'),
     ('¿Cuántas pizzas necesito para 100 personas?', f'Unas {npz(100)} pizzas.'),
     ('¿Por qué recomiendan más pizzas que otros cálculos?', 'Porque en un evento es peor que falte. Calculamos 4 porciones por persona y le sumamos un margen; si compras pizzas selladas, las que no hornees se guardan congeladas.')],
    related=('pizza-party-precios', 'pizzas-eventos-masivos', E),
    cta_html=cta('Cotiza la cantidad que calculaste', 'Pasamos tus invitados y pizzas al cotizador para que veas el total al instante.', calc_link=True))

for g, slug in ((50, 'como-organizar-comida-evento-50-personas'), (100, 'pizzas-para-100-personas')):
    begin(slug)
    p = npz(g)
    if g == 50:
        title, desc, kw = (f'Comida para un evento de 50 personas: pizzas y precio',
            f'Comida para un evento de 50 personas con pizzas: unas {p} pizzas (≈{p * PORC} porciones). Selladas aprox. {tsell(p)}, o con horno y pizzero a cotizar.',
            'comida para un evento de 50 personas')
        h = hero('Cómo organizar la <em>comida para un evento de 50 personas</em>',
                 f'La comida para un evento de 50 personas se resuelve con {p} pizzas: 4 porciones por persona más un margen para que nada falte. Aquí tienes los números, cómo elegir sabores y cuánto cuesta.',
                 '50 invitados', 'mesa-evento-pizzas.webp', 'Mesa con pizzas para un evento de 50 personas',
                 q=dict(invitados=g, pizzas=p), second=('Ver precios', '#modalidades'), facts=(f'Unas {p} pizzas', f'{MIN_MAY} selladas: {tsell(p)} con IVA', 'Servicios a cotizar'))
        middle = text_section('Paso a paso', 'Comida para un evento de 50 personas, paso a paso', f'''
          <ul class="checklist"><li><strong>Confirma cuántos van.</strong> Un número aproximado basta para cotizar.</li><li><strong>Calcula las pizzas:</strong> 0,7 por invitado. Para 50 personas, {p} pizzas.</li><li><strong>Decide si tienes horno.</strong> Si lo tienes, puedes pedir pizzas selladas (mínimo {MIN_MAY}) y guardar las que sobren; si no, vamos con horno y pizzero.</li><li><strong>Elige los sabores:</strong> surtido a tu gusto o aleatorio equitativo.</li><li><strong>Reserva con al menos 4 días</strong> de anticipación.</li></ul>''',
                 image='tabla-capresse-mechada.webp', alt='Tabla con porciones de pizza Capresse y Mechada', alt_bg=True)
        faqs = [('¿Cuántas pizzas necesito para 50 personas?', f'Unas {p} pizzas: 4 porciones por persona más un margen para que nada falte.'),
                ('¿Cuánto cuesta la comida para 50 personas con pizzas?', f'Con pizzas selladas, {tsell(p)} con IVA por {MIN_MAY} pizzas, que es el mínimo. {SERV_TXT}'),
                ('¿Conviene selladas o con pizzero para 50 personas?', f'Si tienes horno y alguien que se haga cargo, las selladas salen {tsell(p)} con IVA por {MIN_MAY} pizzas (el mínimo), y las que sobren quedan en el congelador. Si prefieres no estar pendiente del horno, cotiza con nosotros el servicio con pizzero.'),
                ('¿Con cuánta anticipación pido?', 'Con al menos 4 días de anticipación.')]
        rel = ('pizzas-para-100-personas', 'pizza-para-fiestas', 'pizza-party-precios')
    else:
        title, desc, kw = (f'Pizzas para 100 personas: cantidad y precio | Roble Pizzas',
            f'Pizzas para 100 personas: unas {p} pizzas (≈{p * PORC} porciones). Selladas aprox. {tsell(p)}, o con horno y pizzero a cotizar.',
            'pizzas para 100 personas')
        h = hero('Pizzas para <em>100 personas</em>: cantidad, sabores y precio',
                 f'Para pedir pizzas para 100 personas necesitas unas {p} pizzas: 4 porciones por persona más un margen para que nada falte. Te mostramos cuánto cuesta y cómo mantener el ritmo para que nadie espere.',
                 '100 invitados', 'hero-manos-pizzas.webp', 'Muchas manos tomando porciones de pizza en un evento grande',
                 q=dict(invitados=g, pizzas=p), second=('Ver precios', '#modalidades'), facts=(f'Unas {p} pizzas', f'Desde {tsell(p)}', 'Tandas de 7 minutos'))
        middle = text_section('Logística', 'Pizzas para 100 personas: el ritmo importa', '''
          <p>Con 100 personas no basta con saber cuántas pizzas: también tienen que salir a buen ritmo. Cada tanda está lista en unos 7 minutos, y la cantidad de hornos define cuántas pizzas salen por tanda.</p>
          <ul class="checklist"><li><strong>Con horno y pizzero</strong>, nosotros nos encargamos del ritmo.</li><li><strong>Con pizzas selladas</strong>, revisa cuántas caben en tu horno por tanda; si necesitas más capacidad, te facilitamos hornos.</li><li><strong>En la llamada</strong> revisamos horarios y lugar para recomendarte la mejor opción.</li></ul>''',
                 image='pizza-pepperoni-pollo-bbq.webp', alt='Pizzas de pepperoni y pollo BBQ recién horneadas', alt_bg=True)
        faqs = [('¿Cuántas pizzas necesito para 100 personas?', f'Unas {p} pizzas: 4 porciones por persona más un margen para que nada falte.'),
                ('¿Cuánto cuestan las pizzas para 100 personas?', f'Aprox. {tsell(p)} con pizzas selladas. {SERV_TXT}'),
                ('¿Cuántos hornos se necesitan para 100 personas?', 'Depende del horario y de cuánto dure el servicio. Lo calculamos contigo en la llamada; si compras selladas, te podemos facilitar hornos.'),
                FAQ_PRECIO_FINAL]
        rel = ('como-organizar-comida-evento-50-personas', 'pizzas-eventos-masivos', 'catering-para-eventos-santiago')
    landing(title, desc, kw, h,
        [table_section('Los números', f'{"Comida para un evento de 50 personas" if g == 50 else "Pizzas para 100 personas"}: cuánto cuesta', 'Las dos modalidades, con la cantidad recomendada.', scenario_table(g)),
         middle, flavor_modes(p), plans(alt=True), flavors()],
        faqs, related=rel,
        cta_html=cta(f'Cotiza las pizzas para {g} personas', f'Te dejamos {g} invitados y {p} pizzas cargados en el cotizador.', invitados=g, pizzas=p))

# ───────────────────────── NOSOTROS ─────────────────────────
begin('nosotros')
nos = head('Nosotros | Roble Pizzas, pizzas por cantidad en Santiago',
           'Conoce a Roble Pizzas y a Juan Vial: experiencia en eventos y servicio, hoy enfocados en pizzas por cantidad para eventos y por mayor en Santiago.',
           'nosotros', [crumb_schema('nosotros')]) + nav() + f'''
  <header class="hero hero--landing">
    <div class="container hero__grid">
      <div class="fade-up">
        {breadcrumb('nosotros')}
        <span class="eyebrow">Quiénes somos</span>
        <h1>Gente de eventos, <em>obsesionada con que todo salga bien</em></h1>
        <p class="hero__lead">Roble Pizzas nació haciendo pizza en eventos. Hoy nos enfocamos en lo que más nos piden: pizzas ricas, en cantidad, para eventos y para negocios.</p>
      </div>
      <div class="hero__media fade-up"><div class="hero__img">{img('juan-vial-roble-pizzas.webp', 'Juan Vial, fundador de Roble Pizzas, en un evento', eager=True)}</div></div>
    </div>
  </header>
  <div class="checker" aria-hidden="true"></div>

  <section class="section">
    <div class="container split">
      <div class="fade-up">
        <span class="eyebrow">El fundador</span>
        <h2>Juan Vial</h2>
        <div class="prose" style="margin-top:1.2rem">
          <p>Mi pasión por la cocina comenzó trabajando como garzón en un restaurante, donde aprendí lo importante que es el servicio y la experiencia del cliente. Con el tiempo llegué a cocinas de eventos y banquetería boutique, donde aprendí de masas, procesos y organización.</p>
          <p>Con Roble Pizzas he estado en cumpleaños, matrimonios y eventos de empresa. Lo que más aprendí ahí es que en un evento la comida tiene que ser rica, llegar a tiempo y funcionar sin que el anfitrión tenga que preocuparse.</p>
          <p>Por eso hoy trabajamos con las pizzas de <strong>Come Salvaje</strong>: un producto consistente, fácil de hornear y pensado para volumen. Nosotros ponemos lo que sabemos hacer: la planificación, el horno, el servicio y el trato directo contigo.</p>
        </div>
        <div style="margin-top:2rem"><a href="/cotizar" class="btn btn-primary">Cotizar →</a></div>
      </div>
      <div class="media-card media-card--45 fade-up">{img('equipo-roble-evento.webp', 'Equipo de Roble Pizzas sirviendo en un evento')}</div>
    </div>
  </section>

  <!-- [CONTENIDO REAL: quiénes forman el equipo (nombre, rol y foto de cada persona)] Sección «Quiénes te atienden» oculta hasta tenerlo -->

  <section class="section">
    <div class="container">
      <div class="section-head text-center fade-up"><span class="eyebrow">Cómo trabajamos</span><h2>Lo que puedes esperar de nosotros</h2></div>
      <div class="steps">
        <div class="step fade-up"><h3>Precios claros</h3><p>Precio por pizza y un total referencial desde el primer momento.</p></div>
        <div class="step fade-up"><h3>Te asesoramos</h3><p>En una llamada revisamos tu evento o tu negocio y te recomendamos cantidades y sabores.</p></div>
        <div class="step fade-up"><h3>Puntualidad</h3><p>Llegamos con tiempo y cumplimos lo acordado.</p></div>
        <div class="step fade-up"><h3>Trato directo</h3><p>Hablas con nosotros desde la cotización hasta la entrega.</p></div>
      </div>
    </div>
  </section>
''' + cta('¿Conversamos?', 'Cuéntanos qué estás organizando y te ayudamos a calcular cuántas pizzas necesitas.') + footer()
write('nosotros', nos)

# ───────────────────────── GALERÍA ─────────────────────────
begin('archivo')
GAL = [
    ('hero-manos-pizzas.webp', 'pizzas', 'Tabla para compartir'),
    ('pizza-pepperoni-pollo-bbq.webp', 'pizzas', 'Pepperoni y Pollo BBQ'),
    ('invitados-evento.webp', 'eventos', 'Invitados en un evento Roble Pizzas'),
    ('porciones-coctel.webp', 'pizzas', 'Porciones formato cóctel'),
    ('tabla-capresse-mechada.webp', 'pizzas', 'Capresse y Mechada en porciones'),
    ('equipo-roble-evento.webp', 'eventos', 'Servicio en un evento'),
    ('pizza-pollo-bbq-pepperoni-manos.webp', 'pizzas', 'Recién salidas del horno'),
    ('mesa-evento-pizzas.webp', 'pizzas', 'Mesa lista para servir'),
    ('juan-vial-roble-pizzas.webp', 'eventos', 'Juan Vial en un evento'),
]
figs = ''.join(f'<figure data-cat="{c}">{img(f, t)}<figcaption>{t}</figcaption></figure>' for f, c, t in GAL)
gal = head('Galería de eventos y pizzas | Roble Pizzas',
           'Fotos de las pizzas rectangulares de Roble Pizzas y de nuestro trabajo en eventos en Santiago.',
           'archivo', [crumb_schema('archivo')]) + nav() + f'''
  <header class="q-header">
    <div class="container fade-up">
      {breadcrumb('archivo')}
      <span class="eyebrow">Galería</span>
      <h1>Galería de eventos y pizzas</h1>
      <p>Fotos de nuestras pizzas y de nuestro trabajo en eventos.</p>
    </div>
  </header>
  <section class="section" style="padding-top:24px">
    <div class="container">
      <div class="filter-bar">
        <button class="filter-btn active" data-filter="todos">Todas</button>
        <button class="filter-btn" data-filter="pizzas">Pizzas</button>
        <button class="filter-btn" data-filter="eventos">Eventos</button>
      </div>
      <div class="masonry">{figs}</div>
    </div>
  </section>
  <div class="lightbox" role="dialog" aria-label="Foto ampliada"><button class="lightbox__close" aria-label="Cerrar">×</button><img src="" alt=""></div>
''' + cta() + footer()
write('archivo', gal)

# ───────────────────────── COTIZAR ─────────────────────────
begin('cotizar')
TIPOS_EVENTO = ['Cumpleaños', 'Cumpleaños infantil', 'Matrimonio', 'Evento corporativo', 'Fiesta de fin de año', 'Colegio / centro de padres',
                'Graduación', 'Trasnoche', 'Fiesta', 'Pizza party', 'Evento masivo / feria', 'Otro evento']
TIPOS_NEGOCIO = ['Compra por mayor', 'Hotel', 'Casino o restaurante', 'Cafetería', 'Cóctel', 'Reventa o distribución']
opts = '<option value="">Selecciona…</option><optgroup label="Evento">' + ''.join(f'<option>{t}</option>' for t in TIPOS_EVENTO) + \
       '</optgroup><optgroup label="Negocio / por mayor">' + ''.join(f'<option data-negocio>{t}</option>' for t in TIPOS_NEGOCIO) + '</optgroup>'
flv_rows = ''.join(f'''
            <div class="q-flavor" data-i="{i}">
              <div class="q-flavor__img"><img src="/img/sabor-{k}.webp" alt="" width="{DIMS[f"sabor-{k}.webp"][0]}" height="{DIMS[f"sabor-{k}.webp"][1]}" loading="lazy"></div>
              <div><div class="q-flavor__name">{n}</div><div class="q-flavor__desc">{d}</div></div>
              <div class="stepper stepper--sm"><button type="button" data-d="-1" aria-label="Quitar una {n}">−</button><input type="number" min="0" value="0" inputmode="numeric" aria-label="Cantidad de pizzas {n}"><button type="button" data-d="1" aria-label="Agregar una {n}">+</button></div>
            </div>''' for i, (k, n, _, d) in enumerate(FLAVORS))

cot = head('Cotizar pizzas para eventos y por mayor | Roble Pizzas',
           f'Cotiza pizzas por mayor para tu negocio desde {MIN_MAY} unidades, o para tu evento: elige cantidad y sabores, pide muestras y ve el precio al instante.',
           'cotizar', [crumb_schema('cotizar')]) + nav().replace('<body>', '<body class="has-mobilebar">', 1) + f'''
  <header class="q-header">
    <div class="container fade-up">
      {breadcrumb('cotizar')}
      <span class="eyebrow">Cotizador</span>
      <h1>Cotiza tus pizzas</h1>
      <p>Elige cantidad y sabores. Con pizzas selladas ves el precio al instante; si necesitas servicios, te los cotizamos.</p>
    </div>
  </header>

  <section class="section" style="padding-top:16px">
    <div class="container q-layout">
      <form id="q-form" novalidate onsubmit="return false">

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">1</div><h2>¿Cómo quieres tus pizzas?</h2></div>
          <div class="q-modes">
            <label class="q-mode"><input type="radio" name="modalidad" value="selladas" checked>
              <div class="q-mode__box"><div class="q-mode__title">Pizzas selladas</div><div class="q-mode__price">Desde {MAYOR_TXT} / pizza · mín. {MIN_MAY}</div><div class="q-mode__desc">Congeladas y selladas, listas en 7 minutos. El precio depende de cada cuánto compras.</div></div></label>
            <label class="q-mode"><input type="radio" name="modalidad" value="servicio">
              <div class="q-mode__box"><div class="q-mode__title">{SERV_PREG}</div><div class="q-mode__price">Cotiza con nosotros · mín. {MIN_SERV}</div><div class="q-mode__desc">Pizzero, horno, gas y garzón para tu evento. Te enviamos el valor según lo que necesites.</div></div></label>
          </div>
          <div id="compra-wrap" style="margin-top:1.4rem" hidden>
            <h3 id="compra-t" style="font-size:1.05rem;margin-bottom:.7rem">¿Cada cuánto vas a comprar?</h3>
            <div class="q-modes" role="radiogroup" aria-labelledby="compra-t">
              <label class="q-mode"><input type="radio" name="compra" value="ocasional" checked>
                <div class="q-mode__box"><div class="q-mode__title">Compra ocasional</div><div class="q-mode__price">{OCA_TXT} / pizza</div><div class="q-mode__desc">Una sola vez o de vez en cuando, desde {MIN_MAY} pizzas. {OCA_CON_IVA} con IVA.</div></div></label>
              <label class="q-mode"><input type="radio" name="compra" value="constante">
                <div class="q-mode__box"><div class="q-mode__title">Compra constante</div><div class="q-mode__price">{MAYOR_TXT} / pizza</div><div class="q-mode__desc">{MIN_MAY} pizzas o más cada semana o cada mes. {MAYOR_CON_IVA} con IVA.</div></div></label>
            </div>
          </div>
          <label class="q-check" id="horno-wrap" hidden><input type="checkbox" id="horno"><div><strong>Necesito que me faciliten horno(s)</strong><span>Lo cotizamos aparte en la llamada, según cantidad y fechas.</span></div></label>
        </div>

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">2</div><h2>Tu evento o negocio</h2></div>
          <div class="q-grid">
            <div class="field"><label for="tipo">Tipo de evento o negocio</label><select id="tipo">{opts}</select></div>
            <div class="field" id="fecha-wrap"><label for="fecha">Fecha</label><input id="fecha" type="date"></div>
            <div class="field" id="negocio-wrap" hidden><label for="negocio">Nombre del negocio *</label><input id="negocio" autocomplete="organization" placeholder="Ej: Hotel Las Lilas"></div>
            <div class="field"><label for="comuna">Comuna *</label><input id="comuna" autocomplete="address-level2" placeholder="Ej: Ñuñoa"></div>
            <div class="field" id="inv-wrap"><label for="invitados">Nº de invitados (opcional)</label><input id="invitados" type="number" min="1" inputmode="numeric" placeholder="Ej: 60"></div>
            <div class="field" id="mensual-wrap" hidden><label for="mensual">Pizzas al mes que calculas comprar</label><input id="mensual" type="number" min="1" inputmode="numeric" placeholder="Ej: 120"></div>
            <div class="field" id="muestras-wrap" hidden><label for="muestras">¿Quieres muestras?</label><select id="muestras"><option value="No">No</option><option value="Sí">Sí</option></select></div>
            <div class="field full"><label for="direccion">Dirección</label><input id="direccion" autocomplete="street-address" placeholder="Calle y número (opcional)"></div>
          </div>
        </div>

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">3</div><h2>Cantidad de pizzas</h2></div>
          <div class="q-qty">
            <div class="stepper" id="qty-stepper"><button type="button" data-d="-1" aria-label="Una pizza menos">−</button><input type="number" id="qty" inputmode="numeric" aria-label="Cantidad total de pizzas"><button type="button" data-d="1" aria-label="Una pizza más">+</button></div>
            <div class="q-reco" id="reco">Pide la cantidad de pizzas que quieras: no necesitas calcular por persona. Cada pizza de 14×34 cm rinde 6 porciones.</div>
          </div>
          <div class="q-warning" id="qty-warn"></div>
        </div>

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">4</div><h2>Sabores</h2></div>
          <div class="seg q-flv-mode">
            <label><input type="radio" name="flv-mode" value="surtido" checked><span>Surtido a tu gusto</span></label>
            <label><input type="radio" name="flv-mode" value="equitativo"><span>Aleatorio equitativo</span></label>
          </div>
          <div class="q-flavor-status" id="flv-status"></div>
          <div id="flv-list">{flv_rows}
          </div>
        </div>

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">5</div><h2>Tus datos</h2></div>
          <div class="q-grid">
            <div class="field full"><label for="nombre">Nombre *</label><input id="nombre" autocomplete="name" placeholder="Ej: María González"></div>
            <div class="field"><label for="telefono">WhatsApp *</label><input id="telefono" type="tel" autocomplete="tel" placeholder="+56 9 XXXX XXXX"></div>
            <div class="field"><label for="email">Email</label><input id="email" type="email" autocomplete="email" placeholder="nombre@correo.cl"></div>
            <div class="field"><label for="horario">¿Cuándo prefieres que te llamemos?</label>
              <select id="horario"><option>Cualquier horario</option><option>Mañana (9:00 – 13:00)</option><option>Tarde (14:00 – 18:00)</option><option>Después de las 18:00</option></select></div>
            <div class="field full"><label for="comentarios">Comentarios</label><textarea id="comentarios" placeholder="Horario, restricciones alimentarias, si el lugar tiene horno, estacionamiento…"></textarea></div>
          </div>
        </div>
      </form>

      <aside class="q-sticky" id="resumen">
        <div class="q-summary">
          <h3>Tu cotización</h3>
          <div class="q-summary__sub">Se actualiza en tiempo real</div>
          <div class="q-row"><span>Modalidad</span><span id="r-mod">—</span></div>
          <div class="q-row"><span>Evento o negocio</span><span id="r-evento">—</span></div>
          <div class="q-row" id="r-negocio-row" hidden><span>Negocio</span><span id="r-negocio">—</span></div>
          <div class="q-row" id="r-fecha-row"><span>Fecha</span><span id="r-fecha">—</span></div>
          <div class="q-row"><span>Comuna</span><span id="r-comuna">—</span></div>
          <div class="q-row"><span>Envío</span><span id="r-envio">—</span></div>
          <div class="q-row" id="r-inv-row"><span>Invitados</span><span id="r-inv">—</span></div>
          <div class="q-row" id="r-mensual-row" hidden><span>Pizzas al mes</span><span id="r-mensual">—</span></div>
          <div class="q-row" id="r-muestras-row" hidden><span>Muestras</span><span id="r-muestras">—</span></div>
          <div class="q-row"><span>Pizzas</span><span id="r-qty" class="accent">—</span></div>
          <div class="q-row" id="r-precio-row"><span>Precio por pizza</span><span id="r-precio">—</span></div>
          <div class="q-row" id="r-serv-row" hidden><span>Servicios</span><span>Pizzero, horno, gas y garzón</span></div>
          <div class="q-row" id="r-neto-row"><span>Neto</span><span id="r-neto">—</span></div>
          <div class="q-row" id="r-iva-row"><span>IVA 19%</span><span id="r-iva">—</span></div>
          <div class="q-row" id="r-horno-row" hidden><span>Horno</span><span>A cotizar en la llamada</span></div>
          <div class="q-total"><div class="q-total__label">Total estimado</div><div class="q-total__value" id="r-total">$—</div><div class="q-total__sub" id="r-total-sub">—</div></div>
          <div class="q-pay" id="r-pay"><div><small>Anticipo 40%</small><strong id="r-ant">$—</strong></div><div><small>Saldo 60%</small><strong id="r-saldo">$—</strong></div></div>
          <p class="q-disclaimer"><strong>Precio referencial.</strong> {ENVIO} Pizzas selladas: {DOS_PRECIOS}. {SERV_TXT} Al recibir tu cotización agendamos una llamada para afinar cantidades, sabores y logística.</p>
          <p class="form-err" id="q-err" hidden></p>
          <button type="button" class="btn btn-primary btn-block" id="send" style="margin-top:1.2rem">Enviar cotización</button>
          <div class="done-box" id="q-done" hidden>
            <h4 id="q-done-title">¡Tu cotización está lista!</h4>
            <p id="q-done-text">Envíanos el resumen por WhatsApp y agendamos una llamada para afinar cantidades, sabores y logística.</p>
            <a href="#" class="btn btn-wsp" id="q-done-wsp" target="_blank" rel="noopener">{WSP_SVG} Continuar por WhatsApp</a>
            <button type="button" class="q-link" id="q-edit">Editar cotización</button>
          </div>
        </div>
      </aside>
    </div>
  </section>

  <div class="q-mobilebar" aria-hidden="true"><div><small>Total estimado</small><strong id="m-total">$—</strong></div><a href="#resumen" class="btn btn-primary">Ver y enviar</a></div>
''' + footer(f'\n  <script src="/cotizar.js?v={ASSETS_V}" defer></script>')
write('cotizar', cot)

# ───────────────────────── sitemap / robots / manifest ─────────────────────────
prio = {'index': '1.0', M: '0.9', E: '0.9', 'cotizar': '0.8'}
urls = [s for s in WRITTEN if CONFIRMADO.get(s) is not False]
_sm_prev = open(WEB + 'sitemap.xml', encoding='utf-8').read() if os.path.exists(WEB + 'sitemap.xml') else ''
PREV_MOD = dict(re.findall(r'<loc>(.*?)</loc><lastmod>(.*?)</lastmod>', _sm_prev))
def lastmod(s):
    """Fecha real del último cambio: hoy si la página cambió; si no, la que ya tenía en el sitemap."""
    if CHANGED.get(s, True): return TODAY
    u = SITE + U(s)
    return PREV_MOD.get(u) or PREV_MOD.get(u + '.html') or TODAY
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{SITE}{U(s)}</loc><lastmod>{lastmod(s)}</lastmod><priority>{prio.get(s, "0.5" if s in ("nosotros", "archivo") else "0.7")}</priority></url>\n' for s in urls) + '</urlset>\n'
with open(WEB + 'sitemap.xml', 'w', encoding='utf-8', newline='\n') as f: f.write(sm)
with open(WEB + 'robots.txt', 'w', encoding='utf-8', newline='\n') as f: f.write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
with open(WEB + 'site.webmanifest', 'w', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps({"name": "Roble Pizzas", "short_name": "Roble Pizzas", "icons": [{"src": "/logo-roble-pizzas.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#F7F2EA", "background_color": "#F7F2EA", "display": "standalone", "start_url": "/"}, ensure_ascii=False, indent=2))
print('ok sitemap.xml', len(urls), 'URLs')

# ───────────────────────── redirecciones ─────────────────────────
# GitHub Pages no permite 301 de servidor. Cada dirección antigua queda como una página mínima con
# canonical + meta refresh inmediato (Google la trata como redirección permanente). Para un 301 real,
# crear la misma regla en Cloudflare (ver PENDIENTES.md).
REDIRECTS = {
    'pizza-para-celebraciones/index.html': 'pizza-para-fiestas',
    'pizza-para-aniversarios/index.html': 'pizza-para-fiestas',
    'pizza-para-baby-shower/index.html': 'pizza-para-fiestas',
    'pizza-para-bautizos/index.html': 'pizza-para-fiestas',
    'pizza-para-fiestas-familiares/index.html': 'pizza-para-fiestas',
    'pizza-para-despedidas/index.html': 'pizza-para-fiestas',
    'pizza-para-eventos-en-casa.html': 'pizza-para-fiestas',
    'catering-a-domicilio/index.html': 'catering-para-eventos-santiago',
    'catering-pizza-artesanal-santiago.html': 'catering-para-eventos-santiago',
    'catering-para-cumpleanos/index.html': 'pizzas-para-cumpleanos',
    'comida-para-cumpleanos-adultos/index.html': 'pizzas-para-cumpleanos',
    'ideas-cumpleanos-adultos/index.html': 'pizzas-para-cumpleanos',
    'ideas-para-cumpleanos-en-casa/index.html': 'pizzas-para-cumpleanos',
    'que-servir-en-un-cumpleanos/index.html': 'pizzas-para-cumpleanos',
    'pizza-para-cumpleanos.html': 'pizzas-para-cumpleanos',
    'catering-para-empresas/index.html': 'pizzas-eventos-corporativos',
    'pizza-party-empresas/index.html': 'pizzas-eventos-corporativos',
    'pizza-para-eventos-corporativos.html': 'pizzas-eventos-corporativos',
    'catering-para-graduaciones/index.html': 'pizza-para-graduaciones',
    'pizza-para-graduaciones.html': 'pizza-para-graduaciones',
    'pizza-para-matrimonios.html': 'pizza-para-matrimonios',
    'pizza-party-que-es/index.html': 'pizza-party-santiago',
    'pizza-party-vs-asado/index.html': 'pizza-party-santiago',
    'pizzeria-movil-eventos/index.html': 'pizzas-con-horno-para-eventos',
    'comida-para-eventos/index.html': 'pizzas-para-eventos',
    'pizza-napolitana-eventos/index.html': 'pizzas-para-eventos',
    'landing-pages.html': 'index',
}
for old, new in REDIRECTS.items():
    to = U(new)
    os.makedirs(WEB + (os.path.dirname(old) or '.'), exist_ok=True)
    with open(WEB + old, 'w', encoding='utf-8', newline='\n') as f:
        f.write(f'''<!DOCTYPE html>
<html lang="es-CL">
<head>
  <meta charset="UTF-8">
  <title>Roble Pizzas</title>
  <link rel="canonical" href="{SITE}{to}">
  <meta http-equiv="refresh" content="0; url={to}">
  <script>location.replace("{to}");</script>
</head>
<body>
  <p>Esta página se movió. <a href="{to}">Ir a {PAGES[new]["anchor"]}</a>.</p>
</body>
</html>
''')
print('ok', len(REDIRECTS), 'redirecciones')

# ───────────────────────── revisiones SEO ─────────────────────────

def norm(s):
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s)).lower()
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return ' '.join(re.sub(r'[^a-z0-9 ]+', ' ', s).split())

problems = []
for slug, content in WRITTEN.items():
    n_h1 = len(re.findall(r'<h1[\s>]', content))
    if n_h1 != 1: problems.append(f'{slug}: {n_h1} H1')
    for href in re.findall(r'href="(/[^"#?]*)', content):
        target = href.lstrip('/')
        target = target + 'index.html' if (target == '' or target.endswith('/')) else target
        if not os.path.exists(WEB + target) and not os.path.exists(WEB + target + '.html'): problems.append(f'{slug}: enlace roto {href}')
for slug, kw in CHECKS:
    c = WRITTEN[slug]
    k = norm(kw)
    parts = {'title': re.search(r'<title>(.*?)</title>', c).group(1), 'H1': re.search(r'<h1>(.*?)</h1>', c, re.S).group(1),
             'primer párrafo': re.search(r'<p class="hero__lead">(.*?)</p>', c, re.S).group(1),
             'H2': ' | '.join(re.findall(r'<h2>(.*?)</h2>', c, re.S))}
    miss = [name for name, txt in parts.items() if k not in norm(txt)]
    if miss: print(f'  aviso keyword "{kw}" no está en {", ".join(miss)} → {slug}')
print('\n'.join(problems) if problems else 'Revisión técnica OK: un H1 por página y enlaces internos sin errores.')

# ───────────────────────── PENDIENTES.md ─────────────────────────
MARK = re.compile(r'\[(?:FOTO|FOTOS REALES|TESTIMONIO REAL|CONFIRMAR|CONTENIDO REAL)[^\]]*\]|FOTO COME SALVAJE: pendiente permiso')
lines = ['# Pendientes del sitio Roble Pizzas', '', f'Generado por `generar_paginas.py` el {TODAY}. Se actualiza solo al regenerar.', '',
         '## Marcadores visibles en las páginas', '']
for slug, content in WRITTEN.items():
    body = content.split('<body', 1)[1]
    found = {}
    for m in MARK.findall(body): found[m] = found.get(m, 0) + 1
    for m, cnt in found.items():
        lines.append(f'- `{U(slug)}`: {m}' + (f' (×{cnt})' if cnt > 1 else ''))
lines += ['', '## Decisiones y configuración pendientes', '',
          '- **[CONFIRMAR] Páginas en espera:** ' + ', '.join(f'`{U(s)}`' for s, ok in CONFIRMADO.items() if not ok) +
          '. Están publicadas con aviso, `noindex` y fuera del sitemap. Al confirmarlas, cambia su valor a `True` en `CONFIRMADO` y regenera.',
          '- **Redirección 301 real:** GitHub Pages no hace 301. Hoy `/pizza-para-celebraciones/` → `/pizza-para-fiestas/` funciona con canonical + meta refresh. '
          'Para un 301 de servidor, crea en Cloudflare (Rules → Redirect Rules) una regla: URI path igual a `/pizza-para-celebraciones/` → `https://roblepizzas.cl/pizza-para-fiestas/`, código 301.',
          '- **Recepción de cotizaciones:** el cotizador y el formulario B2B llegan por WhatsApp. Si quieres recibirlos también por correo, crea un formulario en un servicio como Formspree y pega su URL en `formEndpoint` dentro de `script.js`.',
          '- **Datos del producto por confirmar antes de escribir guías nuevas:** temperatura de horneado y duración en el congelador (hoy el sitio solo dice "7 minutos en cualquier horno" y "congeladas hasta hornear").',
          f'- **Precios vigentes (23-12-2026):** los servicios ({SERV_QUE}) no muestran precio en la web: se cotizan, desde {MIN_SERV} pizzas. Las selladas se venden desde {MIN_MAY} pizzas: {MAYOR_TXT} en compra constante (semanal o mensual) y {OCA_TXT} en compra ocasional.',
          '- **Fotos que faltan:** horno clásico industrial funcionando en un evento, pizzas selladas en su envase y en un congelador. Hoy esas secciones usan fotos de pizzas ya horneadas.',
          '- **Fotos de Come Salvaje:** no se usan hasta tener su permiso por escrito (idealmente que diga si se puede recortar su marca). Los lugares donde irían están marcados con `<!-- FOTO COME SALVAJE: pendiente permiso -->`.',
          f'- **Muestras:** el sitio dice que la cantidad de muestras depende del volumen mensual. Conviene definir una tabla interna (p. ej. cuántas pizzas de muestra según pizzas/mes).',
          '- **Reventa:** si se confirma, revisar rotulación del envase y documentación (resolución sanitaria) para venta a público.', '']
with open(WEB + '_herramientas/PENDIENTES.md', 'w', encoding='utf-8', newline='\n') as f: f.write('\n'.join(lines))
print('ok _herramientas/PENDIENTES.md')
