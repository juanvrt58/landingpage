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
    selladas: {
      nombre: 'Pizzas selladas para eventos',
      corto: 'Pizzas selladas',
      precio: 6700,
      minimo: 25,
      incluye: 'Pizzas congeladas y selladas, listas para hornear en 7 minutos'
    }
  },
  // Porciones por invitado según cómo se sirvan (1 pizza = 6 porciones)
  consumo: {
    picoteo:   { nombre: 'Cóctel / picoteo',       porcionesPorPersona: 3 },
    principal: { nombre: 'Comida principal',       porcionesPorPersona: 4 },
    infantil:  { nombre: 'Cumpleaños infantil',    porcionesPorPersona: 3 }
  }
};

window.ROBLE.formatCLP = n => '$' + Math.round(n).toLocaleString('es-CL');
window.ROBLE.recomendar = (invitados, consumo) => {
  const c = window.ROBLE.consumo[consumo] || window.ROBLE.consumo.picoteo;
  return Math.ceil(invitados * c.porcionesPorPersona / window.ROBLE.porcionesPorPizza);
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
      link: document.getElementById('calc-link')
    };
    const update = () => {
      const n = Math.max(0, parseInt(inv.value, 10) || 0);
      const tipo = (calc.querySelector('input[name="calc-tipo"]:checked') || {}).value || 'picoteo';
      const reco = n ? R.recomendar(n, tipo) : 0;
      const ms = R.modalidades.servicio, mv = R.modalidades.selladas;
      const qS = Math.max(reco, ms.minimo), qV = Math.max(reco, mv.minimo);
      out.pizzas.textContent = reco || '—';
      out.porciones.textContent = reco ? `≈ ${reco * R.porcionesPorPizza} porciones` : 'Ingresa tus invitados';
      out.servicio.textContent = reco ? `${R.formatCLP(qS * ms.precio)}${qS > reco ? ` (mín. ${ms.minimo})` : ''}` : '—';
      out.selladas.textContent = reco ? `${R.formatCLP(qV * mv.precio)}${qV > reco ? ` (mín. ${mv.minimo})` : ''}` : '—';
      out.link.href = `/cotizar.html?invitados=${n || ''}&consumo=${tipo}${reco ? `&pizzas=${reco}` : ''}`;
    };
    calc.addEventListener('input', update);
    calc.addEventListener('change', update);
    update();
  }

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
