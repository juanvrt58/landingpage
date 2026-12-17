/* ============================================================
   ROBLE PIZZAS — JavaScript global
   ------------------------------------------------------------
   ✏️ PRECIOS Y REGLAS: edita solo el bloque ROBLE de abajo.
   El cotizador y la calculadora de la portada lo leen de aquí.
   (Los textos de las páginas HTML tienen los precios escritos;
   si cambias un precio, búscalo también en los .html)
   ============================================================ */

window.ROBLE = {
  whatsapp: '56991999301',
  anticipo: 0.4,             // 40% para confirmar la fecha
  porcionesPorPizza: 6,      // pizza 14×34 cm ≈ 6 porciones
  modalidades: {
    servicio: {
      nombre: 'Servicio con horno y pizzero',
      corto: 'Con horno y pizzero',
      precio: 7500,
      minimo: 35,
      incluye: 'Pizzas + horno + una persona que hornea en tu evento'
    },
    selladas: {                // siempre a precio por mayor (porMayor): neto + IVA
      nombre: 'Pizzas selladas (congeladas)',
      corto: 'Pizzas selladas',
      precio: 4350,
      minimo: 40,
      incluye: 'Pizzas congeladas y selladas, listas para hornear en 7 minutos'
    }
  },
  // Precio por mayor: las pizzas selladas se venden solo así, desde 40 unidades, neto + IVA ($5.177 con IVA).
  // ($7.500 con horno y pizzero es precio final con IVA incluido.) Si cambia, cámbialo también en el generador (P_MAY, MIN_MAY).
  porMayor: { precio: 4350, minimo: 40, iva: 0.19 },
  // Comunas con envío incluido; el resto de la RM se cotiza. Si cambian, cámbialas también en el generador (COMUNAS_ENVIO).
  comunasEnvio: ['Las Condes', 'Vitacura', 'Lo Barnechea', 'Providencia', 'La Reina', 'Ñuñoa'],
  // Cantidad recomendada: 4 porciones por persona + margen = 0,7 pizzas por invitado
  // (100 personas → mínimo 70 pizzas). Si lo cambias, cámbialo también en el generador (npz).
  pizzasPorPersona: 0.7,
  // Opcional: URL de un servicio de formularios (p. ej. Formspree) para recibir las
  // cotizaciones también por correo. Vacío = solo WhatsApp.
  formEndpoint: ''
};

window.ROBLE.formatCLP = n => '$' + Math.round(n).toLocaleString('es-CL');
window.ROBLE.recomendar = invitados =>
  Math.ceil(Math.round(invitados * window.ROBLE.pizzasPorPersona * 1000) / 1000);

// Texto sin tildes, en minúsculas y con espacios simples, para comparar comunas.
window.ROBLE.normalizar = t => (t || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/\s+/g, ' ').trim();

// Total de un pedido según modalidad y cantidad. Desde porMayor.minimo pizzas selladas aplica el precio por mayor (+ IVA).
window.ROBLE.cotizar = (mod, n) => {
  const R = window.ROBLE, m = R.modalidades[mod], pm = R.porMayor;
  if (mod === 'selladas' && n >= pm.minimo) {
    const neto = n * pm.precio, iva = Math.round(neto * 19 / 100);
    return { mayor: true, precioTxt: R.formatCLP(pm.precio) + ' + IVA', neto, iva, total: neto + iva };
  }
  return { mayor: false, precioTxt: R.formatCLP(m.precio), total: n * m.precio };
};

// Valida un RUT chileno (dígito verificador, módulo 11).
window.ROBLE.rutValido = rut => {
  const r = rut.replace(/[.\s-]/g, '').toUpperCase();
  if (!/^\d{7,8}[0-9K]$/.test(r)) return false;
  let suma = 0, mul = 2;
  for (let i = r.length - 2; i >= 0; i--) { suma += Number(r[i]) * mul; mul = mul === 7 ? 2 : mul + 1; }
  const dv = 11 - (suma % 11);
  return r.slice(-1) === (dv === 11 ? '0' : dv === 10 ? 'K' : String(dv));
};

// Envía los datos a formEndpoint si está configurado. Devuelve true si el envío llegó.
window.ROBLE.enviarFormulario = async datos => {
  if (!window.ROBLE.formEndpoint) return false;
  try {
    const r = await fetch(window.ROBLE.formEndpoint, {
      method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(datos)
    });
    return r.ok;
  } catch (e) { return false; }
};

document.addEventListener('DOMContentLoaded', () => {

  /* ── Nav: sombra al hacer scroll ── */
  const nav = document.querySelector('.nav');
  if (nav) {
    const onScroll = () => nav.classList.toggle('scrolled', window.scrollY > 10);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  /* ── Menú móvil ── */
  const burger = document.querySelector('.hamburger');
  const links = document.querySelector('.nav__links');
  if (burger && links) {
    burger.addEventListener('click', () => {
      const open = links.classList.toggle('open');
      burger.classList.toggle('open', open);
      burger.setAttribute('aria-expanded', open);
      document.body.style.overflow = open ? 'hidden' : '';
    });
    links.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
      links.classList.remove('open');
      burger.classList.remove('open');
      burger.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }));
  }

  /* ── Aparición al hacer scroll ── */
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (e.isIntersecting) { e.target.classList.add('visible'); io.unobserve(e.target); }
      });
    }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });
    document.querySelectorAll('.fade-up').forEach(el => io.observe(el));
  } else {
    document.querySelectorAll('.fade-up').forEach(el => el.classList.add('visible'));
  }

  /* ── Calculadora "¿Cuántas pizzas necesito?" ── */
  const calc = document.getElementById('calc');
  if (calc) {
    const R = window.ROBLE;
    const inv = document.getElementById('calc-invitados');
    const out = {
      pizzas: document.getElementById('calc-pizzas'),
      porciones: document.getElementById('calc-porciones'),
      servicio: document.getElementById('calc-servicio'),
      selladas: document.getElementById('calc-selladas'),
      links: document.querySelectorAll('[data-calc-link]')
    };
    const update = () => {
      const n = Math.max(0, parseInt(inv.value, 10) || 0);
      const reco = n ? R.recomendar(n) : 0;
      const ms = R.modalidades.servicio, mv = R.modalidades.selladas;
      const qS = Math.max(reco, ms.minimo), qV = Math.max(reco, mv.minimo);
      out.pizzas.textContent = reco || '—';
      out.porciones.textContent = reco ? `≈ ${reco * R.porcionesPorPizza} porciones` : 'Ingresa tus invitados';
      out.servicio.textContent = reco ? `${R.formatCLP(qS * ms.precio)}${qS > reco ? ` (mín. ${ms.minimo})` : ''}` : '—';
      const cV = R.cotizar('selladas', qV);
      out.selladas.textContent = reco ? `${R.formatCLP(cV.total)}${cV.mayor ? ' (por mayor, IVA incl.)' : qV > reco ? ` (mín. ${mv.minimo})` : ''}` : '—';
      const href = `/cotizar.html?invitados=${n || ''}${reco ? `&pizzas=${reco}` : ''}`;
      out.links.forEach(a => { a.href = href; });
    };
    calc.addEventListener('input', update);
    calc.addEventListener('change', update);
    update();
  }

  /* ── Formularios B2B (reventa): validan, muestran confirmación y siguen por WhatsApp ── */
  document.querySelectorAll('form[data-wsp-form]').forEach(form => {
    const err = form.querySelector('[data-form-err]');
    const done = form.querySelector('[data-form-done]');
    const fields = [...form.querySelectorAll('[data-label]')];
    form.addEventListener('input', () => { if (done) done.hidden = true; });
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const faltan = fields.filter(f => f.required && !f.value.trim()).map(f => f.dataset.label);
      const rut = form.querySelector('[data-rut]');
      if (rut && rut.value.trim() && !window.ROBLE.rutValido(rut.value)) faltan.push('RUT válido');
      const mail = form.querySelector('input[type="email"]');
      if (mail && mail.value.trim() && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(mail.value.trim())) faltan.push('email válido');
      if (faltan.length) {
        err.textContent = 'Revisa: ' + faltan.join(', ') + '.';
        err.hidden = false;
        return;
      }
      err.hidden = true;
      const datos = Object.fromEntries(fields.filter(f => f.value.trim()).map(f => [f.dataset.label, f.value.trim()]));
      const NL = String.fromCharCode(10);
      const msg = `🍕 *SOLICITUD — ROBLE PIZZAS*${NL}*Tipo:* ${form.dataset.wspForm}${NL}` +
        Object.entries(datos).map(([k, v]) => `*${k}:* ${v}`).join(NL);
      await window.ROBLE.enviarFormulario({ tipo: form.dataset.wspForm, ...datos });
      done.querySelector('[data-done-wsp]').href = `https://wa.me/${window.ROBLE.whatsapp}?text=${encodeURIComponent(msg)}`;
      done.hidden = false;
      done.scrollIntoView({ behavior: 'smooth', block: 'center' });
    });
  });

  /* ── Galería: filtros + lightbox ── */
  const masonry = document.querySelector('.masonry');
  if (masonry) {
    document.querySelectorAll('.filter-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        const f = btn.dataset.filter;
        masonry.querySelectorAll('figure').forEach(fig => {
          fig.classList.toggle('hidden', f !== 'todos' && fig.dataset.cat !== f);
        });
      });
    });
    const lb = document.querySelector('.lightbox');
    const lbImg = lb && lb.querySelector('img');
    if (lb && lbImg) {
      masonry.querySelectorAll('figure').forEach(fig => fig.addEventListener('click', () => {
        const img = fig.querySelector('img');
        lbImg.src = img.src; lbImg.alt = img.alt;
        lb.classList.add('open');
      }));
      const close = () => lb.classList.remove('open');
      lb.addEventListener('click', e => { if (e.target !== lbImg) close(); });
      document.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
    }
  }
});
