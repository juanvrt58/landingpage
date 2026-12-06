# -*- coding: utf-8 -*-
"""Genera las páginas HTML estáticas de Roble Pizzas.
Uso: python _herramientas/generar_paginas.py  (sobrescribe los .html de la raíz)
Los precios están en P_SERV/MIN_SERV/P_SELL/MIN_SELL (y en script.js para el cotizador)."""
import json, os, html
from PIL import Image

WEB = r'c:/Users/juanv/OneDrive/Escritorio/Proyectos/Roble Pizzas/Roble Pizzas Web/'
SITE = 'https://roblepizzas.cl'
PHONE = '+56 9 9199 9301'
WA = '56991999301'
TODAY = '2026-12-06'

P_SERV, MIN_SERV = 7500, 35
P_SELL, MIN_SELL = 6700, 25
def clp(n): return '$' + f'{int(n):,}'.replace(',', '.')

DIMS = {}
for f in os.listdir(WEB + 'img'):
    if f.endswith(('.webp', '.jpg')):
        DIMS[f] = Image.open(WEB + 'img/' + f).size

def img(name, alt, cls='', eager=False, sizes=None):
    w, h = DIMS[name]
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ''
    return f'<img src="img/{name}" alt="{html.escape(alt)}" width="{w}" height="{h}" {load}{c}>'

WSP_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'

FLAVORS = [
    ('pepperoni', 'Pepperoni', 'Infaltable', 'Queso y pepperoni en abundancia. La clásica que no puede faltar en ningún evento.'),
    ('pollo-bbq', 'Pollo BBQ', 'Un hit siempre', 'Pollo desmenuzado con salsa barbecue sobre queso gratinado.'),
    ('mechada', 'Mechada', 'Bien nuestra', 'Carne mechada acompañada con cebolla crispy.'),
    ('capresse', 'Capresse', 'Para paladares refinados', 'Pesto y tomate deshidratado sobre queso gratinado.'),
    ('vegetariana', 'Vegetariana', 'Sin carne', 'Tomate deshidratado, alcachofa, champiñón y aceitunas.'),
    ('queso', 'Queso', 'Ideal para niños', 'Queso gratinado, simple y perfecta para los más chicos.'),
]

LANDINGS = [
    ('pizzas-para-eventos.html', 'Pizzas para eventos', 'Precio por pizza, con o sin servicio. Desde 25 unidades.'),
    ('pizzas-eventos-masivos.html', 'Eventos masivos', 'Ferias, colegios, empresas y celebraciones de 100 a 1.000+ personas.'),
    ('pizzas-congeladas-para-eventos.html', 'Pizzas congeladas', 'Selladas y listas para hornear en 7 minutos en cualquier horno.'),
    ('pizzas-por-mayor.html', 'Pizzas por mayor', 'Compra por cantidad a precio por unidad. 6 sabores para combinar.'),
    ('pizzas-eventos-corporativos.html', 'Eventos corporativos', 'After office, aniversarios, capacitaciones y fiestas de fin de año.'),
    ('pizzas-para-cumpleanos.html', 'Cumpleaños', 'Infantiles, de 15, de 50… calcula cuántas pizzas necesitas.'),
    ('pizzas-con-horno-para-eventos.html', 'Con horno y pizzero', 'Llevamos un horno industrial y una persona que hornea en tu evento.'),
]

# ───────────────────────── piezas comunes ─────────────────────────

def head(title, desc, path, schemas=(), og='og-roble-pizzas.jpg', robots='index, follow, max-image-preview:large'):
    url = SITE + '/' + ('' if path == 'index.html' else path)
    sch = '\n'.join(f'  <script type="application/ld+json">\n{json.dumps(s, ensure_ascii=False, indent=2)}\n  </script>' for s in schemas)
    return f'''<!DOCTYPE html>
<html lang="es-CL">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <meta name="robots" content="{robots}">
  <meta name="theme-color" content="#F7F2EA">
  <meta name="geo.region" content="CL-RM">
  <meta name="geo.placename" content="Santiago, Chile">
  <link rel="canonical" href="{url}">

  <link rel="icon" type="image/png" sizes="32x32" href="favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png">
  <link rel="manifest" href="site.webmanifest">

  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_CL">
  <meta property="og:site_name" content="Roble Pizzas">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}/img/{og}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="style.css">
{sch}
</head>
'''

def nav(active=''):
    items = [('index.html', 'Inicio'), ('index.html#modalidades', 'Modalidades'), ('index.html#sabores', 'Sabores'),
             ('nosotros.html', 'Nosotros'), ('archivo.html', 'Galería')]
    lis = ''.join(f'<li><a href="{h}"{" class=\"active\"" if h == active else ""}>{t}</a></li>' for h, t in items)
    return f'''<body>
  <nav class="nav" aria-label="Principal">
    <div class="container nav__inner">
      <a href="index.html" class="nav__logo" aria-label="Roble Pizzas, inicio">
        <img src="img/logo-roble-pizzas.webp" alt="" width="48" height="48">
        <span class="nav__logo-text">Roble Pizzas<small>Pizzas para eventos</small></span>
      </a>
      <ul class="nav__links">
        {lis}
        <li><a href="cotizar.html" class="btn btn-primary">Cotizar ahora</a></li>
      </ul>
      <button class="hamburger" aria-label="Abrir menú" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </nav>
'''

def footer(extra_js=''):
    serv = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t, _ in LANDINGS)
    return f'''
  <footer class="footer">
    <div class="container">
      <div class="footer__grid">
        <div>
          <div class="footer__brand"><img src="img/logo-roble-pizzas.webp" alt="" width="52" height="52" loading="lazy"><strong>Roble Pizzas</strong></div>
          <p>Pizzas para eventos en Santiago, vendidas por cantidad. Con horno y pizzero en tu evento, o selladas para que las hornees tú.</p>
        </div>
        <div>
          <h4>Servicios</h4>
          <ul>{serv}</ul>
        </div>
        <div>
          <h4>Navegar</h4>
          <ul>
            <li><a href="index.html">Inicio</a></li>
            <li><a href="index.html#sabores">Sabores</a></li>
            <li><a href="nosotros.html">Nosotros</a></li>
            <li><a href="archivo.html">Galería</a></li>
            <li><a href="cotizar.html">Cotizar</a></li>
          </ul>
        </div>
        <div>
          <h4>Contacto</h4>
          <ul>
            <li><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {PHONE}</a></li>
            <li><a href="tel:+{WA}">Llamar {PHONE}</a></li>
            <li><a href="https://www.instagram.com/roblepizzas" target="_blank" rel="noopener">Instagram @roblepizzas</a></li>
            <li>Santiago y Región Metropolitana</li>
          </ul>
        </div>
      </div>
      <div class="footer__bottom">
        <span>© 2026 Roble Pizzas · Juan Vial</span>
        <span>Precios referenciales en pesos chilenos (CLP)</span>
      </div>
    </div>
  </footer>

  <a class="wsp-float" href="https://wa.me/{WA}?text={'Hola%20Roble%20Pizzas%2C%20quiero%20cotizar%20pizzas%20para%20un%20evento'}" target="_blank" rel="noopener" aria-label="Escríbenos por WhatsApp">{WSP_SVG}</a>

  <script src="script.js"></script>{extra_js}
</body>
</html>
'''

def breadcrumb(name):
    return f'<nav class="breadcrumb" aria-label="Ruta"><a href="index.html">Inicio</a><span>/</span>{html.escape(name)}</nav>'

def crumb_schema(name, path):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{path}"}]}

def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def offers():
    return [
        {"@type": "Offer", "name": "Servicio con horno y pizzero", "price": str(P_SERV), "priceCurrency": "CLP",
         "eligibleQuantity": {"@type": "QuantitativeValue", "minValue": MIN_SERV, "unitText": "pizzas"},
         "description": f"Precio referencial por pizza, mínimo {MIN_SERV}. Incluye horno y una persona que hornea en el evento.",
         "url": f"{SITE}/cotizar.html?modalidad=servicio"},
        {"@type": "Offer", "name": "Pizzas selladas para eventos", "price": str(P_SELL), "priceCurrency": "CLP",
         "eligibleQuantity": {"@type": "QuantitativeValue", "minValue": MIN_SELL, "unitText": "pizzas"},
         "description": f"Precio referencial por pizza congelada y sellada, mínimo {MIN_SELL}.",
         "url": f"{SITE}/cotizar.html?modalidad=selladas"},
    ]

def service_schema(name, desc, path):
    return {"@context": "https://schema.org", "@type": "Service", "name": name, "description": desc,
            "serviceType": "Pizzas para eventos", "url": f"{SITE}/{path}",
            "provider": {"@type": "LocalBusiness", "@id": f"{SITE}/#negocio", "name": "Roble Pizzas"},
            "areaServed": {"@type": "AdministrativeArea", "name": "Región Metropolitana de Santiago, Chile"},
            "offers": offers()}

def plans(lead='', title='Dos formas de tener pizzas en tu evento', sub=None, alt=False, tipo=''):
    sub = sub or 'Pagas por pizza, no por persona. Elige la modalidad que calce con tu evento.'
    t = f'&tipo={tipo}' if tipo else ''
    serv = f'''
        <article class="plan plan--dark fade-up">
          <span class="plan__badge">Todo incluido</span>
          <h3>Con horno y pizzero</h3>
          <p>Llegamos con un horno clásico industrial y una persona que hornea y entrega las pizzas recién salidas durante tu evento.</p>
          <div class="plan__price">{clp(P_SERV)}</div>
          <div class="plan__unit">por pizza · <strong>mínimo {MIN_SERV} pizzas</strong></div>
          <ul>
            <li>Pizzas rectangulares de 14×34 cm (≈6 porciones c/u)</li>
            <li>Horno clásico industrial en el lugar</li>
            <li>Una persona que hornea y sirve las pizzas</li>
            <li>Combina los sabores que quieras</li>
          </ul>
          <a href="cotizar.html?modalidad=servicio{t}" class="btn btn-primary btn-block">Cotizar con horno y pizzero</a>
        </article>'''
    sell = f'''
        <article class="plan fade-up">
          <span class="plan__badge">Tú las horneas</span>
          <h3>Pizzas selladas</h3>
          <p>Pizzas congeladas y selladas, listas para hornear en solo 7 minutos en cualquier horno. Ideales si tienes cocina o casino.</p>
          <div class="plan__price">{clp(P_SELL)}</div>
          <div class="plan__unit">por pizza · <strong>mínimo {MIN_SELL} pizzas</strong></div>
          <ul>
            <li>Vienen selladas y congeladas</li>
            <li>Listas en 7 minutos en cualquier tipo de horno</li>
            <li>Formato plano que ahorra espacio en el congelador</li>
            <li class="plan__opt">Opcional: te facilitamos hornos (se cotiza aparte)</li>
          </ul>
          <a href="cotizar.html?modalidad=selladas{t}" class="btn btn-dark btn-block">Cotizar pizzas selladas</a>
        </article>'''
    cards = (sell + serv) if lead == 'selladas' else (serv + sell)
    return f'''
  <section class="section{' section--alt' if alt else ''}" id="modalidades">
    <div class="container">
      <div class="section-head text-center fade-up">
        <span class="eyebrow">Modalidades y precios</span>
        <h2>{title}</h2>
        <p>{sub}</p>
      </div>
      <div class="plans">{cards}
      </div>
      <p class="plans-note fade-up"><strong>Precios referenciales.</strong> Cuando nos envíes tu cotización, agendamos una llamada para conocer los detalles de tu evento y recomendarte cantidades, sabores y logística. El total puede variar según comuna y requerimientos especiales.</p>
    </div>
  </section>
'''

def steps(alt=False):
    return f'''
  <section class="section{' section--alt' if alt else ''}" id="como-funciona">
    <div class="container">
      <div class="section-head text-center fade-up">
        <span class="eyebrow">Cómo funciona</span>
        <h2>De la cotización a la mesa, en 4 pasos</h2>
      </div>
      <div class="steps">
        <div class="step fade-up"><h3>Cotizas en línea</h3><p>Eliges modalidad, cantidad de pizzas y sabores. Ves el precio referencial al instante y nos lo envías por WhatsApp.</p></div>
        <div class="step fade-up"><h3>Agendamos una llamada</h3><p>Conversamos sobre tu evento: invitados, horarios y lugar. Te recomendamos cantidades y la mejor combinación de sabores.</p></div>
        <div class="step fade-up"><h3>Reservas tu fecha</h3><p>Confirmas con un anticipo del 40%. El saldo se paga antes del evento.</p></div>
        <div class="step fade-up"><h3>A disfrutar</h3><p>Llegamos con horno y pizzero, o recibes tus pizzas selladas listas para hornear en 7 minutos.</p></div>
      </div>
    </div>
  </section>
'''

def product(alt=False, title='Pizzas pensadas para eventos', reverse=False):
    return f'''
  <section class="section{' section--alt' if alt else ''}" id="producto">
    <div class="container split{' split--reverse' if reverse else ''}">
      <div class="media-card media-card--45 fade-up">{img('pizza-pollo-bbq-pepperoni-manos.webp', 'Pizza rectangular de pepperoni y de pollo BBQ sobre tabla de madera y papel a cuadros')}</div>
      <div class="fade-up">
        <span class="eyebrow">El producto</span>
        <h2>{title}</h2>
        <div class="prose" style="margin-top:1.2rem">
          <p>Trabajamos con las pizzas de <strong>Come Salvaje</strong>: rectangulares, sin bordes, de masa esponjosa por dentro y crujiente por fuera. Se congelan en su punto y se calientan en cualquier tipo de horno en solo 7 minutos.</p>
          <p>El formato rectangular es clave en un evento: se corta en porciones parejas, se toma con la mano y se sirve rápido en bandejas o tablas. Nadie se queda con el pedazo chico.</p>
        </div>
        <div class="stats">
          <div class="stat"><div class="stat__n">14×34 cm</div><div class="stat__l">Formato rectangular, sin bordes</div></div>
          <div class="stat"><div class="stat__n">7 min</div><div class="stat__l">En cualquier tipo de horno</div></div>
          <div class="stat"><div class="stat__n">≈6</div><div class="stat__l">Porciones por pizza</div></div>
          <div class="stat"><div class="stat__n">6 sabores</div><div class="stat__l">Para combinar libremente</div></div>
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
    return f'''
  <section class="section{' section--alt' if alt else ''}" id="sabores">
    <div class="container">
      <div class="section-head text-center fade-up">
        <span class="eyebrow">Sabores</span>
        <h2>{title}</h2>
        <p>Reparte tu pedido entre los sabores que quieras. Si no sabes cuáles elegir, te recomendamos una mezcla en la llamada.</p>
      </div>
      <div class="flavors">{cards}
      </div>
    </div>
  </section>
'''

def calc(alt=False, default='picoteo'):
    def opt(v, label):
        return f'<label><input type="radio" name="calc-tipo" value="{v}"{" checked" if v == default else ""}><span>{label}</span></label>'
    return f'''
  <section class="section{' section--alt' if alt else ''}" id="calculadora">
    <div class="container">
      <div class="section-head text-center fade-up">
        <span class="eyebrow">Calculadora</span>
        <h2>¿Cuántas pizzas necesito?</h2>
        <p>Una referencia rápida para partir. En la llamada la ajustamos a tu evento.</p>
      </div>
      <div class="calc fade-up" id="calc">
        <div class="calc__form">
          <div class="field">
            <label for="calc-invitados">Número de invitados</label>
            <input type="number" id="calc-invitados" min="1" max="5000" value="50" inputmode="numeric">
          </div>
          <div class="field">
            <span class="label">¿Cómo se servirán las pizzas?</span>
            <div class="seg">{opt('picoteo', 'Cóctel / picoteo')}{opt('principal', 'Comida principal')}{opt('infantil', 'Cumpleaños infantil')}</div>
            <span class="hint">Referencia: una persona come unas 4 porciones como comida principal (≈⅔ de pizza) y unas 3 en cóctel o cumpleaños infantil (½ pizza).</span>
          </div>
        </div>
        <div class="calc__result" aria-live="polite">
          <p style="margin-bottom:.3rem">Te recomendamos</p>
          <div class="calc__big"><span id="calc-pizzas">—</span> <small>pizzas</small></div>
          <p id="calc-porciones" style="margin-top:.3rem">—</p>
          <div class="calc__rows">
            <div class="calc__row"><span>Con horno y pizzero</span><strong id="calc-servicio">—</strong></div>
            <div class="calc__row"><span>Pizzas selladas</span><strong id="calc-selladas">—</strong></div>
          </div>
          <a href="cotizar.html" id="calc-link" class="btn btn-primary btn-block">Cotizar esta cantidad →</a>
        </div>
      </div>
    </div>
  </section>
'''

def faq(faqs, alt=False, title='Preguntas frecuentes'):
    items = ''.join(f'<details class="fade-up"><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faqs)
    return f'''
  <section class="section{' section--alt' if alt else ''}" id="preguntas">
    <div class="container">
      <div class="section-head text-center fade-up"><span class="eyebrow">Dudas</span><h2>{title}</h2></div>
      <div class="faq">{items}</div>
    </div>
  </section>
'''

def uses(exclude='', alt=False, title='Pizzas para cada tipo de evento'):
    cards = ''.join(f'<a class="use fade-up" href="{h}"><h3>{t}</h3><p>{d}</p></a>' for h, t, d in LANDINGS if h != exclude)
    if len([1 for h, _, _ in LANDINGS if h != exclude]) % 3:
        cards += '<a class="use use--cta fade-up" href="cotizar.html"><h3>¿No sabes cuál elegir?</h3><p>Cotiza y en la llamada te recomendamos la mejor opción.</p></a>'
    return f'''
  <section class="section{' section--alt' if alt else ''}">
    <div class="container">
      <div class="section-head text-center fade-up"><span class="eyebrow">Según tu evento</span><h2>{title}</h2></div>
      <div class="uses">{cards}</div>
    </div>
  </section>
'''

def cta(title='¿Cuántas pizzas necesita tu evento?', text='Cotiza en 2 minutos, ve el precio al instante y te llamamos para afinar los detalles.', modalidad='', tipo=''):
    q = '&'.join(x for x in [f'modalidad={modalidad}' if modalidad else '', f'tipo={tipo}' if tipo else ''] if x)
    return f'''
  <section class="cta-band">
    <div class="container fade-up">
      <h2>{title}</h2>
      <p>{text}</p>
      <div class="cta-band__btns">
        <a href="cotizar.html{'?' + q if q else ''}" class="btn btn-primary">Cotizar ahora →</a>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="btn btn-light">Escribir por WhatsApp</a>
      </div>
    </div>
  </section>
'''

def ref_table(guests=(50, 100, 200, 300, 500, 1000), per=0.5, caption='cóctel / picoteo (½ pizza por persona)'):
    rows = ''
    for g in guests:
        p = int(-(-g * per // 1))
        rows += f'<tr><td>{g:,} personas'.replace(',', '.') + f'</td><td>{p:,}'.replace(',', '.') + f'</td><td>{clp(max(p, MIN_SERV) * P_SERV)}</td><td>{clp(max(p, MIN_SELL) * P_SELL)}</td></tr>'
    return f'''<div class="table-wrap fade-up"><table class="ref-table">
          <thead><tr><th>Invitados</th><th>Pizzas</th><th>Con horno y pizzero</th><th>Selladas</th></tr></thead>
          <tbody>{rows}</tbody></table></div>
        <p class="table-note">Referencia para {caption}. Precios referenciales; la cantidad final la ajustamos contigo en la llamada.</p>'''

def hero_landing(name, eyebrow, h1, lead, image, alt, modalidad='', tipo='', facts=()):
    q = '&'.join(x for x in [f'modalidad={modalidad}' if modalidad else '', f'tipo={tipo}' if tipo else ''] if x)
    fl = ''.join(f'<li>{f}</li>' for f in facts)
    return f'''
  <header class="hero hero--landing">
    <div class="container hero__grid">
      <div class="fade-up">
        {breadcrumb(name)}
        <span class="eyebrow">{eyebrow}</span>
        <h1>{h1}</h1>
        <p class="hero__lead">{lead}</p>
        <div class="hero__btns">
          <a href="cotizar.html{'?' + q if q else ''}" class="btn btn-primary">Cotizar ahora →</a>
          <a href="#modalidades" class="btn btn-ghost">Ver precios</a>
        </div>
        <ul class="hero__facts">{fl}</ul>
      </div>
      <div class="hero__media fade-up">
        <div class="hero__img">{img(image, alt, eager=True)}</div>
        <div class="price-tag"><div class="price-tag__label">Desde</div><div class="price-tag__value">{clp(P_SELL)} <small>/ pizza</small></div><div class="price-tag__note">Precio referencial</div></div>
      </div>
    </div>
  </header>
  <div class="checker" aria-hidden="true"></div>
'''

def text_section(eyebrow, title, body, image=None, alt='', alt_bg=False, reverse=False):
    if image:
        return f'''
  <section class="section{' section--alt' if alt_bg else ''}">
    <div class="container split{' split--reverse' if reverse else ''}">
      <div class="media-card media-card--45 fade-up">{img(image, alt)}</div>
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

# Las landings se publican como carpetas (/pizzas-para-eventos/) y todos los enlaces son
# absolutos desde la raíz del dominio, porque hay páginas en subcarpetas.
LMAP = {h: '/' + h[:-5] + '/' for h, _, _ in LANDINGS}
ROOT_FILES = ['cotizar.html', 'nosotros.html', 'archivo.html', 'style.css', 'script.js', 'cotizar.js',
              'site.webmanifest', 'favicon-32x32.png', 'favicon-16x16.png', 'apple-touch-icon.png']

def fix_links(c):
    for k, v in LMAP.items():
        c = c.replace(f'{SITE}/{k}', SITE + v).replace(f'"{k}', f'"{v}')
    c = c.replace('href="index.html#', 'href="/#').replace('href="index.html"', 'href="/"')
    for f in ROOT_FILES:
        c = c.replace(f'"{f}', f'"/{f}')
    return c.replace('src="img/', 'src="/img/')

def write(path, content):
    if path in LMAP:
        path = LMAP[path].strip('/') + '/index.html'
        os.makedirs(WEB + os.path.dirname(path), exist_ok=True)
    if path.endswith('.html') or path == 'sitemap.xml':
        content = fix_links(content)
    with open(WEB + path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)
    print('ok', path, len(content) // 1024, 'KB')

# ───────────────────────── INDEX ─────────────────────────

FAQ_HOME = [
    ('¿Cuánto cuestan las pizzas para un evento?', f'Tenemos dos modalidades: con horno y pizzero a {clp(P_SERV)} por pizza (mínimo {MIN_SERV} pizzas), o pizzas selladas para que las hornees tú a {clp(P_SELL)} por pizza (mínimo {MIN_SELL}). Son precios referenciales: tras tu cotización agendamos una llamada para conocer el evento y darte recomendaciones.'),
    ('¿Qué diferencia hay entre las dos modalidades?', 'Con horno y pizzero, llegamos a tu evento con un horno clásico industrial y una persona que hornea y entrega las pizzas recién salidas. Con pizzas selladas, recibes las pizzas congeladas y las horneas tú en 7 minutos; si no tienes horno, te lo podemos facilitar (se cotiza aparte).'),
    ('¿Cuántas pizzas necesito para mi evento?', 'Cada pizza de 14×34 cm rinde 6 porciones y una persona come aproximadamente 4 cuando la pizza es la comida principal (≈⅔ de pizza por persona). Si es cóctel, picoteo o cumpleaños infantil, calcula unas 3 porciones (½ pizza) por persona. En la llamada ajustamos la cantidad a tu evento.'),
    ('¿Qué tamaño tienen las pizzas?', 'Son rectangulares de 14×34 cm, sin bordes, con masa esponjosa y crujiente. Rinden aproximadamente 6 porciones cada una.'),
    ('¿El precio de la cotización es el final?', 'No, es un precio referencial. Después de recibir tu cotización agendamos una llamada para conocer los detalles del evento (lugar, horarios, invitados) y confirmarte el valor final. Puede variar según la comuna o requerimientos especiales.'),
    ('¿Cómo reservo mi fecha?', 'Con un anticipo del 40% del total. El saldo se paga antes del evento. Puedes reservar con al menos 4 días de anticipación.'),
    ('¿En qué zonas trabajan?', 'En Santiago y la Región Metropolitana. Para otras zonas, escríbenos y lo conversamos.'),
]

home_schemas = [
    {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": f"{SITE}/#negocio", "name": "Roble Pizzas",
     "description": "Pizzas para eventos en Santiago, vendidas por cantidad: con horno y pizzero en el evento, o selladas para hornear en 7 minutos.",
     "url": SITE + "/", "telephone": "+56991999301", "image": f"{SITE}/img/og-roble-pizzas.jpg", "logo": f"{SITE}/logo-roble-pizzas.png",
     "priceRange": "$$", "currenciesAccepted": "CLP",
     "address": {"@type": "PostalAddress", "addressLocality": "Santiago", "addressRegion": "Región Metropolitana", "addressCountry": "CL"},
     "areaServed": {"@type": "AdministrativeArea", "name": "Región Metropolitana de Santiago, Chile"},
     "founder": {"@type": "Person", "name": "Juan Vial"},
     "sameAs": ["https://www.instagram.com/roblepizzas"],
     "makesOffer": offers()},
    faq_schema(FAQ_HOME),
]

index = head('Pizzas para Eventos en Santiago | Por cantidad, desde $6.700 — Roble Pizzas',
             f'Pizzas para eventos en Santiago, por cantidad. Con horno y pizzero a {clp(P_SERV)} por pizza (mín. {MIN_SERV}) o selladas para hornear en 7 min a {clp(P_SELL)} (mín. {MIN_SELL}). Cotiza en línea.',
             'index.html', home_schemas) + nav('index.html') + f'''
  <header class="hero">
    <div class="container hero__grid">
      <div class="fade-up">
        <span class="eyebrow">Pizzas para eventos · Santiago</span>
        <h1>Pizzas para tu evento, <em>por cantidad</em> y sin complicaciones</h1>
        <p class="hero__lead">Eliges cuántas pizzas necesitas y cómo las quieres: con horno y una persona horneando en tu evento, o selladas para que las hornees tú en 7 minutos.</p>
        <div class="hero__btns">
          <a href="cotizar.html" class="btn btn-primary">Cotizar mi evento →</a>
          <a href="#modalidades" class="btn btn-ghost">Ver precios</a>
        </div>
        <ul class="hero__facts"><li>Desde 25 pizzas</li><li>Listas en 7 minutos</li><li>6 sabores</li><li>Santiago y RM</li></ul>
      </div>
      <div class="hero__media fade-up">
        <div class="hero__img">{img('hero-manos-pizzas.webp', 'Invitados tomando porciones de pizza rectangular de una tabla de madera', eager=True)}</div>
        <div class="price-tag"><div class="price-tag__label">Desde</div><div class="price-tag__value">{clp(P_SELL)} <small>/ pizza</small></div><div class="price-tag__note">Precio referencial · mín. {MIN_SELL}</div></div>
        <div class="sticker">≈6 porciones c/u</div>
      </div>
    </div>
  </header>

  <div class="strip" aria-hidden="true">
    <div class="strip__track">
      {''.join(f'<span class="strip__item">{t}</span>' for t in ['Pizzas rectangulares 14×34 cm', 'Masa esponjosa y crujiente', 'Listas en 7 minutos', 'Horno y pizzero incluidos', 'Pizzas selladas desde 25 unidades', '6 sabores'] * 2)}
    </div>
  </div>
''' + plans() + product(alt=True) + flavors() + calc(alt=True) + steps() + f'''
  <section class="section section--tight section--alt">
    <div class="container">
      <div class="photo-band">
        <figure class="fade-up">{img('tabla-capresse-mechada-ancho.webp', 'Tabla con porciones de pizza Capresse y Mechada sobre papel a cuadros')}</figure>
        <figure class="fade-up">{img('porciones-coctel.webp', 'Porciones de pizza de pepperoni y capresse cortadas para cóctel en un evento')}</figure>
        <figure class="fade-up">{img('pizza-pepperoni-pollo-bbq.webp', 'Pizza de pepperoni y pizza de pollo BBQ enteras sobre tabla de madera')}</figure>
      </div>
    </div>
  </section>
''' + uses() + faq(FAQ_HOME, alt=True) + cta() + footer()
write('index.html', index)

# ───────────────────────── LANDINGS ─────────────────────────

def landing(path, crumb, title, desc, hero, sections, faqs, svc_name, svc_desc, cta_kw=None):
    schemas = [service_schema(svc_name, svc_desc, path), faq_schema(faqs), crumb_schema(crumb, path)]
    page = head(title, desc, path, schemas) + nav() + hero_landing(crumb, **hero) + ''.join(sections) + faq(faqs, alt=True) + uses(exclude=path, title='Otras opciones que te pueden servir') + cta(**(cta_kw or {})) + footer()
    write(path, page)

# 1. Pizzas para eventos
landing('pizzas-para-eventos.html', 'Pizzas para eventos',
    'Pizzas para Eventos en Santiago | Desde $6.700 por pizza — Roble Pizzas',
    f'Compra pizzas para eventos en Santiago por cantidad: con horno y pizzero ({clp(P_SERV)} c/u, mín. {MIN_SERV}) o selladas para hornear ({clp(P_SELL)} c/u, mín. {MIN_SELL}). 6 sabores. Cotiza en línea.',
    dict(eyebrow='Pizzas para eventos en Santiago', h1='Pizzas para eventos, <em>cotizadas por pizza</em>',
         lead='Cumpleaños, matrimonios, fiestas de empresa o celebraciones familiares. Elige cuántas pizzas necesitas y cómo las quieres: con horno y pizzero en tu evento, o selladas para hornear tú. Precio claro por unidad.',
         image='manos-pizzas-ancho.webp', alt='Invitados tomando porciones de pizza en un evento',
         facts=('Precio por pizza', 'Desde 25 unidades', 'Listas en 7 minutos')),
    [plans(),
     text_section('Por qué funciona', '¿Por qué pizzas para tu evento?', '''
          <p>La pizza es de las pocas comidas que le gusta a casi todo el mundo: niños, adultos, vegetarianos y los que comen de todo. Se come con la mano, de pie o sentado, y no necesita cubiertos ni platos elaborados.</p>
          <p>Nuestro formato rectangular suma algo más: <strong>se corta en porciones parejas</strong>, entra fácil en bandejas y sale caliente en tandas de 7 minutos, así el ritmo del evento no se corta.</p>
          <ul class="checklist"><li>Precio por pizza: sabes exactamente cuánto pagas</li><li>Mezcla de sabores para todos los gustos, incluida una vegetariana</li><li>Sin montaje complicado ni cocina en el lugar</li></ul>''',
          image='mesa-evento-pizzas.webp', alt='Mesa de evento con tabla de pizzas, servilletas y vasos', alt_bg=True),
     product(), flavors(alt=True), calc(), steps(alt=True)],
    [('¿Cuánto cuestan las pizzas para un evento?', FAQ_HOME[0][1]),
     ('¿Cuántas pizzas necesito por persona?', FAQ_HOME[2][1]),
     ('¿Qué incluye el servicio con horno y pizzero?', f'Las pizzas, un horno clásico industrial y una persona que las hornea y entrega recién salidas durante tu evento. El precio es {clp(P_SERV)} por pizza con un mínimo de {MIN_SERV} pizzas.'),
     ('¿Con cuánta anticipación debo cotizar?', 'Con al menos 4 días de anticipación. En temporada alta (noviembre a enero) conviene escribir antes para asegurar tu fecha.'),
     ('¿El precio es final?', FAQ_HOME[4][1])],
    'Pizzas para eventos en Santiago', 'Venta de pizzas para eventos por cantidad, con o sin horno y pizzero, en Santiago y la Región Metropolitana.')

# 2. Eventos masivos
landing('pizzas-eventos-masivos.html', 'Eventos masivos',
    'Pizzas para Eventos Masivos en Santiago | 100 a 1.000+ personas — Roble Pizzas',
    'Pizzas para eventos masivos: ferias, colegios, empresas y celebraciones grandes. Listas en 7 minutos, porciones parejas y precio por pizza. Te ayudamos a planificar cantidades y hornos.',
    dict(eyebrow='Eventos masivos', h1='Pizzas para eventos masivos, <em>sin filas eternas</em>',
         lead='Ferias, festivales, colegios, empresas y celebraciones de cientos de personas. Pizzas que salen listas en 7 minutos, un formato que se corta en porciones parejas y una logística que planificamos contigo antes del evento.',
         image='porciones-coctel.webp', alt='Porciones de pizza rectangulares listas para servir en un evento masivo',
         facts=('100 a 1.000+ personas', 'Tandas de 7 minutos', 'Planificación previa')),
    [text_section('Volumen sin caos', 'Lo que hace que funcione con mucha gente', '''
          <p>En un evento grande el problema casi nunca es la comida: es el ritmo. Con pizzas congeladas que se hornean en <strong>7 minutos</strong>, la producción se ordena en tandas y siempre hay pizzas saliendo.</p>
          <ul class="checklist"><li><strong>Stock planificado:</strong> las pizzas llegan congeladas y selladas, así sabes desde antes cuántas hay.</li><li><strong>Porciones parejas:</strong> el formato de 14×34 cm se corta en ≈6 porciones iguales, sin desperdicio.</li><li><strong>Hornos según tu ritmo:</strong> en la llamada definimos cuántos hornos y personas necesitas para que nadie espere.</li><li><strong>Sabores que rinden:</strong> combina clásicos como pepperoni y queso con opciones como mechada o vegetariana.</li></ul>''',
          image='tabla-capresse-mechada.webp', alt='Tabla con muchas porciones de pizza Capresse y Mechada'),
     f'''
  <section class="section section--alt">
    <div class="container" style="max-width:960px">
      <div class="section-head text-center fade-up"><span class="eyebrow">Referencia</span><h2>¿Cuántas pizzas para un evento masivo?</h2><p>Valores aproximados para un formato cóctel. Para comida principal, considera el doble de pizzas.</p></div>
      {ref_table()}
    </div>
  </section>
''', plans(), steps(alt=True)],
    [('¿Pueden atender eventos de 500 o más personas?', 'Sí. Para eventos grandes planificamos en la llamada la cantidad de pizzas, hornos y personas necesarias según los horarios de tu evento, para mantener un ritmo constante de pizzas saliendo.'),
     ('¿Cuántas pizzas necesito para 300 personas?', f'Como referencia, en formato cóctel unas 150 pizzas (≈900 porciones) y como comida principal unas 200 (4 porciones por persona). Con pizzas selladas serían aprox. {clp(150 * P_SELL)} y con horno y pizzero aprox. {clp(150 * P_SERV)} para el formato cóctel (precios referenciales).'),
     ('¿Cuántos hornos se necesitan?', 'Depende de cuántas personas atiendas y en cuánto tiempo. Cada tanda está lista en unos 7 minutos; con esa base calculamos contigo los hornos necesarios en la llamada. Si compras pizzas selladas y no tienes hornos suficientes, te los podemos facilitar (se cotiza aparte).'),
     ('¿Con cuánta anticipación debo reservar un evento masivo?', 'Reservamos con al menos 4 días de anticipación. Para eventos de varios cientos de personas, mientras antes mejor: así aseguramos stock, hornos y personal.'),
     ('¿El precio es final?', FAQ_HOME[4][1])],
    'Pizzas para eventos masivos', 'Pizzas para ferias, colegios, empresas y eventos de cientos de personas en Santiago, con planificación de cantidades y hornos.',
    dict(title='Planifiquemos tu evento masivo', text='Cuéntanos cuántas personas esperas y en qué horario. Te enviamos una propuesta y lo afinamos en una llamada.'))

# 3. Pizzas congeladas
landing('pizzas-congeladas-para-eventos.html', 'Pizzas congeladas para eventos',
    'Pizzas Congeladas para Eventos | Listas en 7 minutos — Roble Pizzas',
    f'Pizzas congeladas y selladas para eventos: rectangulares de 14×34 cm, listas en 7 minutos en cualquier horno. {clp(P_SELL)} por pizza desde {MIN_SELL} unidades. Santiago.',
    dict(eyebrow='Pizzas congeladas', h1='Pizzas congeladas para eventos, <em>listas en 7 minutos</em>',
         lead=f'Pizzas rectangulares de 14×34 cm, congeladas y selladas, que se calientan en cualquier tipo de horno en solo 7 minutos. Para tu evento desde {MIN_SELL} unidades a {clp(P_SELL)} cada una.',
         image='pizza-pepperoni-pollo-bbq-ancho.webp', alt='Pizzas rectangulares de pepperoni y pollo BBQ recién horneadas',
         modalidad='selladas', facts=(f'Desde {MIN_SELL} pizzas', 'Cualquier tipo de horno', 'Formato que ahorra espacio')),
    [text_section('Paso a paso', 'Cómo se preparan', '''
          <p>Las pizzas están pensadas para que cualquiera las deje perfectas, sin ser pizzero.</p>
          <ul class="checklist"><li><strong>Guárdalas congeladas</strong> hasta el momento de hornear. Su formato plano está pensado para ocupar poco espacio en el congelador.</li><li><strong>Precalienta el horno</strong>: sirve cualquier tipo de horno.</li><li><strong>Hornea unos 7 minutos</strong>, hasta que el queso burbujee y la base quede crujiente.</li><li><strong>Corta en ≈6 porciones</strong> y sirve en tablas o bandejas.</li></ul>
          <p>Junto con tu pedido te enviamos las indicaciones de horneado.</p>''',
          image='pizza-pepperoni-pollo-bbq.webp', alt='Pizza de pepperoni y de pollo BBQ sobre papel a cuadros', alt_bg=True),
     plans(lead='selladas', title='Selladas o con servicio: tú eliges'),
     text_section('¿No tienes horno?', 'Te facilitamos hornos', '''
          <p>Si compras pizzas selladas y el lugar de tu evento no tiene horno (o tiene uno solo y necesitas más ritmo), <strong>te podemos facilitar hornos</strong>. Se cotiza aparte según cantidad y fechas.</p>
          <p>Y si prefieres desentenderte por completo, elige la modalidad <a href="pizzas-con-horno-para-eventos.html" style="color:var(--tomato);font-weight:700">con horno y pizzero</a>: llegamos con el horno y una persona que hornea por ti.</p>''',
          image='porciones-coctel.webp', alt='Porciones de pizza recién horneadas sobre tabla de madera', reverse=True),
     flavors(alt=True)],
    [('¿En qué horno se pueden calentar?', 'En cualquier tipo de horno. Están listas en aproximadamente 7 minutos, hasta que el queso burbujee y la base quede crujiente. Te enviamos las indicaciones con tu pedido.'),
     ('¿Cuál es el pedido mínimo de pizzas congeladas?', f'{MIN_SELL} pizzas, a {clp(P_SELL)} cada una (precio referencial). Puedes repartirlas entre los 6 sabores.'),
     ('¿Cuánto rinde cada pizza?', 'Cada pizza mide 14×34 cm y rinde 6 porciones. Una persona come unas 4 como comida principal y unas 3 en un cóctel.'),
     ('¿Cómo las mantengo hasta el evento?', 'Congeladas hasta el momento de hornear. Su formato plano y rectangular está pensado para optimizar el espacio en el congelador.'),
     ('¿Y si no tengo horno?', 'Te podemos facilitar hornos para tu evento; se cotiza aparte. También puedes elegir la modalidad con horno y pizzero.')],
    'Pizzas congeladas para eventos', 'Venta de pizzas congeladas y selladas para eventos, listas en 7 minutos en cualquier horno, con opción de facilitar hornos.',
    dict(modalidad='selladas', title='Pide tus pizzas congeladas', text=f'Desde {MIN_SELL} pizzas. Elige sabores, ve el precio al instante y coordinamos la entrega en una llamada.'))

# 4. Por mayor
def vol_table():
    rows = ''.join(f'<tr><td>{q} pizzas</td><td>{"—" if q < MIN_SERV else clp(q * P_SERV)}</td><td>{clp(q * P_SELL)}</td><td>≈{q * 6} porciones</td></tr>' for q in (25, 35, 50, 100, 200, 400))
    return f'''
  <section class="section section--alt">
    <div class="container" style="max-width:960px">
      <div class="section-head text-center fade-up"><span class="eyebrow">Precios por volumen</span><h2>Cuánto pagas según la cantidad</h2><p>Precio fijo por unidad: {clp(P_SELL)} selladas (mín. {MIN_SELL}) o {clp(P_SERV)} con horno y pizzero (mín. {MIN_SERV}).</p></div>
      <div class="table-wrap fade-up"><table class="ref-table">
        <thead><tr><th>Cantidad</th><th>Con horno y pizzero</th><th>Selladas</th><th>Rinde</th></tr></thead>
        <tbody>{rows}</tbody></table></div>
      <p class="table-note">Precios referenciales en CLP. Para compras grandes o recurrentes, conversémoslo en la llamada.</p>
    </div>
  </section>
'''

landing('pizzas-por-mayor.html', 'Pizzas por mayor',
    'Pizzas por Mayor en Santiago | Desde 25 unidades — Roble Pizzas',
    f'Compra pizzas por mayor en Santiago: {clp(P_SELL)} por pizza sellada desde {MIN_SELL} unidades, o {clp(P_SERV)} con horno y pizzero desde {MIN_SERV}. 6 sabores para combinar. Cotiza en línea.',
    dict(eyebrow='Venta por mayor', h1='Pizzas por mayor: <em>compra por cantidad</em>, paga por pizza',
         lead=f'Precio por unidad, desde {MIN_SELL} pizzas y 6 sabores para combinar. Para eventos, empresas, colegios, clubes, centros de padres y celebraciones grandes.',
         image='tabla-capresse-mechada-ancho.webp', alt='Muchas porciones de pizza rectangular Capresse y Mechada sobre tabla',
         modalidad='selladas', facts=(f'{clp(P_SELL)} c/u sellada', f'Mínimo {MIN_SELL}', '6 sabores')),
    [vol_table(),
     text_section('Para quién', 'Pensado para compras grandes', '''
          <ul class="checklist"><li><strong>Empresas y casinos:</strong> almuerzos, celebraciones y actividades internas.</li><li><strong>Colegios y centros de padres:</strong> kermesses, aniversarios, giras y actividades.</li><li><strong>Clubes y organizaciones:</strong> campeonatos, ferias y eventos de beneficio.</li><li><strong>Productoras y banqueteras:</strong> un producto consistente para sumar a tu propuesta.</li></ul>
          <p>Puedes repartir tu pedido entre los sabores disponibles y, si lo necesitas, sumar hornos o el servicio con pizzero.</p>''',
          image='hero-manos-pizzas.webp', alt='Varias personas tomando porciones de pizza de una tabla'),
     plans(lead='selladas', alt=True), flavors()],
    [('¿Cuál es el mínimo para comprar pizzas por mayor?', f'{MIN_SELL} pizzas selladas a {clp(P_SELL)} c/u, o {MIN_SERV} pizzas con horno y pizzero a {clp(P_SERV)} c/u. Precios referenciales.'),
     ('¿Puedo combinar sabores en un mismo pedido?', 'Sí. En el cotizador repartes la cantidad entre los 6 sabores. Si prefieres, te recomendamos una mezcla en la llamada.'),
     ('¿Hay precio especial para volúmenes grandes o compras recurrentes?', 'Los precios publicados son referenciales. Si necesitas volúmenes grandes o compras periódicas, cuéntanos en la cotización y lo conversamos en la llamada.'),
     ('¿Cuánto rinde cada pizza?', 'Cada pizza de 14×34 cm rinde aproximadamente 6 porciones.'),
     ('¿Cómo se paga?', 'Se reserva con un anticipo del 40% y el saldo se paga antes de la entrega o del evento.')],
    'Pizzas por mayor', 'Venta de pizzas por cantidad en Santiago, con precio por unidad desde 25 pizzas.',
    dict(modalidad='selladas', title='Cotiza tu pedido por mayor', text='Indica la cantidad y los sabores. Ves el total al instante y te llamamos para coordinar.'))

# 5. Corporativos
landing('pizzas-eventos-corporativos.html', 'Eventos corporativos',
    'Pizzas para Eventos Corporativos en Santiago | Roble Pizzas',
    f'Pizzas para eventos corporativos: after office, aniversarios, capacitaciones y fiestas de fin de año. Con horno y pizzero ({clp(P_SERV)} c/u) o selladas ({clp(P_SELL)} c/u). Precio por pizza, fácil de presupuestar.',
    dict(eyebrow='Eventos de empresa', h1='Pizzas para eventos <em>corporativos</em>',
         lead='After office, aniversarios, capacitaciones, lanzamientos y fiestas de fin de año. Llegamos con horno y una persona que hornea, o te entregamos las pizzas selladas para tu casino u oficina.',
         image='pizza-pepperoni-pollo-bbq-ancho.webp', alt='Pizzas de pepperoni y pollo BBQ sobre tabla para un evento de empresa',
         tipo='Evento corporativo', facts=('Precio por pizza', 'Opción vegetariana', 'Santiago y RM')),
    [text_section('Para quien organiza', 'Fácil de presupuestar, fácil de servir', '''
          <p>Organizar comida para un equipo no debería ser un proyecto aparte. Con un precio por pizza sabes desde el principio cuánto vas a gastar, y lo ajustas según la cantidad de asistentes.</p>
          <ul class="checklist"><li><strong>Presupuesto claro:</strong> cantidad × precio por pizza.</li><li><strong>Para todos:</strong> 6 sabores, incluida una vegetariana.</li><li><strong>Se come de pie:</strong> porciones parejas, ideales para networking y after office.</li><li><strong>Sin montar una cocina:</strong> llevamos el horno o las horneas en el casino en 7 minutos.</li></ul>''',
          image='mesa-evento-pizzas.webp', alt='Mesa con tabla de pizzas lista para un after office', alt_bg=True),
     f'''
  <section class="section">
    <div class="container">
      <div class="section-head text-center fade-up"><span class="eyebrow">Ocasiones</span><h2>¿Para qué tipo de actividad?</h2></div>
      <div class="steps">
        <div class="step fade-up"><h3>After office</h3><p>Pizzas saliendo del horno mientras el equipo conversa. Formato cóctel, ½ pizza por persona.</p></div>
        <div class="step fade-up"><h3>Capacitaciones</h3><p>Almuerzo rápido y rico entre jornadas, sin salir de la oficina.</p></div>
        <div class="step fade-up"><h3>Aniversarios y fin de año</h3><p>Celebraciones grandes con horno y pizzero para que nadie del equipo tenga que cocinar.</p></div>
        <div class="step fade-up"><h3>Lanzamientos y ferias</h3><p>Para atraer público al stand o atender a clientes e invitados.</p></div>
      </div>
    </div>
  </section>
''', plans(alt=True, tipo='Evento corporativo'), flavors()],
    [('¿Pueden llevar las pizzas a nuestra oficina?', 'Sí, trabajamos en Santiago y la Región Metropolitana. Con la modalidad con horno y pizzero llegamos con todo; con las pizzas selladas coordinamos la entrega en la llamada.'),
     ('¿Hay opciones vegetarianas?', 'Sí, la pizza Vegetariana lleva tomate deshidratado, alcachofa, champiñón y aceitunas. Puedes combinarla con los demás sabores.'),
     ('¿Cuántas pizzas pido para un after office de 40 personas?', f'Como referencia, unas 20 pizzas (≈120 porciones). Recuerda que el mínimo con horno y pizzero es {MIN_SERV} pizzas y con pizzas selladas, {MIN_SELL}.'),
     ('¿Qué espacio necesita el servicio con horno?', 'Lo coordinamos en la llamada según el lugar: revisamos el espacio, los horarios y el acceso para que todo funcione sin interrumpir la actividad.'),
     ('¿El precio es final?', FAQ_HOME[4][1])],
    'Pizzas para eventos corporativos', 'Pizzas para after office, aniversarios, capacitaciones y fiestas de empresa en Santiago.',
    dict(tipo='Evento corporativo', title='Cotiza el evento de tu equipo', text='Indica asistentes y fecha. Ves el precio al instante y lo afinamos en una llamada.'))

# 6. Cumpleaños
landing('pizzas-para-cumpleanos.html', 'Cumpleaños',
    'Pizzas para Cumpleaños en Santiago | Por cantidad — Roble Pizzas',
    f'Pizzas para cumpleaños infantiles y de adultos en Santiago. Calcula cuántas necesitas, elige sabores y cotiza: con horno y pizzero ({clp(P_SERV)} c/u) o selladas ({clp(P_SELL)} c/u).',
    dict(eyebrow='Cumpleaños', h1='Pizzas para cumpleaños, <em>calientes y sin estrés</em>',
         lead='Cumpleaños infantiles, de 15, de 30 o de 60. Calcula cuántas pizzas necesitas, elige los sabores y cotiza en minutos. Tú te dedicas a celebrar.',
         image='hero-manos-pizzas.webp', alt='Manos tomando porciones de pizza en una celebración de cumpleaños',
         tipo='Cumpleaños', facts=('Infantiles y adultos', 'Sabor queso para niños', 'Desde 25 pizzas')),
    [calc(default='infantil'),
     text_section('Consejos', 'Qué sabores elegir según el cumpleaños', '''
          <p><strong>Cumpleaños infantil:</strong> los niños van a lo seguro. Recomendamos mayoría de <strong>Queso</strong> y <strong>Pepperoni</strong>, y algo de Pollo BBQ para los papás.</p>
          <p><strong>Cumpleaños de adultos:</strong> una mezcla de clásicos y sabores distintos funciona muy bien: Pepperoni, <strong>Mechada</strong>, <strong>Capresse</strong> y Pollo BBQ, más una Vegetariana para quien no come carne.</p>
          <p><strong>¿Quieres desentenderte?</strong> Con horno y pizzero, una persona hornea y entrega las pizzas recién salidas mientras tú estás con tus invitados.</p>''',
          image='pizza-pollo-bbq-pepperoni-manos.webp', alt='Pizzas de pepperoni y pollo BBQ servidas en un cumpleaños', alt_bg=True),
     plans(tipo='Cumpleaños'), flavors(alt=True)],
    [('¿Cuántas pizzas necesito para un cumpleaños infantil?', 'Como referencia, media pizza por niño (≈3 porciones). Para 30 niños serían unas 15 pizzas; considera el mínimo de pedido según la modalidad y suma pizzas para los adultos.'),
     ('¿Cuál es el sabor favorito de los niños?', 'Queso y Pepperoni son los más seguros para los más chicos.'),
     ('¿Cuál es el pedido mínimo?', f'{MIN_SELL} pizzas selladas ({clp(P_SELL)} c/u) o {MIN_SERV} pizzas con horno y pizzero ({clp(P_SERV)} c/u). Precios referenciales.'),
     ('¿Llegan a la casa?', 'Sí, en Santiago y la Región Metropolitana. Los detalles de la llegada o la entrega los coordinamos en la llamada.'),
     ('¿Cómo reservo la fecha?', FAQ_HOME[5][1])],
    'Pizzas para cumpleaños', 'Pizzas para cumpleaños infantiles y de adultos en Santiago, con o sin horno y pizzero.',
    dict(tipo='Cumpleaños', title='Cotiza las pizzas del cumpleaños', text='Elige cantidad y sabores. Ves el total al instante y te llamamos para coordinar.'))

# 7. Con horno y pizzero
landing('pizzas-con-horno-para-eventos.html', 'Con horno y pizzero',
    'Pizzas con Horno y Pizzero para tu Evento | $7.500 por pizza — Roble Pizzas',
    f'Servicio de pizzas con horno y pizzero para eventos en Santiago: llevamos el horno y una persona que hornea y sirve. {clp(P_SERV)} por pizza, mínimo {MIN_SERV}. También facilitamos hornos.',
    dict(eyebrow='Servicio con horno', h1='Pizzas con <em>horno y pizzero</em> en tu evento',
         lead=f'Llevamos un horno clásico industrial y una persona que hornea y entrega las pizzas recién salidas. Tú te preocupas de tus invitados. {clp(P_SERV)} por pizza, mínimo {MIN_SERV}.',
         image='manos-pizzas-ancho.webp', alt='Invitados sirviéndose pizza recién horneada en un evento',
         modalidad='servicio', facts=(f'{clp(P_SERV)} por pizza', 'Horno industrial incluido', 'Una persona horneando')),
    [text_section('Qué incluye', 'Todo lo necesario para que salgan pizzas calientes', f'''
          <ul class="checklist"><li><strong>Las pizzas</strong> que elijas, repartidas entre los 6 sabores.</li><li><strong>Un horno clásico industrial</strong> para hornear en el lugar del evento.</li><li><strong>Una persona</strong> que hornea, corta y entrega las pizzas durante el servicio.</li></ul>
          <p>El precio es de <strong>{clp(P_SERV)} por pizza</strong> con un mínimo de {MIN_SERV} pizzas. Es referencial: en la llamada revisamos el lugar, los horarios y la cantidad de invitados para confirmarte el valor final.</p>''',
          image='pizza-pepperoni-pollo-bbq.webp', alt='Pizzas recién horneadas listas para servir', alt_bg=True),
     f'''
  <section class="section">
    <div class="container">
      <div class="section-head text-center fade-up"><span class="eyebrow">El día del evento</span><h2>Así funciona el servicio</h2></div>
      <div class="steps">
        <div class="step fade-up"><h3>Llegamos antes</h3><p>Coordinamos la hora de llegada para instalar el horno y tener todo listo antes del servicio.</p></div>
        <div class="step fade-up"><h3>Primeras tandas</h3><p>Cada tanda está lista en unos 7 minutos, así las primeras pizzas salen rápido.</p></div>
        <div class="step fade-up"><h3>Servicio continuo</h3><p>Se hornea, corta y entrega en porciones mientras dure el pedido.</p></div>
        <div class="step fade-up"><h3>Cerramos</h3><p>Al terminar retiramos el horno y dejamos el espacio ordenado.</p></div>
      </div>
    </div>
  </section>
''', text_section('Solo hornos', '¿Ya tienes las pizzas y te faltan hornos?', '''
          <p>Si compras <a href="pizzas-congeladas-para-eventos.html" style="color:var(--tomato);font-weight:700">pizzas selladas</a> y prefieres hornearlas tú o tu equipo, también te podemos <strong>facilitar hornos</strong> para el evento. Se cotiza aparte según cantidad de hornos y fechas.</p>''', alt_bg=True),
     plans(), flavors(alt=True)],
    [('¿Qué incluye el servicio con horno y pizzero?', f'Las pizzas, un horno clásico industrial y una persona que hornea y entrega las pizzas durante tu evento. {clp(P_SERV)} por pizza, mínimo {MIN_SERV} (precio referencial).'),
     ('¿Pueden facilitarme solo el horno?', 'Sí, para pedidos de pizzas selladas podemos facilitar hornos. Se cotiza aparte según la cantidad y las fechas.'),
     ('¿Qué necesito tener en el lugar?', 'Lo revisamos en la llamada según el lugar del evento: espacio para el horno, acceso y horarios. Así llegamos preparados.'),
     ('¿Cuánto demora cada pizza?', 'Aproximadamente 7 minutos por tanda, por eso el servicio mantiene un ritmo constante de pizzas saliendo.'),
     ('¿El precio es final?', FAQ_HOME[4][1])],
    'Pizzas con horno y pizzero para eventos', 'Servicio de pizzas para eventos con horno y una persona que hornea en el lugar, en Santiago y la Región Metropolitana.',
    dict(modalidad='servicio', title='Lleva el horno a tu evento', text=f'{clp(P_SERV)} por pizza, mínimo {MIN_SERV}. Cotiza en 2 minutos y te llamamos para coordinar.'))

# ───────────────────────── NOSOTROS ─────────────────────────
nos = head('Nosotros — Roble Pizzas | Pizzas para eventos en Santiago',
           'Conoce a Roble Pizzas y a Juan Vial: experiencia en eventos y servicio, ahora enfocados en pizzas por cantidad para celebraciones en Santiago.',
           'nosotros.html', [crumb_schema('Nosotros', 'nosotros.html')]) + nav('nosotros.html') + f'''
  <header class="hero hero--landing">
    <div class="container hero__grid">
      <div class="fade-up">
        {breadcrumb('Nosotros')}
        <span class="eyebrow">Quiénes somos</span>
        <h1>Gente de eventos, <em>obsesionada con que todo salga bien</em></h1>
        <p class="hero__lead">Roble Pizzas nació haciendo pizza en eventos. Hoy nos enfocamos en lo que más nos piden: pizzas ricas, en cantidad y con un servicio que no falla.</p>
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
        <div style="margin-top:2rem"><a href="cotizar.html" class="btn btn-primary">Cotizar mi evento →</a></div>
      </div>
      <div class="media-card media-card--45 fade-up">{img('equipo-roble-evento.webp', 'Equipo de Roble Pizzas sirviendo en un evento')}</div>
    </div>
  </section>

  <section class="section section--alt">
    <div class="container">
      <div class="section-head text-center fade-up"><span class="eyebrow">Cómo trabajamos</span><h2>Lo que puedes esperar de nosotros</h2></div>
      <div class="steps">
        <div class="step fade-up"><h3>Precios claros</h3><p>Precio por pizza y un total referencial desde el primer momento. Sin letra chica.</p></div>
        <div class="step fade-up"><h3>Te asesoramos</h3><p>En una llamada revisamos tu evento y te recomendamos cantidades y sabores.</p></div>
        <div class="step fade-up"><h3>Puntualidad</h3><p>Llegamos con tiempo y cumplimos lo acordado. En un evento, eso lo es todo.</p></div>
        <div class="step fade-up"><h3>Trato directo</h3><p>Hablas conmigo desde la cotización hasta el día del evento.</p></div>
      </div>
    </div>
  </section>

  <section class="section section--tight">
    <div class="container">
      <figure class="media-card media-card--wide fade-up">{img('invitados-evento.webp', 'Invitados disfrutando pizza en un evento de Roble Pizzas')}</figure>
    </div>
  </section>
''' + cta('¿Conversamos sobre tu evento?', 'Cuéntanos qué estás organizando y te ayudamos a calcular cuántas pizzas necesitas.') + footer()
write('nosotros.html', nos)

# ───────────────────────── GALERÍA ─────────────────────────
GAL = [
    ('hero-manos-pizzas.webp', 'pizzas', 'Tabla para compartir: Capresse y Mechada'),
    ('pizza-pepperoni-pollo-bbq.webp', 'pizzas', 'Pepperoni y Pollo BBQ'),
    ('invitados-evento.webp', 'eventos', 'Invitados en un evento Roble Pizzas'),
    ('porciones-coctel.webp', 'pizzas', 'Porciones formato cóctel'),
    ('tabla-capresse-mechada.webp', 'pizzas', 'Capresse y Mechada en porciones'),
    ('equipo-roble-evento.webp', 'eventos', 'Servicio en evento'),
    ('pizza-pollo-bbq-pepperoni-manos.webp', 'pizzas', 'Recién salidas del horno'),
    ('mesa-evento-pizzas.webp', 'pizzas', 'Mesa lista para servir'),
    ('juan-vial-roble-pizzas.webp', 'eventos', 'Juan Vial en un evento'),
]
figs = ''.join(f'<figure data-cat="{c}">{img(f, t)}<figcaption>{t}</figcaption></figure>' for f, c, t in GAL)
gal = head('Galería — Roble Pizzas | Fotos de nuestras pizzas para eventos',
           'Fotos de las pizzas rectangulares que ofrecemos para eventos y de nuestro trabajo en celebraciones en Santiago.',
           'archivo.html', [crumb_schema('Galería', 'archivo.html')]) + nav('archivo.html') + f'''
  <header class="q-header">
    <div class="container fade-up">
      <span class="eyebrow">Galería</span>
      <h1>Así se ven nuestras pizzas</h1>
      <p>Fotos reales de las pizzas y de nuestro trabajo en eventos.</p>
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
write('archivo.html', gal)

# ───────────────────────── COTIZAR ─────────────────────────
flv_rows = ''.join(f'''
            <div class="q-flavor" data-i="{i}">
              <div class="q-flavor__img"><img src="img/sabor-{k}.webp" alt="" loading="lazy"></div>
              <div><div class="q-flavor__name">{n}</div><div class="q-flavor__desc">{d}</div></div>
              <div class="stepper stepper--sm"><button type="button" data-d="-1" aria-label="Quitar una {n}">−</button><input type="number" min="0" value="0" inputmode="numeric" aria-label="Cantidad de pizzas {n}"><button type="button" data-d="1" aria-label="Agregar una {n}">+</button></div>
            </div>''' for i, (k, n, _, d) in enumerate(FLAVORS))

cot = head('Cotizar Pizzas para tu Evento — Roble Pizzas',
           'Cotiza pizzas para tu evento en línea: elige modalidad, cantidad y sabores, ve el precio referencial al instante y envíalo por WhatsApp.',
           'cotizar.html', [crumb_schema('Cotizar', 'cotizar.html')]) + nav() + f'''
  <header class="q-header">
    <div class="container fade-up">
      <span class="eyebrow">Cotizador</span>
      <h1>Cotiza tus pizzas</h1>
      <p>Elige modalidad, cantidad y sabores. Ves el precio referencial al instante y nos lo envías por WhatsApp.</p>
    </div>
  </header>

  <section class="section" style="padding-top:16px">
    <div class="container q-layout">
      <form id="q-form" novalidate onsubmit="return false">

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">1</div><h2>¿Cómo quieres tus pizzas?</h2></div>
          <div class="q-modes">
            <label class="q-mode"><input type="radio" name="modalidad" value="servicio" checked>
              <div class="q-mode__box"><div class="q-mode__title">Con horno y pizzero</div><div class="q-mode__price">{clp(P_SERV)} / pizza · mín. {MIN_SERV}</div><div class="q-mode__desc">Llevamos un horno industrial y una persona que hornea y sirve en tu evento.</div></div></label>
            <label class="q-mode"><input type="radio" name="modalidad" value="selladas">
              <div class="q-mode__box"><div class="q-mode__title">Pizzas selladas</div><div class="q-mode__price">{clp(P_SELL)} / pizza · mín. {MIN_SELL}</div><div class="q-mode__desc">Congeladas y selladas. Las horneas tú en 7 minutos en cualquier horno.</div></div></label>
          </div>
          <label class="q-check" id="horno-wrap" hidden><input type="checkbox" id="horno"><div><strong>Necesito que me faciliten horno(s)</strong><span>Lo cotizamos aparte en la llamada, según cantidad y fechas.</span></div></label>
        </div>

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">2</div><h2>Tu evento</h2></div>
          <div class="q-grid">
            <div class="field full"><label for="nombre">Nombre *</label><input id="nombre" autocomplete="name" placeholder="Ej: María González"></div>
            <div class="field"><label for="telefono">Teléfono *</label><input id="telefono" type="tel" autocomplete="tel" placeholder="+56 9 XXXX XXXX"></div>
            <div class="field"><label for="tipo">Tipo de evento</label>
              <select id="tipo"><option value="">Selecciona…</option><option>Cumpleaños</option><option>Cumpleaños infantil</option><option>Matrimonio</option><option>Evento corporativo</option><option>Colegio / centro de padres</option><option>Evento masivo / feria</option><option>Graduación</option><option>Fiesta familiar</option><option>Otro</option></select></div>
            <div class="field"><label for="fecha">Fecha del evento</label><input id="fecha" type="date"></div>
            <div class="field"><label for="invitados">Número de invitados *</label><input id="invitados" type="number" min="1" inputmode="numeric" placeholder="Ej: 60"></div>
            <div class="field full"><span class="label">¿Cómo se servirán las pizzas?</span>
              <div class="seg">
                <label><input type="radio" name="consumo" value="picoteo" checked><span>Cóctel / picoteo</span></label>
                <label><input type="radio" name="consumo" value="principal"><span>Comida principal</span></label>
                <label><input type="radio" name="consumo" value="infantil"><span>Cumpleaños infantil</span></label>
              </div></div>
            <div class="field"><label for="comuna">Comuna *</label><input id="comuna" autocomplete="address-level2" placeholder="Ej: Ñuñoa"></div>
            <div class="field"><label for="direccion">Dirección del evento</label><input id="direccion" autocomplete="street-address" placeholder="Calle y número (opcional)"></div>
          </div>
        </div>

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">3</div><h2>Cantidad de pizzas</h2></div>
          <div class="q-qty">
            <div class="stepper" id="qty-stepper"><button type="button" data-d="-1" aria-label="Una pizza menos">−</button><input type="number" id="qty" inputmode="numeric" aria-label="Cantidad total de pizzas"><button type="button" data-d="1" aria-label="Una pizza más">+</button></div>
            <div class="q-reco" id="reco">Ingresa tus invitados y te recomendamos una cantidad. Cada pizza de 14×34 cm rinde ≈6 porciones.</div>
          </div>
          <div class="q-warning" id="qty-warn"></div>
        </div>

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">4</div><h2>Sabores</h2></div>
          <div class="q-flavor-status" id="flv-status"></div>
          <div id="flv-list">{flv_rows}
          </div>
          <label class="q-check"><input type="checkbox" id="flv-skip"><div><strong>Prefiero que me recomienden los sabores</strong><span>Lo vemos juntos en la llamada.</span></div></label>
        </div>

        <div class="q-card">
          <div class="q-step"><div class="q-step__n">5</div><h2>Para la llamada</h2></div>
          <div class="q-grid">
            <div class="field"><label for="horario">¿Cuándo prefieres que te llamemos?</label>
              <select id="horario"><option>Cualquier horario</option><option>Mañana (9:00 – 13:00)</option><option>Tarde (14:00 – 18:00)</option><option>Después de las 18:00</option></select></div>
            <div class="field full"><label for="comentarios">Comentarios</label><textarea id="comentarios" placeholder="Horario del evento, restricciones alimentarias, si el lugar tiene horno, estacionamiento…"></textarea></div>
          </div>
        </div>
      </form>

      <aside class="q-sticky" id="resumen">
        <div class="q-summary">
          <h3>Tu cotización</h3>
          <div class="q-summary__sub">Se actualiza en tiempo real</div>
          <div class="q-row"><span>Modalidad</span><span id="r-mod">—</span></div>
          <div class="q-row"><span>Evento</span><span id="r-evento">—</span></div>
          <div class="q-row"><span>Fecha</span><span id="r-fecha">—</span></div>
          <div class="q-row"><span>Comuna</span><span id="r-comuna">—</span></div>
          <div class="q-row"><span>Invitados</span><span id="r-inv">—</span></div>
          <div class="q-row"><span>Pizzas</span><span id="r-qty" class="accent">—</span></div>
          <div class="q-row"><span>Precio por pizza</span><span id="r-precio">—</span></div>
          <div class="q-row" id="r-horno-row" hidden><span>Horno</span><span>A cotizar en la llamada</span></div>
          <div class="q-total"><div class="q-total__label">Total referencial</div><div class="q-total__value" id="r-total">$—</div><div class="q-total__sub" id="r-total-sub">—</div></div>
          <div class="q-pay"><div><small>Anticipo 40%</small><strong id="r-ant">$—</strong></div><div><small>Saldo 60%</small><strong id="r-saldo">$—</strong></div></div>
          <p class="q-disclaimer"><strong>Precio referencial.</strong> Al recibir tu cotización agendamos una llamada para conocer los detalles de tu evento y darte recomendaciones. El total puede variar según comuna y requerimientos especiales.</p>
          <button type="button" class="btn btn-wsp" id="send">{WSP_SVG} Enviar por WhatsApp</button>
        </div>
      </aside>
    </div>
  </section>

  <div class="q-mobilebar" aria-hidden="true"><div><small>Total referencial</small><strong id="m-total">$—</strong></div><a href="#resumen" class="btn btn-primary">Ver y enviar</a></div>
''' + footer('\n  <script src="cotizar.js"></script>').replace('<body>', '<body>')
cot = cot.replace('\n<body>\n', '\n<body class="has-mobilebar">\n', 1)
write('cotizar.html', cot)

# ───────────────────────── sitemap / robots / manifest ─────────────────────────
pages = [('', '1.0'), ('cotizar.html', '0.9')] + [(h, '0.8') for h, _, _ in LANDINGS] + [('nosotros.html', '0.5'), ('archivo.html', '0.4')]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{SITE}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n' for p, pr in pages) + '</urlset>\n'
write('sitemap.xml', sm)
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
write('site.webmanifest', json.dumps({"name": "Roble Pizzas", "short_name": "Roble Pizzas", "icons": [{"src": "logo-roble-pizzas.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#F7F2EA", "background_color": "#F7F2EA", "display": "standalone", "start_url": "/"}, ensure_ascii=False, indent=2))
