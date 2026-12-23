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
    servicio: {                // sin precio publicado: se cotiza según el evento
      nombre: 'Servicio con horno y pizzero',
      corto: 'Con horno y pizzero',
      minimo: 35,
      incluye: 'Te enviamos el valor según tu evento'
    },
    selladas: {                // el precio neto (+ IVA) sale de porMayor, según sea compra constante u ocasional
      nombre: 'Pizzas selladas (congeladas)',
      corto: 'Pizzas selladas',
      precio: 5500,
      minimo: 40,
      incluye: 'Pizzas congeladas y selladas, listas para hornear en 7 minutos'
    }
  },
  // Pizzas selladas: se venden desde 40 unidades, a precio neto + IVA.
  //   constante: compra de 40 pizzas o más cada semana o cada mes ($5.474 con IVA)
  //   ocasional: compra puntual, también para eventos ($6.545 con IVA)
  // Si cambian estos precios, cámbialos también en el generador (P_MAY, P_OCA, MIN_MAY).
  porMayor: { constante: 4600, ocasional: 5500, minimo: 40, iva: 0.19 },
  // Despacho en las comunas de abajo: incluido en compra constante; en compra ocasional, este valor neto (+ IVA) por pedido.
  despacho: 5000,
  // Comunas del sector oriente con despacho; el resto de la RM se cotiza. Si cambian, cámbialas también en el generador (COMUNAS_ENVIO).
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

// Total de un pedido de pizzas selladas (+ IVA) según cantidad y tipo de compra ('constante' u 'ocasional').
// despacho: valor neto que se suma al pedido (0 si va incluido o se cotiza aparte).
// Con servicio (pizzero, horno, gas y garzón) no hay precio publicado: aCotizar = true.
window.ROBLE.cotizar = (mod, n, compra = 'ocasional', despacho = 0) => {
  const R = window.ROBLE;
  if (mod !== 'selladas') return { aCotizar: true };
  const precio = R.porMayor[compra], neto = n * precio + despacho, iva = Math.round(neto * 19 / 100);
  return { precioTxt: R.formatCLP(precio) + ' + IVA', neto, iva, total: neto + iva };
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
      selladas: document.getElementById('calc-selladas'),
      links: document.querySelectorAll('[data-calc-link]')
    };
    const update = () => {
      const n = Math.max(0, parseInt(inv.value, 10) || 0);
      const reco = n ? R.recomendar(n) : 0;
      const mv = R.modalidades.selladas;
      const qV = Math.max(reco, mv.minimo);
      out.pizzas.textContent = reco || '—';
      out.porciones.textContent = reco ? `≈ ${reco * R.porcionesPorPizza} porciones` : 'Ingresa tus invitados';
      const cV = R.cotizar('selladas', qV);
      out.selladas.textContent = reco ? `${R.formatCLP(cV.total)}${qV > reco ? ` (mín. ${mv.minimo})` : ''}` : '—';
      const href = `/cotizar?invitados=${n || ''}${reco ? `&pizzas=${reco}` : ''}`;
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
