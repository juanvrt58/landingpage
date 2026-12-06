/* ============================================================
   ROBLE PIZZAS — Cotizador
   Precios y mínimos: se leen de window.ROBLE (script.js)
   ============================================================ */
(() => {
  const R = window.ROBLE;
  const $ = id => document.getElementById(id);
  const SABORES = ['Pepperoni', 'Pollo BBQ', 'Mechada', 'Capresse', 'Vegetariana', 'Queso'];

  const qtyInput = $('qty');
  const flvRows = [...document.querySelectorAll('.q-flavor')];
  const flvInputs = flvRows.map(r => r.querySelector('input'));
  let qtyTouched = false;

  const modalidad = () => document.querySelector('input[name="modalidad"]:checked').value;
  const consumo = () => document.querySelector('input[name="consumo"]:checked').value;
  const M = () => R.modalidades[modalidad()];
  const invitados = () => Math.max(0, parseInt($('invitados').value, 10) || 0);
  const qty = () => Math.max(0, parseInt(qtyInput.value, 10) || 0);
  const qtyEfectiva = () => Math.max(qty(), M().minimo);

  /* ── Parámetros de la URL (desde landings y calculadora) ── */
  const params = new URLSearchParams(location.search);
  if (params.get('modalidad') && R.modalidades[params.get('modalidad')]) {
    document.querySelector(`input[name="modalidad"][value="${params.get('modalidad')}"]`).checked = true;
  }
  if (params.get('consumo') && R.consumo[params.get('consumo')]) {
    document.querySelector(`input[name="consumo"][value="${params.get('consumo')}"]`).checked = true;
  }
  if (params.get('invitados')) $('invitados').value = parseInt(params.get('invitados'), 10) || '';
  if (params.get('tipo')) {
    const sel = $('tipo');
    const opt = [...sel.options].find(o => o.text === params.get('tipo'));
    if (opt) sel.value = opt.value || opt.text;
  }
  if (params.get('pizzas')) {
    const p = parseInt(params.get('pizzas'), 10);
    if (p > 0) { qtyInput.value = p; qtyTouched = true; }
  }

  /* ── Sabores ── */
  function repartir() {
    const total = qtyEfectiva();
    const base = Math.floor(total / flvInputs.length);
    const extra = total % flvInputs.length;
    flvInputs.forEach((inp, i) => { inp.value = base + (i < extra ? 1 : 0); });
  }
  const sumaSabores = () => flvInputs.reduce((s, i) => s + (Math.max(0, parseInt(i.value, 10) || 0)), 0);

  function estadoSabores() {
    const box = $('flv-status');
    const skip = $('flv-skip').checked;
    $('flv-list').style.opacity = skip ? 0.4 : 1;
    $('flv-list').style.pointerEvents = skip ? 'none' : '';
    if (skip) {
      box.className = 'q-flavor-status ok';
      box.innerHTML = '<span>Te recomendaremos los sabores en la llamada.</span>';
      return true;
    }
    const s = sumaSabores(), t = qtyEfectiva();
    const ok = s === t;
    box.className = 'q-flavor-status ' + (ok ? 'ok' : 'warn');
    const msg = ok ? `✓ Repartiste las <strong>${t}</strong> pizzas`
      : s < t ? `Asignaste <strong>${s}</strong> de <strong>${t}</strong> pizzas · faltan ${t - s}`
      : `Asignaste <strong>${s}</strong> de <strong>${t}</strong> pizzas · sobran ${s - t}`;
    box.innerHTML = `<span>${msg}</span><button type="button" class="q-link" id="flv-eq">Repartir en partes iguales</button>`;
    $('flv-eq').onclick = () => { repartir(); actualizar(); };
    return ok;
  }

  /* ── Cantidad ── */
  function recomendacion() {
    const inv = invitados();
    const box = $('reco');
    if (!inv) {
      box.innerHTML = 'Ingresa tus invitados y te recomendamos una cantidad. Cada pizza de 14×34 cm rinde ≈6 porciones.';
      return 0;
    }
    const reco = R.recomendar(inv, consumo());
    const sugerida = Math.max(reco, M().minimo);
    box.innerHTML = `Para <strong>${inv} invitados</strong> (${R.consumo[consumo()].nombre.toLowerCase()}) recomendamos <strong>${reco} pizzas</strong> ≈ ${reco * R.porcionesPorPizza} porciones.` +
      (reco < M().minimo ? ` El mínimo para esta modalidad es ${M().minimo}.` : '') +
      (qty() !== sugerida ? `<br><button type="button" id="use-reco">Usar ${sugerida} pizzas</button>` : '');
    const b = $('use-reco');
    if (b) b.onclick = () => { qtyInput.value = sugerida; qtyTouched = false; repartir(); actualizar(); };
    return reco;
  }

  function validarCantidad() {
    const w = $('qty-warn');
    if (qty() && qty() < M().minimo) {
      w.textContent = `El mínimo para "${M().corto}" es ${M().minimo} pizzas. Calculamos el precio con ${M().minimo}.`;
      w.classList.add('show');
    } else w.classList.remove('show');
  }

  /* ── Resumen ── */
  function actualizar() {
    const m = M();
    $('horno-wrap').hidden = modalidad() !== 'selladas';
    $('r-horno-row').hidden = !(modalidad() === 'selladas' && $('horno').checked);

    recomendacion();
    validarCantidad();
    estadoSabores();

    const n = qtyEfectiva();
    const total = n * m.precio;
    const tipo = $('tipo').value;
    const fecha = $('fecha').value;
    $('r-mod').textContent = m.corto;
    $('r-evento').textContent = tipo || '—';
    $('r-fecha').textContent = fecha ? new Date(fecha + 'T12:00:00').toLocaleDateString('es-CL', { day: 'numeric', month: 'long', year: 'numeric' }) : '—';
    $('r-comuna').textContent = $('comuna').value.trim() || '—';
    $('r-inv').textContent = invitados() ? `${invitados()} personas` : '—';
    $('r-qty').textContent = `${n} pizzas · ≈${n * R.porcionesPorPizza} porciones`;
    $('r-precio').textContent = R.formatCLP(m.precio);
    $('r-total').textContent = R.formatCLP(total);
    $('m-total').textContent = R.formatCLP(total);
    $('r-total-sub').textContent = m.incluye + (modalidad() === 'selladas' && $('horno').checked ? ' · + horno a cotizar' : '');
    $('r-ant').textContent = R.formatCLP(total * R.anticipo);
    $('r-saldo').textContent = R.formatCLP(total * (1 - R.anticipo));
  }

  /* ── Eventos ── */
  function setQty(v, touched = true) {
    qtyInput.value = Math.max(1, v);
    qtyTouched = touched;
    repartir();
    actualizar();
  }
  function autoQty() {
    if (qtyTouched) return;
    const inv = invitados();
    qtyInput.value = inv ? Math.max(R.recomendar(inv, consumo()), M().minimo) : M().minimo;
    repartir();
  }

  document.querySelectorAll('input[name="modalidad"]').forEach(r => r.addEventListener('change', () => {
    if (qty() < M().minimo) qtyInput.value = M().minimo;
    autoQty(); repartir(); actualizar();
  }));
  document.querySelectorAll('input[name="consumo"]').forEach(r => r.addEventListener('change', () => { autoQty(); actualizar(); }));
  $('invitados').addEventListener('input', () => { autoQty(); actualizar(); });
  ['nombre', 'telefono', 'tipo', 'fecha', 'comuna', 'direccion', 'horno', 'flv-skip'].forEach(id => {
    $(id).addEventListener('input', actualizar);
    $(id).addEventListener('change', actualizar);
  });

  document.querySelectorAll('#qty-stepper button').forEach(b => b.addEventListener('click', () => {
    setQty((qty() || M().minimo) + Number(b.dataset.d));
  }));
  qtyInput.addEventListener('input', () => { qtyTouched = true; repartir(); actualizar(); });
  qtyInput.addEventListener('change', () => { if (qty() < M().minimo) setQty(M().minimo); });

  flvRows.forEach(row => {
    const inp = row.querySelector('input');
    row.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
      inp.value = Math.max(0, (parseInt(inp.value, 10) || 0) + Number(b.dataset.d));
      actualizar();
    }));
    inp.addEventListener('input', actualizar);
  });

  /* ── Enviar por WhatsApp ── */
  $('send').addEventListener('click', () => {
    const nombre = $('nombre').value.trim();
    const tel = $('telefono').value.trim();
    const comuna = $('comuna').value.trim();
    const faltan = [];
    if (!nombre) faltan.push('nombre');
    if (!tel) faltan.push('teléfono');
    if (!invitados()) faltan.push('número de invitados');
    if (!comuna) faltan.push('comuna');
    if (faltan.length) {
      alert('Por favor completa: ' + faltan.join(', ') + '.');
      const first = { 'nombre': 'nombre', 'teléfono': 'telefono', 'número de invitados': 'invitados', 'comuna': 'comuna' }[faltan[0]];
      $(first).focus();
      return;
    }
    if (!estadoSabores()) {
      alert(`La suma de sabores (${sumaSabores()}) no coincide con el total de pizzas (${qtyEfectiva()}). Ajústala, usa "Repartir en partes iguales" o marca que prefieres que te recomendemos.`);
      $('flv-status').scrollIntoView({ behavior: 'smooth', block: 'center' });
      return;
    }

    const m = M();
    const n = qtyEfectiva();
    const total = n * m.precio;
    const fecha = $('fecha').value;
    const fechaStr = fecha ? new Date(fecha + 'T12:00:00').toLocaleDateString('es-CL', { day: 'numeric', month: 'long', year: 'numeric' }) : 'Por definir';
    const dir = $('direccion').value.trim();
    const coment = $('comentarios').value.trim();
    const sabores = $('flv-skip').checked
      ? '\n   Prefiero que me recomienden los sabores'
      : flvInputs.map((inp, i) => ({ n: SABORES[i], q: parseInt(inp.value, 10) || 0 }))
          .filter(x => x.q > 0).map(x => `\n   • ${x.n}: ${x.q}`).join('');

    const msg =
      `🍕 *COTIZACIÓN — ROBLE PIZZAS*\n\n` +
      `👤 *Nombre:* ${nombre}\n` +
      `📞 *Teléfono:* ${tel}\n` +
      `🎉 *Evento:* ${$('tipo').value || 'No indicado'}\n` +
      `📅 *Fecha:* ${fechaStr}\n` +
      `👥 *Invitados:* ${invitados()} (${R.consumo[consumo()].nombre})\n` +
      `📍 *Lugar:* ${dir ? dir + ', ' : ''}${comuna}\n\n` +
      `🔥 *Modalidad:* ${m.nombre}\n` +
      (modalidad() === 'selladas' ? `♨️ *Horno:* ${$('horno').checked ? 'Necesito que me faciliten horno(s)' : 'No necesito'}\n` : '') +
      `🍕 *Pizzas:* ${n} (≈${n * R.porcionesPorPizza} porciones)\n` +
      `🧾 *Sabores:*${sabores}\n\n` +
      `💵 *Precio por pizza:* ${R.formatCLP(m.precio)}\n` +
      `💰 *Total referencial:* ${R.formatCLP(total)}${modalidad() === 'selladas' && $('horno').checked ? ' + horno a cotizar' : ''}\n` +
      `💳 *Anticipo 40%:* ${R.formatCLP(total * R.anticipo)}\n\n` +
      `☎️ *Prefiero que me llamen:* ${$('horario').value}\n` +
      (coment ? `📝 *Comentarios:* ${coment}\n` : '') +
      `\n_Precio referencial. Entiendo que agendaremos una llamada para revisar los detalles del evento._`;

    window.open(`https://wa.me/${R.whatsapp}?text=${encodeURIComponent(msg)}`, '_blank', 'noopener');
  });

  /* ── Inicio ── */
  if (!qty()) autoQty();
  repartir();
  actualizar();
})();
