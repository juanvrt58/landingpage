# Pendientes del sitio Roble Pizzas

Generado por `generar_paginas.py` el 2026-12-12. Se actualiza solo al regenerar.

## Marcadores visibles en las páginas

- `/`: [TESTIMONIO REAL] (×3)
- `/pizzas-por-mayor/`: [FOTO: pizzas selladas apiladas en un congelador, mostrando el formato plano]
- `/pizzas-por-mayor/`: [TESTIMONIO REAL] (×3)
- `/pizzas-por-mayor/casinos-y-restaurantes/`: [FOTO: pizzas selladas en la cámara o el congelador de un casino o restaurante]
- `/pizzas-por-mayor/coctel/`: [CONFIRMAR]
- `/pizzas-por-mayor/coctel/`: [CONFIRMAR: ¿ofrecemos el corte cóctel? ¿Cuántos trozos salen por pizza?]
- `/pizzas-por-mayor/reventa/`: [CONFIRMAR]
- `/pizzas-por-mayor/reventa/`: [FOTO: pizza sellada en su envase, vista de frente]
- `/pizzas-por-mayor/reventa/`: [CONFIRMAR: ¿vendemos a revendedores? Condiciones, precio mayorista y rotulación del envase para venta a público]
- `/pizzas-con-horno-para-eventos/`: [FOTO: horno clásico industrial instalado en un evento, con el pizzero trabajando]
- `/pizzas-congeladas-para-eventos/`: [FOTO: pizza sellada y congelada en su envase, antes de hornear]
- `/nosotros.html`: [CONTENIDO REAL: quiénes forman el equipo (nombre, rol y foto de cada persona)]
- `/archivo.html`: [FOTOS REALES: eventos recientes con el formato rectangular, horno industrial funcionando en un evento, pizzas selladas en su envase]

## Decisiones y configuración pendientes

- **[CONFIRMAR] Páginas en espera:** `/pizzas-por-mayor/coctel/`, `/pizzas-por-mayor/reventa/`. Están publicadas con aviso, `noindex` y fuera del sitemap. Al confirmarlas, cambia su valor a `True` en `CONFIRMADO` y regenera.
- **Redirección 301 real:** GitHub Pages no hace 301. Hoy `/pizza-para-celebraciones/` → `/pizza-para-fiestas/` funciona con canonical + meta refresh. Para un 301 de servidor, crea en Cloudflare (Rules → Redirect Rules) una regla: URI path igual a `/pizza-para-celebraciones/` → `https://roblepizzas.cl/pizza-para-fiestas/`, código 301.
- **Recepción de cotizaciones:** el cotizador y el formulario B2B llegan por WhatsApp. Si quieres recibirlos también por correo, crea un formulario en un servicio como Formspree y pega su URL en `formEndpoint` dentro de `script.js`.
- **Datos del producto por confirmar antes de escribir guías nuevas:** temperatura de horneado y duración en el congelador (hoy el sitio solo dice "7 minutos en cualquier horno" y "congeladas hasta hornear").
- **Reventa:** si se confirma, revisar rotulación del envase y documentación (resolución sanitaria) para venta a público.
