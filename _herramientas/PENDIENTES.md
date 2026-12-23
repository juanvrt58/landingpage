# Pendientes del sitio Roble Pizzas

Generado por `generar_paginas.py` el 2026-12-23. Se actualiza solo al regenerar.

## Marcadores visibles en las páginas

- `/`: FOTO COME SALVAJE: pendiente permiso
- `/pizzas-por-mayor/`: FOTO COME SALVAJE: pendiente permiso
- `/pizzas-por-mayor/hoteles/`: FOTO COME SALVAJE: pendiente permiso
- `/pizzas-por-mayor/coctel/`: [CONFIRMAR]
- `/pizzas-por-mayor/coctel/`: [CONFIRMAR: ¿ofrecemos el corte cóctel? ¿Cuántos trozos salen por pizza?]
- `/pizzas-por-mayor/reventa/`: [CONFIRMAR]
- `/pizzas-por-mayor/reventa/`: [CONFIRMAR: ¿vendemos a revendedores? Condiciones, precio mayorista y rotulación del envase para venta a público]
- `/nosotros`: [CONTENIDO REAL: quiénes forman el equipo (nombre, rol y foto de cada persona)]

## Decisiones y configuración pendientes

- **[CONFIRMAR] Páginas en espera:** `/pizzas-por-mayor/coctel/`, `/pizzas-por-mayor/reventa/`. Están publicadas con aviso, `noindex` y fuera del sitemap. Al confirmarlas, cambia su valor a `True` en `CONFIRMADO` y regenera.
- **Redirección 301 real:** GitHub Pages no hace 301. Hoy `/pizza-para-celebraciones/` → `/pizza-para-fiestas/` funciona con canonical + meta refresh. Para un 301 de servidor, crea en Cloudflare (Rules → Redirect Rules) una regla: URI path igual a `/pizza-para-celebraciones/` → `https://roblepizzas.cl/pizza-para-fiestas/`, código 301.
- **Recepción de cotizaciones:** el cotizador y el formulario B2B llegan por WhatsApp. Si quieres recibirlos también por correo, crea un formulario en un servicio como Formspree y pega su URL en `formEndpoint` dentro de `script.js`.
- **Datos del producto por confirmar antes de escribir guías nuevas:** temperatura de horneado y duración en el congelador (hoy el sitio solo dice "7 minutos en cualquier horno" y "congeladas hasta hornear").
- **Precios vigentes (23-12-2026):** los servicios (pizzero, horno, gas y garzón) no muestran precio en la web: se cotizan, desde 35 pizzas. Las selladas se venden desde 40 pizzas: $4.600 + IVA en compra constante (semanal o mensual) y $5.500 + IVA en compra ocasional.
- **Fotos que faltan:** horno clásico industrial funcionando en un evento, pizzas selladas en su envase y en un congelador. Hoy esas secciones usan fotos de pizzas ya horneadas.
- **Fotos de Come Salvaje:** no se usan hasta tener su permiso por escrito (idealmente que diga si se puede recortar su marca). Los lugares donde irían están marcados con `<!-- FOTO COME SALVAJE: pendiente permiso -->`.
- **Muestras:** el sitio dice que la cantidad de muestras depende del volumen mensual. Conviene definir una tabla interna (p. ej. cuántas pizzas de muestra según pizzas/mes).
- **Reventa:** si se confirma, revisar rotulación del envase y documentación (resolución sanitaria) para venta a público.
