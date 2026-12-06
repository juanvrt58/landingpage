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

# Landings por intención de búsqueda. Algunas reutilizan direcciones del sitio anterior
# (pizza-party-santiago, pizza-para-matrimonios…) para conservar su historial en Google.
EXTRA = [
    ('pizza-para-matrimonios.html', 'Matrimonios', 'Trasnoche con horno y pizzero, porciones calientes en plena fiesta.'),
    ('pizzas-para-trasnoche.html', 'Trasnoche', 'Fiestas de 18, Año Nuevo y celebraciones que siguen hasta tarde.'),
    ('pizza-para-graduaciones.html', 'Graduaciones y licenciaturas', 'Licenciaturas, fiestas de egreso y cierres de año de curso.'),
    ('pizza-para-fiestas.html', 'Fiestas en casa', 'Fiestas de 18, despedidas y celebraciones en casa, sin cocinar.'),
    ('pizza-para-celebraciones.html', 'Celebraciones familiares', 'Bautizos, primeras comuniones, baby shower y aniversarios.'),
    ('pizzas-para-colegios.html', 'Colegios', 'Kermesses, aniversarios, día del alumno y actividades de curso.'),
    ('pizzada-solidaria.html', 'Pizzada solidaria', 'Reúne fondos para giras, beneficios y campeonatos vendiendo pizza.'),
    ('pizzas-fiesta-fin-de-ano.html', 'Fiesta de fin de año', 'Para empresas, condominios, clubes y cursos en diciembre.'),
    ('catering-para-eventos-santiago.html', 'Catering de pizzas', 'Una alternativa simple al catering tradicional, con precio por pizza.'),
    ('pizza-party-santiago.html', 'Pizza party', 'Horno, pizzero y pizzas saliendo cada 7 minutos en tu evento.'),
    ('pizza-party-precios.html', 'Precios', 'Cuánto cuestan las pizzas para un evento, con tablas por invitados.'),
    ('cuantas-pizzas-por-persona.html', 'Cuántas pizzas por persona', 'Calculadora y tabla para no quedarte corto ni comprar de más.'),
    ('como-organizar-comida-evento-50-personas.html', 'Evento de 50 personas', 'Cuántas pizzas pedir y cuánto cuesta para 50 invitados.'),
    ('pizzas-para-100-personas.html', 'Evento de 100 personas', 'Cantidades, sabores y precios para 100 invitados.'),
]
ALLD = {h: (h, t, d) for h, t, d in LANDINGS + EXTRA}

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
      <div class="footer__more"><h4>Pizzas para…</h4><ul>{''.join(f'<li><a href="{h}">{t}</a></li>' for h, t, _ in EXTRA)}</ul></div>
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

def uses(exclude='', alt=False, title='Pizzas para cada tipo de evento', items=None):
    pool = [x for x in ([ALLD[i] for i in items] if items else LANDINGS) if x[0] != exclude]
    cards = ''.join(f'<a class="use fade-up" href="{h}"><h3>{t}</h3><p>{d}</p></a>' for h, t, d in pool)
    if len(pool) % 3:
        cards += '<a class="use use--cta fade-up" href="cotizar.html"><h3>¿No sabes cuál elegir?</h3><p>Cotiza y en la llamada te recomendamos la mejor opción.</p></a>'
    return f'''
  <section class="section{' section--alt' if alt else ''}">
    <div class="container">
      <div class="section-head text-center fade-up"><span class="eyebrow">Según tu evento</span><h2>{title}</h2></div>
      <div class="uses">{cards}</div>
    </div>
  </section>
'''

def qs(modalidad='', tipo='', consumo=''):
    q = '&'.join(x for x in [f'modalidad={modalidad}' if modalidad else '', f'tipo={tipo}' if tipo else '', f'consumo={consumo}' if consumo else ''] if x)
    return '?' + q if q else ''

def cta(title='¿Cuántas pizzas necesita tu evento?', text='Cotiza en 2 minutos, ve el precio al instante y te llamamos para afinar los detalles.', modalidad='', tipo='', consumo=''):
    q = qs(modalidad, tipo, consumo)
    return f'''
  <section class="cta-band">
    <div class="container fade-up">
      <h2>{title}</h2>
      <p>{text}</p>
      <div class="cta-band__btns">
        <a href="cotizar.html{q}" class="btn btn-primary">Cotizar ahora →</a>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener" class="btn btn-light">Escribir por WhatsApp</a>
      </div>
    </div>
  </section>
'''

def npz(guests, porc):
    """Pizzas recomendadas: invitados × porciones por persona / 6 porciones por pizza."""
    return -(-guests * porc // 6)

def ref_table(guests=(50, 100, 200, 300, 500, 1000), porc=3, caption='cóctel / picoteo (3 porciones por persona)'):
    rows = ''
    for g in guests:
        p = npz(g, porc)
        rows += f'<tr><td>{g:,} personas'.replace(',', '.') + f'</td><td>{p:,}'.replace(',', '.') + f'</td><td>{clp(max(p, MIN_SERV) * P_SERV)}</td><td>{clp(max(p, MIN_SELL) * P_SELL)}</td></tr>'
    return f'''<div class="table-wrap fade-up"><table class="ref-table">
          <thead><tr><th>Invitados</th><th>Pizzas</th><th>Con horno y pizzero</th><th>Selladas</th></tr></thead>
          <tbody>{rows}</tbody></table></div>
        <p class="table-note">Referencia para {caption}. Precios referenciales; la cantidad final la ajustamos contigo en la llamada.</p>'''

def hero_landing(name, eyebrow, h1, lead, image, alt, modalidad='', tipo='', consumo='', facts=()):
    q = qs(modalidad, tipo, consumo)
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
          <a href="cotizar.html{q}" class="btn btn-primary">Cotizar ahora →</a>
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
LMAP = {h: '/' + h[:-5] + '/' for h, _, _ in LANDINGS + EXTRA}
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

def landing(path, crumb, title, desc, hero, sections, faqs, svc_name, svc_desc, cta_kw=None, related=None):
    schemas = [service_schema(svc_name, svc_desc, path), faq_schema(faqs), crumb_schema(crumb, path)]
    if cta_kw is None:
        cta_kw = {k: hero[k] for k in ('modalidad', 'tipo', 'consumo') if hero.get(k)}
    page = head(title, desc, path, schemas) + nav() + hero_landing(crumb, **hero) + ''.join(sections) + faq(faqs, alt=True) + uses(exclude=path, title='Otras opciones que te pueden servir', items=related) + cta(**cta_kw) + footer()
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
      <div class="section-head text-center fade-up"><span class="eyebrow">Referencia</span><h2>¿Cuántas pizzas para un evento masivo?</h2><p>Valores aproximados para un formato cóctel (3 porciones por persona). Para comida principal, calcula unas 4 porciones por persona.</p></div>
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

# ───────────────────────── LANDINGS POR INTENCIÓN DE BÚSQUEDA ─────────────────────────
# Cada página responde una búsqueda concreta y termina en el cotizador con el tipo de evento
# (y la forma de consumo) ya marcados.

LNK = 'style="color:var(--tomato);font-weight:700"'

def tsell(p): return clp(max(p, MIN_SELL) * P_SELL)
def tserv(p): return clp(max(p, MIN_SERV) * P_SERV)

def tips(eyebrow, title, items, alt=False):
    cards = ''.join(f'<div class="step fade-up"><h3>{t}</h3><p>{d}</p></div>' for t, d in items)
    return f'''
  <section class="section{' section--alt' if alt else ''}">
    <div class="container">
      <div class="section-head text-center fade-up"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2></div>
      <div class="steps steps--plain">{cards}</div>
    </div>
  </section>
'''

def table_section(eyebrow, title, sub, inner, alt=False):
    return f'''
  <section class="section{' section--alt' if alt else ''}">
    <div class="container" style="max-width:960px">
      <div class="section-head text-center fade-up"><span class="eyebrow">{eyebrow}</span><h2>{title}</h2><p>{sub}</p></div>
      {inner}
    </div>
  </section>
'''

def simple_table(head_cols, rows, note):
    th = ''.join(f'<th>{c}</th>' for c in head_cols)
    tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'''<div class="table-wrap fade-up"><table class="ref-table">
          <thead><tr>{th}</tr></thead>
          <tbody>{tr}</tbody></table></div>
        <p class="table-note">{note}</p>'''

def scenario_table(g):
    rows = [(f'{n} ({porc} porc.)', npz(g, porc), tsell(npz(g, porc)), tserv(npz(g, porc)))
            for n, porc in (('Cóctel', 3), ('Principal', 4))]
    return simple_table(('Formato', 'Pizzas', 'Selladas', 'Con pizzero'), rows,
                        f'Cóctel: 3 porciones por persona. Comida principal: 4. Precios referenciales en CLP; mínimo {MIN_SELL} pizzas selladas o {MIN_SERV} con horno y pizzero.')

def mix_list(mix):
    return '<ul class="checklist">' + ''.join(f'<li><strong>{n} {s}</strong>{" · " + why if why else ""}</li>' for n, s, why in mix) + '</ul>'

# 8. Matrimonios (dirección del sitio anterior)
p150 = npz(150, 3)
landing('pizza-para-matrimonios.html', 'Matrimonios',
    'Pizzas para Matrimonios | Trasnoche con horno y pizzero — Roble Pizzas',
    f'Pizzas para el trasnoche de tu matrimonio en Santiago: llevamos un horno industrial y una persona que hornea y entrega porciones calientes. {clp(P_SERV)} por pizza, mín. {MIN_SERV}. Cotiza en línea.',
    dict(eyebrow='Matrimonios', h1='Pizzas para el <em>trasnoche</em> de tu matrimonio',
         lead='Cuando ya pasó la cena y la pista está llena, llegan las pizzas. Llevamos un horno clásico industrial y una persona que hornea, corta y entrega porciones calientes mientras tus invitados siguen bailando.',
         image='invitados-evento.webp', alt='Invitados de una celebración tomando porciones de pizza durante el trasnoche',
         modalidad='servicio', tipo='Matrimonio', consumo='picoteo', facts=('Trasnoche', 'Horno y pizzero', 'Se come bailando')),
    [text_section('El mejor trasnoche', 'Por qué la pizza funciona en un matrimonio', '''
          <p>A esa hora nadie quiere volver a sentarse. La pizza rectangular se corta en porciones parejas, se toma con la mano y se come de pie, sin platos ni cubiertos: la fiesta no se detiene.</p>
          <ul class="checklist"><li><strong>Calientes de verdad:</strong> el horno está en el lugar y cada tanda sale en unos 7 minutos.</li><li><strong>Sin trabajo para los novios:</strong> una persona de nuestro equipo hornea, corta y entrega.</li><li><strong>Para todos:</strong> 6 sabores, incluida una vegetariana.</li><li><strong>Coordinado con tu centro de eventos:</strong> en la llamada vemos espacio, acceso y horario del servicio.</li></ul>''',
          image='manos-pizzas-ancho.webp', alt='Manos tomando porciones de pizza en una fiesta', alt_bg=True),
     table_section('Referencia', '¿Cuántas pizzas para el trasnoche?', 'Calculado con 3 porciones por invitado. Si la cena fue abundante puede bastar con menos: lo ajustamos en la llamada.',
                   ref_table((80, 100, 150, 200, 250, 300), 3, 'un trasnoche con 3 porciones por invitado')),
     plans(alt=True, tipo='Matrimonio'), flavors(), steps(alt=True)],
    [('¿Cuántas pizzas necesito para el trasnoche de un matrimonio de 150 personas?', f'Como referencia, unas {p150} pizzas (3 porciones por invitado). Con horno y pizzero serían aprox. {tserv(p150)}. Si la cena fue abundante puede bastar con menos; lo vemos en la llamada.'),
     ('¿El centro de eventos tiene que tener horno?', 'No. En la modalidad con horno y pizzero llevamos un horno clásico industrial. Antes del evento revisamos con el centro de eventos el espacio y el acceso.'),
     ('¿Se puede contratar aunque ya tenga banquetero?', 'Sí. Las pizzas se suman como trasnoche a la comida de tu banquetero; coordinamos el horario para no interferir con su servicio.'),
     ('¿A qué hora se sirven las pizzas?', 'A la hora que tú definas. Lo habitual es después de la cena, cuando la fiesta está en su punto; en la llamada acordamos la hora de llegada y de inicio.'),
     ('¿El precio es final?', FAQ_HOME[4][1])],
    'Pizzas para matrimonios', 'Trasnoche de pizzas para matrimonios en Santiago, con horno industrial y una persona que hornea en el lugar.',
    dict(modalidad='servicio', tipo='Matrimonio', consumo='picoteo', title='Cotiza el trasnoche de tu matrimonio', text='Indica invitados y fecha. Ves el total referencial al instante y lo afinamos en una llamada.'),
    related=['pizzas-para-trasnoche.html', 'pizza-party-santiago.html', 'pizzas-con-horno-para-eventos.html', 'pizza-para-celebraciones.html', 'pizza-party-precios.html'])

# 9. Trasnoche
p100 = npz(100, 3)
landing('pizzas-para-trasnoche.html', 'Trasnoche',
    'Pizzas para Trasnoche en Santiago | Fiestas, 18 y Año Nuevo — Roble Pizzas',
    f'Pizzas para el trasnoche de tu fiesta: con horno y pizzero ({clp(P_SERV)} c/u) o selladas para hornear en 7 minutos ({clp(P_SELL)} c/u). Fiestas de 18, Año Nuevo y matrimonios. Santiago y RM.',
    dict(eyebrow='Trasnoche', h1='Pizzas para el <em>trasnoche</em>, calientes cuando más se necesitan',
         lead='Fiestas de 18, Año Nuevo, matrimonios y celebraciones que se alargan. Pizzas que salen del horno en 7 minutos para recargar energía sin cortar la fiesta.',
         image='porciones-coctel.webp', alt='Porciones de pizza listas para servir en el trasnoche de una fiesta',
         consumo='picoteo', facts=('Listas en 7 minutos', 'Con o sin pizzero', f'Desde {MIN_SELL} pizzas')),
    [text_section('Dos formas', '¿Hay horno en el lugar?', f'''
          <p><strong>Si hay horno</strong> (en tu casa, la parcela o el salón), las <a href="pizzas-congeladas-para-eventos.html" {LNK}>pizzas selladas</a> son lo más simple: las mantienes congeladas y, cuando llega el momento, horneas tandas de 7 minutos.</p>
          <p><strong>Si no hay horno o no quieres estar pendiente</strong>, elige <a href="pizzas-con-horno-para-eventos.html" {LNK}>con horno y pizzero</a>: llevamos un horno clásico industrial y una persona que hornea y entrega.</p>''',
          image='pizza-pollo-bbq-pepperoni-manos.webp', alt='Pizzas de pollo BBQ y pepperoni recién horneadas', alt_bg=True),
     tips('Consejos', 'Para que el trasnoche salga perfecto', [
         ('Calcula 3 porciones por persona', 'Es una buena referencia para un trasnoche: con una pizza de 6 porciones comen unas dos personas.'),
         ('Hornea en tandas', 'Mejor que salgan pizzas cada pocos minutos que todas de una vez: siempre hay algo caliente en la mesa.'),
         ('Sabores que gustan a todos', 'Pepperoni, Queso y Pollo BBQ son apuesta segura. Suma una Vegetariana para quien no come carne.'),
         ('Reserva con tiempo', 'Pide con al menos 4 días de anticipación. En diciembre y fiestas de fin de año, mientras antes mejor.')]),
     table_section('Referencia', '¿Cuántas pizzas para el trasnoche?', 'Calculado con 3 porciones por persona.', ref_table((30, 50, 80, 100, 150, 200), 3, 'un trasnoche con 3 porciones por persona'), alt=True),
     plans(), flavors(alt=True)],
    [('¿Cuántas pizzas necesito para el trasnoche de 100 personas?', f'Unas {p100} pizzas, con 3 porciones por persona. Selladas serían aprox. {tsell(p100)} y con horno y pizzero aprox. {tserv(p100)} (precios referenciales).'),
     ('¿Sirven para Año Nuevo?', 'Sí. Para fechas como Año Nuevo te recomendamos cotizar con varios días de anticipación, porque son fechas de mucha demanda.'),
     ('¿Puedo hornearlas en el horno de mi casa?', 'Sí. Las pizzas selladas se hornean en cualquier tipo de horno en unos 7 minutos.'),
     ('¿Cuál es el pedido mínimo?', f'{MIN_SELL} pizzas selladas o {MIN_SERV} con horno y pizzero. {MIN_SELL} pizzas son ≈{MIN_SELL * 6} porciones: alcanzan para el trasnoche de unas {MIN_SELL * 2} personas.')],
    'Pizzas para trasnoche', 'Pizzas para el trasnoche de fiestas, matrimonios y Año Nuevo en Santiago, con o sin horno y pizzero.',
    related=['pizza-para-matrimonios.html', 'pizza-para-fiestas.html', 'pizzas-fiesta-fin-de-ano.html', 'pizzas-congeladas-para-eventos.html', 'pizza-party-santiago.html'])

# 10. Graduaciones (dirección del sitio anterior)
p120 = npz(120, 3)
landing('pizza-para-graduaciones.html', 'Graduaciones y licenciaturas',
    'Pizzas para Graduaciones y Licenciaturas en Santiago | Roble Pizzas',
    f'Pizzas para licenciaturas, graduaciones y fiestas de egreso: precio por pizza, fácil de dividir entre apoderados. Con horno y pizzero o selladas desde {clp(P_SELL)}. Cotiza en línea.',
    dict(eyebrow='Graduaciones', h1='Pizzas para <em>graduaciones y licenciaturas</em>',
         lead='Licenciaturas de cuarto medio, graduaciones universitarias, fiestas de egreso y cierres de año de curso. Una comida que les gusta a alumnos y familias, con un precio por pizza fácil de dividir.',
         image='mesa-evento-pizzas.webp', alt='Mesa con tabla de pizzas lista para una celebración de graduación',
         tipo='Graduación', consumo='picoteo', facts=('Alumnos y familias', 'Precio por pizza', 'Santiago y RM')),
    [text_section('Para el curso', 'Fácil de organizar entre apoderados', f'''
          <p>La comida de una licenciatura suele quedar en manos de una directiva de apoderados. Con un precio por pizza el cálculo es simple: invitados, porciones y total.</p>
          <p><strong>Ejemplo:</strong> un curso de 40 alumnos con sus familias, unas 120 personas en formato cóctel, necesita cerca de {p120} pizzas. Con pizzas selladas son aprox. {tsell(p120)}, unos {clp(round(max(p120, MIN_SELL) * P_SELL / 120))} por persona.</p>
          <ul class="checklist"><li><strong>Total claro desde la cotización</strong>, para presentarlo a la directiva.</li><li><strong>Se come de pie</strong>, ideal para el patio del colegio o un salón.</li><li><strong>Hornos si los necesitas:</strong> te los facilitamos o llevamos horno y pizzero.</li></ul>''',
          image='hero-manos-pizzas.webp', alt='Varias personas tomando porciones de pizza de una tabla', alt_bg=True),
     calc(), plans(alt=True, tipo='Graduación'), flavors(), steps(alt=True)],
    [('¿Cuántas pizzas necesito para una licenciatura?', f'Depende de cuántas personas asistan. En formato cóctel calcula 3 porciones por persona (media pizza): para 120 personas serían unas {p120} pizzas.'),
     ('¿Pueden llevar las pizzas al colegio o a la universidad?', 'Sí, trabajamos en Santiago y la Región Metropolitana. Coordinamos el acceso y el horario en la llamada.'),
     ('¿Hay opción vegetariana?', 'Sí, la pizza Vegetariana lleva tomate deshidratado, alcachofa, champiñón y aceitunas. Puedes combinarla con los demás sabores.'),
     ('¿Cómo se reserva?', FAQ_HOME[5][1])],
    'Pizzas para graduaciones', 'Pizzas para licenciaturas, graduaciones y fiestas de egreso en Santiago.',
    related=['pizzas-para-colegios.html', 'pizzada-solidaria.html', 'pizza-para-fiestas.html', 'cuantas-pizzas-por-persona.html', 'pizzas-para-100-personas.html'])

# 11. Fiestas en casa (dirección del sitio anterior)
landing('pizza-para-fiestas.html', 'Fiestas en casa',
    'Pizzas para Fiestas en Casa en Santiago | Sin cocinar — Roble Pizzas',
    f'Pizzas para fiestas en casa, fiestas de 18 y despedidas: selladas para hornear en 7 minutos en tu horno ({clp(P_SELL)} c/u, mín. {MIN_SELL}) o con horno y pizzero. Cotiza en línea.',
    dict(eyebrow='Fiestas', h1='Pizzas para tu fiesta, <em>sin pasar la noche cocinando</em>',
         lead='Fiestas de 18, despedidas de soltero o soltera, cumpleaños en casa y juntas con amigos. Tú pones la música; las pizzas salen de tu horno en 7 minutos.',
         image='pizza-pepperoni-pollo-bbq-ancho.webp', alt='Pizzas rectangulares de pepperoni y pollo BBQ para una fiesta',
         modalidad='selladas', consumo='picoteo', facts=('Se hornean en tu horno', 'Listas en 7 minutos', f'Desde {MIN_SELL} pizzas')),
    [text_section('En casa', 'Así de simple es una fiesta con pizzas selladas', f'''
          <ul class="checklist"><li><strong>Las recibes congeladas y selladas</strong> y las guardas en el congelador.</li><li><strong>Precalienta tu horno</strong>: sirve cualquier tipo de horno.</li><li><strong>Hornea tandas de unos 7 minutos</strong> a medida que llegan los invitados.</li><li><strong>Corta cada pizza en ≈6 porciones</strong> y a la mesa.</li></ul>
          <p>¿No quieres estar en la cocina? Elige <a href="pizzas-con-horno-para-eventos.html" {LNK}>con horno y pizzero</a> y una persona de nuestro equipo hornea por ti.</p>''',
          image='pizza-pepperoni-pollo-bbq.webp', alt='Pizza de pepperoni y de pollo BBQ sobre papel a cuadros', alt_bg=True),
     table_section('Referencia', '¿Cuántas pizzas para tu fiesta?', 'Calculado con 3 porciones por persona, formato picoteo.', ref_table((30, 50, 80, 100, 150), 3, 'una fiesta con 3 porciones por persona')),
     plans(lead='selladas', alt=True), flavors()],
    [('¿Para cuántas personas alcanza el pedido mínimo?', f'{MIN_SELL} pizzas son ≈{MIN_SELL * 6} porciones: alcanzan para unas {MIN_SELL * 6 // 3} personas en formato picoteo o unas {MIN_SELL * 6 // 4} si la pizza es la comida principal.'),
     ('¿Sirve el horno de mi casa?', 'Sí. Se hornean en cualquier tipo de horno en unos 7 minutos.'),
     ('¿Qué hago con las que no alcance a hornear?', 'Mantenlas congeladas hasta usarlas. Su formato plano ocupa poco espacio en el congelador.'),
     ('¿Con cuánta anticipación pido?', 'Con al menos 4 días de anticipación.')],
    'Pizzas para fiestas', 'Pizzas selladas para fiestas en casa en Santiago, listas en 7 minutos en cualquier horno.',
    related=['pizzas-para-trasnoche.html', 'pizzas-para-cumpleanos.html', 'pizzas-congeladas-para-eventos.html', 'como-organizar-comida-evento-50-personas.html', 'cuantas-pizzas-por-persona.html'])

# 12. Celebraciones familiares (dirección del sitio anterior)
landing('pizza-para-celebraciones.html', 'Celebraciones familiares',
    'Pizzas para Bautizos, Comuniones y Baby Shower | Roble Pizzas',
    'Pizzas para celebraciones familiares en Santiago: bautizos, primeras comuniones, baby shower y aniversarios. Sabores para niños y adultos, precio por pizza. Cotiza en línea.',
    dict(eyebrow='Celebraciones familiares', h1='Pizzas para <em>celebraciones familiares</em>',
         lead='Bautizos, primeras comuniones, baby shower, aniversarios y reuniones familiares. Una comida que gusta a abuelos, tíos y niños por igual, sin que tengas que cocinar para todos.',
         image='tabla-capresse-mechada-ancho.webp', alt='Tabla con porciones de pizza Capresse y Mechada para una celebración familiar',
         tipo='Fiesta familiar', consumo='picoteo', facts=('Para niños y adultos', '6 sabores', 'Santiago y RM')),
    [text_section('Para toda la familia', 'Una mezcla de sabores que deja contentos a todos', '''
          <p>En una celebración familiar hay de todo: niños que solo comen queso, adultos que quieren algo distinto y alguien que no come carne. Por eso recomendamos mezclar:</p>
          <ul class="checklist"><li><strong>Para los niños:</strong> Queso y Pepperoni.</li><li><strong>Para los adultos:</strong> Mechada, Capresse y Pollo BBQ.</li><li><strong>Sin carne:</strong> la Vegetariana, con tomate deshidratado, alcachofa, champiñón y aceitunas.</li></ul>
          <p>Si no sabes cómo repartir, marca “Prefiero que me recomienden los sabores” en el cotizador y lo vemos en la llamada.</p>''',
          image='porciones-coctel.webp', alt='Porciones de pizza de distintos sabores listas para servir', alt_bg=True),
     tips('Ocasiones', '¿Qué estás celebrando?', [
         ('Bautizos', 'Para la recepción después de la ceremonia, en casa o en un salón.'),
         ('Primeras comuniones', 'Almuerzo u once con la familia y los amigos del festejado.'),
         ('Baby shower', 'Porciones fáciles de comer mientras se abren los regalos.'),
         ('Aniversarios', 'Bodas de plata, de oro o reuniones grandes de la familia.')]),
     calc(alt=True), plans(tipo='Fiesta familiar'), flavors(alt=True)],
    [('¿Cuántas pizzas necesito para un bautizo de 60 personas?', f'Como referencia, unas {npz(60, 3)} pizzas en formato cóctel (3 porciones por persona) o {npz(60, 4)} si la pizza es la comida principal. Con pizzas selladas serían aprox. {tsell(npz(60, 3))} y {tsell(npz(60, 4))}, respectivamente.'),
     ('¿Pueden llevar las pizzas a una parroquia o un salón?', 'Sí, en Santiago y la Región Metropolitana. Con la modalidad con horno y pizzero llevamos un horno clásico industrial; revisamos el espacio en la llamada.'),
     ('¿Qué sabores recomiendan si hay muchos niños?', 'Más Queso y Pepperoni para los niños, y Mechada, Capresse o Pollo BBQ para los adultos.'),
     ('¿El precio es final?', FAQ_HOME[4][1])],
    'Pizzas para celebraciones familiares', 'Pizzas para bautizos, primeras comuniones, baby shower y aniversarios en Santiago.',
    related=['pizzas-para-cumpleanos.html', 'pizza-para-fiestas.html', 'como-organizar-comida-evento-50-personas.html', 'pizzas-congeladas-para-eventos.html', 'pizza-party-santiago.html'])

# 13. Colegios
landing('pizzas-para-colegios.html', 'Colegios',
    'Pizzas para Colegios y Centros de Padres en Santiago | Roble Pizzas',
    f'Pizzas para colegios: kermesses, aniversarios, día del alumno y actividades de curso. Desde {MIN_SELL} pizzas a {clp(P_SELL)} c/u, con hornos o pizzero si los necesitas. Cotiza en línea.',
    dict(eyebrow='Colegios', h1='Pizzas para <em>colegios</em> y centros de padres',
         lead='Kermesses, aniversarios del colegio, día del alumno, convivencias y actividades deportivas. Pizzas por cantidad para un curso, un nivel o el colegio completo.',
         image='manos-pizzas-ancho.webp', alt='Manos tomando porciones de pizza en una actividad',
         tipo='Colegio / centro de padres', consumo='infantil', facts=('Un curso o el colegio completo', 'Sabor queso para niños', 'Hornos si los necesitas')),
    [text_section('Para el colegio', 'Pensado para actividades con muchos niños', f'''
          <ul class="checklist"><li><strong>Porciones parejas:</strong> cada pizza se corta en ≈6 porciones iguales, sin peleas por el pedazo más grande.</li><li><strong>Sabores seguros:</strong> Queso y Pepperoni para los más chicos, y opciones para profesores y apoderados.</li><li><strong>Si el colegio tiene casino o cocina</strong>, las pizzas selladas se hornean ahí en 7 minutos.</li><li><strong>Si no hay horno</strong>, te facilitamos hornos o llevamos horno y pizzero.</li></ul>
          <p>¿Están reuniendo fondos? Mira cómo funciona una <a href="pizzada-solidaria.html" {LNK}>pizzada solidaria</a>.</p>''',
          image='tabla-capresse-mechada.webp', alt='Tabla con muchas porciones de pizza para una actividad escolar', alt_bg=True),
     table_section('Referencia', '¿Cuántas pizzas para una actividad del colegio?', 'Calculado con 3 porciones por alumno (media pizza).',
                   ref_table((40, 100, 200, 400, 600, 1000), 3, 'actividades con niños (3 porciones por persona)')),
     plans(alt=True, tipo='Colegio / centro de padres'), flavors()],
    [('¿Cuántas pizzas necesito para un curso de 40 alumnos?', f'Unas {npz(40, 3)} pizzas (3 porciones por alumno). El pedido mínimo es de {MIN_SELL} pizzas selladas, así que puedes sumar pizzas para profesores y apoderados.'),
     ('¿Pueden ir al colegio en horario de clases?', 'Sí, coordinamos el horario y el acceso con el colegio en la llamada.'),
     ('¿Qué pasa si el colegio no tiene horno?', 'Te podemos facilitar hornos (se cotiza aparte) o puedes elegir la modalidad con horno y pizzero: llevamos un horno clásico industrial y una persona que hornea.'),
     ('¿Pueden atender a todo el colegio?', 'Sí. Para actividades de cientos de alumnos planificamos en la llamada la cantidad de pizzas, hornos y personas necesarias.')],
    'Pizzas para colegios', 'Pizzas por cantidad para colegios y centros de padres en Santiago: kermesses, aniversarios y actividades de curso.',
    related=['pizzada-solidaria.html', 'pizza-para-graduaciones.html', 'pizzas-eventos-masivos.html', 'pizzas-por-mayor.html', 'pizzas-para-cumpleanos.html'])

# 14. Pizzada solidaria
def pizzada_table(n=50):
    rows = []
    for precio in (1500, 2000, 2500):
        venta = precio * 6
        rows.append((clp(precio), clp(venta), clp(venta - P_SELL), clp((venta - P_SELL) * n)))
    return simple_table(('Precio por porción', 'Venta por pizza (6 porciones)', 'Diferencia por pizza', f'Con {n} pizzas'), rows,
                        f'Ejemplo con pizzas selladas a {clp(P_SELL)} (precio referencial). El precio de venta lo defines tú. No incluye otros gastos, como servilletas o el arriendo de hornos.')

landing('pizzada-solidaria.html', 'Pizzada solidaria',
    'Pizzada Solidaria | Pizzas para Reunir Fondos en Santiago — Roble Pizzas',
    f'Organiza una pizzada para reunir fondos: compra pizzas selladas a {clp(P_SELL)} c/u (desde {MIN_SELL}), hornéalas en 7 minutos y véndelas por porción. Para giras de estudio, beneficios y clubes.',
    dict(eyebrow='Pizzada solidaria', h1='Pizzada solidaria: <em>reúne fondos</em> vendiendo pizza',
         lead='Para giras de estudio, beneficios, campeonatos, parroquias y juntas de vecinos. Compras las pizzas selladas por cantidad, las horneas en 7 minutos y las vendes por porción o enteras.',
         image='porciones-coctel.webp', alt='Porciones de pizza listas para vender en una pizzada',
         modalidad='selladas', tipo='Otro', consumo='picoteo', facts=(f'{clp(P_SELL)} por pizza', '6 porciones por pizza', 'Listas en 7 minutos')),
    [text_section('Cómo funciona', 'Una pizzada en 4 pasos', f'''
          <ul class="checklist"><li><strong>Cotiza la cantidad:</strong> desde {MIN_SELL} pizzas selladas a {clp(P_SELL)} cada una.</li><li><strong>Guárdalas congeladas</strong> hasta el día de la venta.</li><li><strong>Hornea en tandas de 7 minutos</strong> en cualquier horno. Si no tienen horno, se los podemos facilitar.</li><li><strong>Vende por porción o pizza entera:</strong> cada pizza se corta en ≈6 porciones parejas.</li></ul>''',
          image='pizza-pollo-bbq-pepperoni-manos.webp', alt='Pizzas recién horneadas para una venta solidaria', alt_bg=True),
     table_section('Haz los números', '¿Cuánto se puede reunir?', 'Un ejemplo con 50 pizzas selladas, para que calcules antes de organizar.', pizzada_table()),
     plans(lead='selladas', alt=True), flavors()],
    [('¿Cuántas pizzas debo comprar para una pizzada?', 'Depende de cuánta gente esperas y de cuántas porciones compra cada persona. Cuéntanos tu actividad en la cotización y en la llamada te recomendamos una cantidad.'),
     ('¿Puedo vender las pizzas enteras?', 'Sí. Tú decides si vendes porciones, pizzas enteras o ambas.'),
     ('¿Qué pasa si no tenemos horno?', 'Te podemos facilitar hornos para el día de la venta; se cotiza aparte.'),
     ('¿Cuál es el pedido mínimo?', f'{MIN_SELL} pizzas selladas, a {clp(P_SELL)} cada una (precio referencial).')],
    'Pizzada solidaria', 'Pizzas selladas por cantidad para pizzadas solidarias, beneficios y actividades para reunir fondos en Santiago.',
    related=['pizzas-para-colegios.html', 'pizzas-por-mayor.html', 'pizzas-congeladas-para-eventos.html', 'pizzas-eventos-masivos.html', 'pizza-para-graduaciones.html'])

# 15. Fiesta de fin de año
landing('pizzas-fiesta-fin-de-ano.html', 'Fiesta de fin de año',
    'Pizzas para Fiestas de Fin de Año | Empresas y Condominios — Roble Pizzas',
    f'Pizzas para la fiesta de fin de año de tu empresa, condominio, club o curso. Con horno y pizzero ({clp(P_SERV)} c/u) o selladas ({clp(P_SELL)} c/u). Reserva con al menos 4 días. Cotiza en línea.',
    dict(eyebrow='Fin de año', h1='Pizzas para la <em>fiesta de fin de año</em>',
         lead='Para la empresa, el condominio, el club deportivo o el curso. Una celebración de diciembre sin cocinar, con un precio por pizza que se presupuesta en minutos.',
         image='mesa-evento-pizzas.webp', alt='Mesa con pizzas lista para una fiesta de fin de año',
         tipo='Evento corporativo', consumo='picoteo', facts=('Diciembre', 'Precio por pizza', 'Santiago y RM')),
    [tips('Para quién', 'Fiestas de fin de año que atendemos', [
         ('Empresas', 'La celebración del equipo en la oficina, el casino o un espacio arrendado.'),
         ('Condominios', 'La fiesta de fin de año en el quincho o el espacio común.'),
         ('Clubes y equipos', 'El cierre de temporada con jugadores, familias y apoderados.'),
         ('Cursos y talleres', 'La última clase del año con todos los compañeros.')]),
     text_section('Diciembre', 'Reserva con tiempo', '''
          <p>Diciembre es el mes con más celebraciones del año. Puedes reservar con al menos 4 días de anticipación, pero si tu fiesta cae un viernes o sábado de diciembre, te recomendamos cotizar lo antes posible.</p>
          <ul class="checklist"><li><strong>Cotiza en 2 minutos</strong> y ve el total referencial al instante.</li><li><strong>Agendamos una llamada</strong> para afinar cantidades y horario.</li><li><strong>Reservas con un anticipo del 40%</strong>; el saldo se paga antes del evento.</li></ul>''',
          image='pizza-pepperoni-pollo-bbq.webp', alt='Pizzas de pepperoni y pollo BBQ para una fiesta de fin de año', alt_bg=True),
     table_section('Referencia', '¿Cuántas pizzas para tu fiesta?', 'Calculado con 3 porciones por persona, formato cóctel.', ref_table((30, 50, 80, 100, 150, 200), 3)),
     plans(alt=True, tipo='Evento corporativo'), flavors()],
    [('¿Cuántas pizzas necesito para una fiesta de fin de año de 80 personas?', f'Unas {npz(80, 3)} pizzas en formato cóctel o {npz(80, 4)} si la pizza es la comida principal.'),
     ('¿Atienden fiestas en el quincho de un condominio?', 'Sí. Con la modalidad con horno y pizzero llevamos un horno clásico industrial; revisamos el espacio y el acceso en la llamada.'),
     ('¿Con cuánta anticipación reservo?', 'Con al menos 4 días. En diciembre conviene cotizar antes, porque hay más eventos.'),
     ('¿El precio es final?', FAQ_HOME[4][1])],
    'Pizzas para fiestas de fin de año', 'Pizzas para fiestas de fin de año de empresas, condominios, clubes y cursos en Santiago.',
    related=['pizzas-eventos-corporativos.html', 'pizzas-para-trasnoche.html', 'pizzas-con-horno-para-eventos.html', 'pizza-party-precios.html', 'pizzas-para-100-personas.html'])

# 16. Catering de pizzas (dirección del sitio anterior)
landing('catering-para-eventos-santiago.html', 'Catering de pizzas',
    'Catering de Pizzas para Eventos en Santiago | Precio por pizza — Roble Pizzas',
    f'Catering de pizzas para eventos en Santiago: pizzas, horno industrial y una persona que hornea por {clp(P_SERV)} c/u, o pizzas selladas por {clp(P_SELL)}. Cotiza en línea y te llamamos.',
    dict(eyebrow='Catering de pizzas', h1='Catering de pizzas para eventos en <em>Santiago</em>',
         lead='Una alternativa simple al catering tradicional: pagas por pizza, eliges los sabores y llevamos el horno y una persona que hornea en tu evento. O te las entregamos selladas para que las hornees tú.',
         image='manos-pizzas-ancho.webp', alt='Invitados sirviéndose pizza en un evento con catering',
         modalidad='servicio', facts=('Precio por pizza', 'Horno y pizzero', 'Santiago y RM')),
    [table_section('Qué incluye', 'Así es nuestro catering de pizzas', 'Dos modalidades, el mismo producto.', simple_table(
         ('', 'Con horno y pizzero', 'Pizzas selladas'),
         [('Precio', f'{clp(P_SERV)} por pizza', f'{clp(P_SELL)} por pizza'),
          ('Mínimo', f'{MIN_SERV} pizzas', f'{MIN_SELL} pizzas'),
          ('Horno', 'Horno clásico industrial incluido', 'El tuyo, o te facilitamos (se cotiza aparte)'),
          ('Quién hornea', 'Una persona de nuestro equipo', 'Tú o tu equipo, en 7 minutos'),
          ('Sabores', '6 para combinar', '6 para combinar')],
         'Precios referenciales en CLP. El total se confirma en una llamada según tu evento.')),
     text_section('Por qué pizzas', 'Ventajas de un catering de pizzas', '''
          <ul class="checklist"><li><strong>Presupuesto simple:</strong> cantidad de pizzas × precio por pizza.</li><li><strong>Se come de pie:</strong> porciones parejas, sin platos ni cubiertos.</li><li><strong>Gusta a casi todos:</strong> 6 sabores, incluida una vegetariana y una de queso para niños.</li><li><strong>Ritmo constante:</strong> cada tanda sale en unos 7 minutos.</li></ul>''',
          image='invitados-evento.webp', alt='Invitados disfrutando pizza en un evento', alt_bg=True),
     plans(), calc(alt=True), steps()],
    [('¿Qué incluye el catering de pizzas?', f'En la modalidad con horno y pizzero: las pizzas, un horno clásico industrial y una persona que hornea, corta y entrega durante el evento, a {clp(P_SERV)} por pizza (mínimo {MIN_SERV}).'),
     ('¿Cuánto cuesta un catering de pizzas para 100 personas?', f'En formato cóctel (3 porciones por persona) son unas {npz(100, 3)} pizzas: aprox. {tserv(npz(100, 3))} con horno y pizzero o {tsell(npz(100, 3))} con pizzas selladas. Precios referenciales.'),
     ('¿Puedo agregar otras cosas además de pizza?', 'Nos especializamos en pizzas. Si necesitas algo más para tu evento, coméntalo en la cotización y lo conversamos en la llamada.'),
     ('¿En qué zonas trabajan?', FAQ_HOME[6][1])],
    'Catering de pizzas para eventos', 'Catering de pizzas en Santiago con horno industrial y una persona que hornea, o pizzas selladas para hornear.',
    related=['pizza-party-santiago.html', 'pizzas-para-eventos.html', 'pizza-party-precios.html', 'pizzas-eventos-corporativos.html', 'pizza-para-matrimonios.html'])

# 17. Pizza party (dirección del sitio anterior)
landing('pizza-party-santiago.html', 'Pizza party',
    'Pizza Party en Santiago | Horno, pizzero y pizzas — Roble Pizzas',
    f'Pizza party para tu evento en Santiago: llevamos un horno industrial y una persona que hornea pizzas cada 7 minutos. {clp(P_SERV)} por pizza, mínimo {MIN_SERV}. Cotiza en línea.',
    dict(eyebrow='Pizza party', h1='Pizza party en Santiago: <em>horno, pizzero y pizzas</em> en tu evento',
         lead='Llegamos con un horno clásico industrial y una persona que hornea, corta y entrega pizzas recién salidas durante tu evento. Tú solo eliges cuántas y de qué sabores.',
         image='pizza-pollo-bbq-pepperoni-manos.webp', alt='Pizzas recién salidas del horno en una pizza party',
         modalidad='servicio', facts=(f'{clp(P_SERV)} por pizza', f'Mínimo {MIN_SERV} pizzas', 'Tandas de 7 minutos')),
    [text_section('El mínimo', '¿Para cuántas personas alcanza una pizza party?', f'''
          <p>El pedido mínimo es de <strong>{MIN_SERV} pizzas</strong>, unas {MIN_SERV * 6} porciones. Alcanza para unas <strong>{MIN_SERV * 6 // 3} personas</strong> en formato cóctel o unas <strong>{MIN_SERV * 6 // 4}</strong> si la pizza es la comida principal.</p>
          <p>Desde ahí sumas las pizzas que necesites. El precio es siempre el mismo por pizza: <strong>{clp(P_SERV)}</strong>, con horno, pizzero y los sabores que elijas.</p>
          <ul class="checklist"><li>Horno clásico industrial en el lugar</li><li>Una persona que hornea, corta y entrega</li><li>Pizzas saliendo cada 7 minutos</li></ul>''',
          image='invitados-evento.webp', alt='Invitados en una pizza party', alt_bg=True),
     table_section('Referencia', 'Precio de una pizza party según invitados', 'Calculado con 3 porciones por persona, formato cóctel.', ref_table((50, 70, 100, 150, 200, 300), 3)),
     plans(alt=True), flavors()],
    [('¿Qué es una pizza party?', 'Es un servicio en que llevamos el horno y una persona que hornea las pizzas en tu evento, para que se sirvan recién salidas durante toda la celebración.'),
     ('¿Cuánto cuesta una pizza party?', f'{clp(P_SERV)} por pizza, con un mínimo de {MIN_SERV} pizzas (desde {clp(MIN_SERV * P_SERV)}). Es un precio referencial; lo confirmamos en la llamada.'),
     ('¿Qué necesito tener en el lugar?', 'Lo revisamos en la llamada: espacio para el horno, acceso y horarios. Nosotros llevamos el horno clásico industrial.'),
     ('¿Qué sabores hay?', 'Pepperoni, Pollo BBQ, Mechada, Capresse, Vegetariana y Queso. Puedes combinarlos como quieras.')],
    'Pizza party', 'Pizza party en Santiago con horno industrial y una persona que hornea en tu evento.',
    related=['pizzas-con-horno-para-eventos.html', 'pizza-party-precios.html', 'catering-para-eventos-santiago.html', 'pizza-para-matrimonios.html', 'pizzas-eventos-corporativos.html'])

# 18. Precios (dirección del sitio anterior)
landing('pizza-party-precios.html', 'Precios',
    'Precio de Pizzas para Eventos | Desde $6.700 por pizza — Roble Pizzas',
    f'¿Cuánto cuestan las pizzas para un evento? {clp(P_SELL)} por pizza sellada (mín. {MIN_SELL}) o {clp(P_SERV)} con horno y pizzero (mín. {MIN_SERV}). Tablas de precios según invitados.',
    dict(eyebrow='Precios', h1='¿Cuánto cuestan las pizzas <em>para un evento</em>?',
         lead=f'Precio por pizza, sin cobro por persona: {clp(P_SELL)} selladas o {clp(P_SERV)} con horno y pizzero. Más abajo tienes tablas con el total según tus invitados.',
         image='tabla-capresse-mechada-ancho.webp', alt='Tabla con porciones de pizza para un evento',
         facts=(f'Selladas {clp(P_SELL)}', f'Con servicio {clp(P_SERV)}', 'Anticipo 40%')),
    [plans(),
     table_section('Cóctel o picoteo', 'Precio según invitados: cóctel', 'Calculado con 3 porciones por persona (media pizza).', ref_table((30, 50, 80, 100, 150, 200, 300), 3), alt=True),
     table_section('Comida principal', 'Precio según invitados: comida principal', 'Calculado con 4 porciones por persona (≈⅔ de pizza).', ref_table((30, 50, 80, 100, 150, 200, 300), 4, 'comida principal (4 porciones por persona)')),
     text_section('Qué puede cambiar', '¿Por qué es un precio referencial?', '''
          <p>El precio por pizza es fijo, pero cada evento es distinto. Por eso, cuando nos envías tu cotización, agendamos una llamada para confirmar el total.</p>
          <ul class="checklist"><li><strong>Comuna del evento:</strong> trabajamos en Santiago y la Región Metropolitana.</li><li><strong>Hornos adicionales</strong> si compras pizzas selladas y no tienes horno (se cotizan aparte).</li><li><strong>Requerimientos especiales</strong> de horario o del lugar.</li></ul>
          <p>Reservas con un anticipo del 40% y pagas el saldo antes del evento.</p>''', alt_bg=True)],
    [('¿Cuál es el pedido mínimo en pesos?', f'Con pizzas selladas, {MIN_SELL} pizzas: {clp(MIN_SELL * P_SELL)}. Con horno y pizzero, {MIN_SERV} pizzas: {clp(MIN_SERV * P_SERV)}. Precios referenciales.'),
     ('¿Cobran por persona?', 'No, cobramos por pizza. Así ajustas la cantidad según tus invitados y sabes exactamente cuánto pagas.'),
     ('¿Cuánto cuestan los hornos si compro pizzas selladas?', 'Se cotizan aparte según la cantidad de hornos y las fechas. Márcalo en el cotizador y lo vemos en la llamada.'),
     ('¿Cómo se paga?', FAQ_HOME[5][1]),
     ('¿El precio es final?', FAQ_HOME[4][1])],
    'Precios de pizzas para eventos', 'Precios por pizza para eventos en Santiago: selladas o con horno y pizzero.',
    related=['cuantas-pizzas-por-persona.html', 'pizza-party-santiago.html', 'pizzas-por-mayor.html', 'como-organizar-comida-evento-50-personas.html', 'pizzas-para-100-personas.html'])

# 19. Cuántas pizzas por persona (dirección del sitio anterior)
dual_rows = [(f'{g} personas', f'{npz(g, 3)} pizzas', f'{npz(g, 4)} pizzas') for g in (10, 20, 30, 40, 50, 60, 80, 100, 150, 200, 300)]
landing('cuantas-pizzas-por-persona.html', 'Cuántas pizzas por persona',
    '¿Cuántas Pizzas por Persona? Calculadora para Eventos — Roble Pizzas',
    'Calcula cuántas pizzas necesitas para tu evento: una pizza rinde 6 porciones y una persona come unas 4 como comida principal o 3 en un cóctel. Tabla de 10 a 300 invitados.',
    dict(eyebrow='Guía de cantidades', h1='¿Cuántas pizzas por persona? <em>Calculadora y tabla</em>',
         lead='Una pizza de 14×34 cm rinde 6 porciones. Una persona come unas 4 porciones cuando la pizza es la comida principal, y unas 3 en un cóctel o un cumpleaños infantil.',
         image='porciones-coctel.webp', alt='Porciones de pizza rectangular cortadas en partes iguales',
         facts=('6 porciones por pizza', '4 por persona (principal)', '3 por persona (cóctel)')),
    [calc(),
     table_section('Tabla rápida', 'Pizzas según número de invitados', 'Cantidades redondeadas hacia arriba.', simple_table(
         ('Invitados', 'Cóctel / picoteo (3 porciones)', 'Comida principal (4 porciones)'), dual_rows,
         f'Referencia general. El pedido mínimo es de {MIN_SELL} pizzas selladas o {MIN_SERV} con horno y pizzero.'), alt=True),
     tips('Ajusta según tu evento', 'Qué hace variar la cantidad', [
         ('Si hay más comida', 'Si la pizza acompaña otros platos, quédate en 3 porciones por persona o menos.'),
         ('La hora', 'A la hora de almuerzo o de cena se come más que a media tarde.'),
         ('Niños y adultos', 'Para niños calcula unas 3 porciones; un adulto con hambre llega a 4.'),
         ('Duración', 'En eventos largos, como un matrimonio con trasnoche, suma una ronda extra.')]),
     plans(alt=True)],
    [('¿Cuántas porciones tiene una pizza?', 'Cada pizza rectangular de 14×34 cm rinde 6 porciones.'),
     ('¿Cuántas pizzas necesito para 20 personas?', f'Unas {npz(20, 4)} pizzas si es la comida principal o {npz(20, 3)} en formato cóctel. Ojo: el pedido mínimo es de {MIN_SELL} pizzas selladas.'),
     ('¿Cuántas pizzas necesito para 50 personas?', f'Unas {npz(50, 4)} pizzas como comida principal o {npz(50, 3)} en formato cóctel.'),
     ('¿Cuántas pizzas necesito para 100 personas?', f'Unas {npz(100, 4)} pizzas como comida principal o {npz(100, 3)} en formato cóctel.'),
     ('¿Y si me sobran?', 'Las pizzas selladas se guardan congeladas hasta que las hornees, así que puedes dejar las que no uses en el congelador.')],
    'Cálculo de pizzas por persona', 'Guía para calcular cuántas pizzas pedir para un evento según invitados y formato.',
    related=['como-organizar-comida-evento-50-personas.html', 'pizzas-para-100-personas.html', 'pizza-party-precios.html', 'pizzas-eventos-masivos.html', 'pizzas-para-cumpleanos.html'])

# 20. Evento de 50 personas (dirección del sitio anterior)
c50, m50 = npz(50, 3), npz(50, 4)
landing('como-organizar-comida-evento-50-personas.html', 'Evento de 50 personas',
    'Comida para un Evento de 50 Personas | Cuántas pizzas y precio — Roble Pizzas',
    f'¿Cómo organizar la comida para 50 personas? Con pizzas: {c50} en formato cóctel o {m50} como comida principal. Selladas desde {tsell(c50)}. Cantidades, sabores y precios.',
    dict(eyebrow='50 invitados', h1='Comida para un evento de 50 personas: <em>cuántas pizzas y cuánto cuesta</em>',
         lead=f'Para 50 invitados necesitas unas {c50} pizzas en formato cóctel o {m50} si la pizza es la comida principal. Aquí tienes los números, una mezcla de sabores sugerida y cómo cotizar.',
         image='mesa-evento-pizzas.webp', alt='Mesa con pizzas para un evento de 50 personas',
         facts=(f'{c50} a {m50} pizzas', f'Desde {tsell(c50)}', f'≈{c50 * 6} a {m50 * 6} porciones')),
    [table_section('Los números', 'Pizzas y precio para 50 personas', 'Las dos modalidades, según cómo se sirvan las pizzas.', scenario_table(50)),
     text_section('Paso a paso', 'Cómo organizar la comida para 50 personas', '''
          <ul class="checklist"><li><strong>Confirma cuántos van.</strong> Un número aproximado basta para cotizar.</li><li><strong>Define el formato:</strong> si la pizza es la comida principal (4 porciones por persona) o un picoteo (3).</li><li><strong>Decide si tienes horno.</strong> Si lo tienes, las pizzas selladas son lo más económico; si no, vamos con horno y pizzero.</li><li><strong>Elige sabores</strong> o deja que te recomendemos en la llamada.</li><li><strong>Reserva con al menos 4 días</strong> de anticipación.</li></ul>''',
          image='tabla-capresse-mechada.webp', alt='Tabla con porciones de pizza Capresse y Mechada', alt_bg=True),
     text_section('Sabores', f'Mezcla sugerida para {c50} pizzas', mix_list([
         (7, 'Pepperoni', 'la que más se pide'), (5, 'Pollo BBQ', ''), (4, 'Mechada', ''), (4, 'Capresse', ''),
         (3, 'Queso', 'si hay niños'), (2, 'Vegetariana', 'para quien no come carne')]) +
         '<p>Es solo una sugerencia: en el cotizador repartes las pizzas como quieras.</p>'),
     plans(alt=True), flavors()],
    [('¿Cuántas pizzas necesito para 50 personas?', f'Unas {c50} pizzas en formato cóctel (3 porciones por persona) o {m50} como comida principal (4 porciones por persona).'),
     ('¿Cuánto cuesta la comida para 50 personas con pizzas?', f'Con pizzas selladas, aprox. {tsell(c50)} en formato cóctel o {tsell(m50)} como comida principal. Con horno y pizzero, desde {tserv(c50)} (mínimo {MIN_SERV} pizzas). Precios referenciales.'),
     ('¿Conviene pizzas selladas o con pizzero para 50 personas?', 'Si tienes horno y alguien que se haga cargo, las selladas son la opción más económica. Si prefieres no estar pendiente, con horno y pizzero llegamos con todo.'),
     ('¿Con cuánta anticipación pido?', 'Con al menos 4 días de anticipación.')],
    'Pizzas para eventos de 50 personas', 'Cantidades y precios de pizzas para un evento de 50 personas en Santiago.',
    related=['pizzas-para-100-personas.html', 'cuantas-pizzas-por-persona.html', 'pizza-para-fiestas.html', 'pizza-para-celebraciones.html', 'pizza-party-precios.html'])

# 21. Evento de 100 personas
c100, m100 = npz(100, 3), npz(100, 4)
landing('pizzas-para-100-personas.html', 'Evento de 100 personas',
    'Pizzas para 100 Personas | Cantidad y precio para tu evento — Roble Pizzas',
    f'Pizzas para 100 personas: {c100} en formato cóctel o {m100} como comida principal. Con horno y pizzero desde {tserv(c100)} o selladas desde {tsell(c100)}. Cotiza en línea.',
    dict(eyebrow='100 invitados', h1='Pizzas para <em>100 personas</em>: cantidad, sabores y precio',
         lead=f'Para 100 invitados necesitas unas {c100} pizzas en formato cóctel o {m100} si la pizza es la comida principal. Te mostramos cuánto cuesta y cómo mantener el ritmo para que nadie espere.',
         image='hero-manos-pizzas.webp', alt='Muchas manos tomando porciones de pizza en un evento grande',
         facts=(f'{c100} a {m100} pizzas', f'Desde {tsell(c100)}', 'Tandas de 7 minutos')),
    [table_section('Los números', 'Pizzas y precio para 100 personas', 'Las dos modalidades, según cómo se sirvan las pizzas.', scenario_table(100)),
     text_section('Logística', 'Con 100 invitados, el ritmo importa', '''
          <p>Con 100 personas no basta con saber cuántas pizzas: también tienen que salir a buen ritmo. Cada tanda está lista en unos 7 minutos, y la cantidad de hornos define cuántas pizzas salen por tanda.</p>
          <ul class="checklist"><li><strong>Con horno y pizzero</strong>, nosotros nos encargamos del ritmo con un horno clásico industrial.</li><li><strong>Con pizzas selladas</strong>, revisa cuántas caben en tu horno por tanda; si necesitas más capacidad, te facilitamos hornos.</li><li><strong>En la llamada</strong> revisamos horarios y lugar para recomendarte la mejor opción.</li></ul>''',
          image='pizza-pepperoni-pollo-bbq.webp', alt='Pizzas de pepperoni y pollo BBQ recién horneadas', alt_bg=True),
     text_section('Sabores', f'Mezcla sugerida para {c100} pizzas', mix_list([
         (12, 'Pepperoni', 'la que más se pide'), (10, 'Pollo BBQ', ''), (8, 'Mechada', ''), (8, 'Capresse', ''),
         (6, 'Queso', 'si hay niños'), (6, 'Vegetariana', 'para quien no come carne')]) +
         '<p>Es solo una sugerencia: en el cotizador repartes las pizzas como quieras.</p>'),
     plans(alt=True), flavors()],
    [('¿Cuántas pizzas necesito para 100 personas?', f'Unas {c100} pizzas en formato cóctel (3 porciones por persona) o {m100} como comida principal (4 porciones por persona).'),
     ('¿Cuánto cuestan las pizzas para 100 personas?', f'En formato cóctel, aprox. {tsell(c100)} con pizzas selladas o {tserv(c100)} con horno y pizzero. Como comida principal, {tsell(m100)} o {tserv(m100)}. Precios referenciales.'),
     ('¿Cuántos hornos se necesitan para 100 personas?', 'Depende del horario y de cuánto tiempo dure el servicio. Lo calculamos contigo en la llamada; si compras pizzas selladas, te podemos facilitar hornos.'),
     ('¿El precio es final?', FAQ_HOME[4][1])],
    'Pizzas para eventos de 100 personas', 'Cantidades y precios de pizzas para un evento de 100 personas en Santiago.',
    related=['como-organizar-comida-evento-50-personas.html', 'pizzas-eventos-masivos.html', 'cuantas-pizzas-por-persona.html', 'catering-para-eventos-santiago.html', 'pizza-party-precios.html'])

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
pages = [('', '1.0'), ('cotizar.html', '0.9')] + [(h, '0.8') for h, _, _ in LANDINGS] + [(h, '0.7') for h, _, _ in EXTRA] + [('nosotros.html', '0.5'), ('archivo.html', '0.4')]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
    f'  <url><loc>{SITE}/{p}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n' for p, pr in pages) + '</urlset>\n'
write('sitemap.xml', sm)
write('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n')
write('site.webmanifest', json.dumps({"name": "Roble Pizzas", "short_name": "Roble Pizzas", "icons": [{"src": "logo-roble-pizzas.png", "sizes": "512x512", "type": "image/png"}], "theme_color": "#F7F2EA", "background_color": "#F7F2EA", "display": "standalone", "start_url": "/"}, ensure_ascii=False, indent=2))

# ───────────────────────── redirecciones del sitio anterior ─────────────────────────
# GitHub Pages no tiene redirecciones de servidor: cada dirección antigua queda como una
# página mínima que lleva a la página nueva más parecida.
REDIRECTS = {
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
    'pizza-para-aniversarios/index.html': 'pizza-para-celebraciones',
    'pizza-para-baby-shower/index.html': 'pizza-para-celebraciones',
    'pizza-para-bautizos/index.html': 'pizza-para-celebraciones',
    'pizza-para-fiestas-familiares/index.html': 'pizza-para-celebraciones',
    'pizza-para-despedidas/index.html': 'pizza-para-fiestas',
    'pizza-para-eventos-en-casa.html': 'pizza-para-fiestas',
    'pizza-party-que-es/index.html': 'pizza-party-santiago',
    'pizza-party-vs-asado/index.html': 'pizza-party-santiago',
    'pizzeria-movil-eventos/index.html': 'pizzas-con-horno-para-eventos',
    'comida-para-eventos/index.html': 'pizzas-para-eventos',
    'pizza-napolitana-eventos/index.html': 'pizzas-para-eventos',
    'landing-pages.html': '',
}
for old, new in REDIRECTS.items():
    to = '/' + (new + '/' if new else '')
    os.makedirs(WEB + (os.path.dirname(old) or '.'), exist_ok=True)
    with open(WEB + old, 'w', encoding='utf-8', newline='\n') as f:
        f.write(f'''<!DOCTYPE html>
<html lang="es-CL">
<head>
  <meta charset="UTF-8">
  <title>Roble Pizzas — Pizzas para eventos</title>
  <link rel="canonical" href="{SITE}{to}">
  <meta http-equiv="refresh" content="0; url={to}">
  <script>location.replace("{to}");</script>
</head>
<body>
  <p>Esta página se movió. <a href="{to}">Ir a la nueva página de Roble Pizzas</a>.</p>
</body>
</html>
''')
print('ok', len(REDIRECTS), 'redirecciones')
