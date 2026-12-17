/* ============================================================
   ROBLE PIZZAS — Cotizador
   Precios y mínimos: se leen de window.ROBLE (script.js)
   Al enviar: valida, muestra la confirmación en pantalla y deja
   un botón para seguir por WhatsApp con el resumen precargado.
   Si ROBLE.formEndpoint está configurado, además envía los datos ahí.
   ============================================================ */
(() => {
  const R = window.ROBLE;
  const $ = id => document.getElementById(id);
  const SABORES = ['Pepperoni', 'Pollo BBQ', 'Mechada', 'Capresse', 'Vegetariana', 'Queso'];
  const fmtFecha = f => f ? new Date(f + 'T12:00:00').toLocaleDateString('es-CL', { day: 'numeric', month: 'long', year: 'numeric' }) : '';

  const qtyInput = $('qty');
  const flvRows = [...document.querySelectorAll('.q-flavor')];
  const flvInputs = flvRows.map(r => r.querySelector('input'));
  let qtyTouched = false;

  const modalidad = () => document.querySelector('input[name="modalidad"]:checked').value;
  const modoSabores = () => document.querySelector('input[name="flv-mode"]:checked').value;
  const M = () => R.modalidades[modalidad()];
  // Tipos de negocio (hotel, restaurante, cafetería…): piden datos del negocio en vez de fecha e invitados.
  const esNegocio = () => { const o = $('tipo').selectedOptions[0]; return !!o && o.hasAttribute('data-negocio'); };
  // Negocios con pizzas selladas compran por mayor: el mínimo es el del precio mayorista.
  const minimo = () => (esNegocio() && modalidad() === 'selladas') ? R.porMayor.minimo : M().minimo;
  const invitados = () => esNegocio() ? 0 : Math.max(0, parseInt($('invitados').value, 10) || 0);
  const mensual = () => Math.max(0, parseInt($('mensual').value, 10) || 0);
  const qty = () => Math.max(0, parseInt(qtyInput.value, 10) || 0);
  const qtyEfectiva = () => Math.max(qty(), minimo());

  /* ── Parámetros de la URL (desde landings, guías y calculadora) ── */
  const params = new URLSearchParams(location.search);
  if (params.get('modalidad') && R.modalidades[params.get('modalidad')]) {
    document.querySelector(`input[name="modalidad"][value="${params.get('modalidad')}"]`).checked = true;
  }
  if (params.get('invitados')) $('invitados').value = parseInt(params.get('invitados'), 10) || '';
  if (params.get('tipo')) {
    const opt = [...$('tipo').options].find(o => o.text === params.get('tipo'));
    if (opt) $('tipo').value = opt.value || opt.text;
  }
  if (/^s[ií]$/i.test(params.get('muestras') || '')) $('muestras').value = 'Sí';
  if (esNegocio() && !params.get('modalidad')) document.querySelector('input[name="modalidad"][value="selladas"]').checked = true;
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
    const equitativo = modoSabores() === 'equitativo';
    $('flv-list').hidden = equitativo;
    if (equitativo) {
      box.className = 'q-flavor-status ok';
      box.innerHTML = `<span>✓ Repartimos tus <strong>${qtyEfectiva()}</strong> pizzas en partes iguales entre los 6 sabores.</span>`;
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
    if (esNegocio()) {
      const pm = R.porMayor;
      box.innerHTML = modalidad() === 'selladas'
        ? `Precio por mayor desde <strong>${pm.minimo} pizzas</strong>: ${R.formatCLP(pm.precio)} + IVA c/u (${R.formatCLP(pm.precio * (1 + pm.iva))} con IVA). Cada pizza rinde 6 porciones.`
        : 'Para compras de negocio te recomendamos pizzas selladas: desde ' + pm.minimo + ' pizzas pagas precio por mayor.';
      return 0;
    }
    if (!inv) {
      box.innerHTML = 'Ingresa tus invitados y te sugerimos una cantidad. Cada pizza de 14×34 cm rinde ≈6 porciones.';
      return 0;
    }
    const reco = R.recomendar(inv);
    const sugerida = Math.max(reco, minimo());
    box.innerHTML = `Para <strong>${inv} personas</strong> te sugerimos mínimo <strong>${reco} pizzas</strong> ≈ ${reco * R.porcionesPorPizza} porciones (4 por persona más un margen para que nada falte).` +
      (reco < minimo() ? ` El mínimo para esta modalidad es ${minimo()}.` : '') +
      (qty() !== sugerida ? `<br><button type="button" id="use-reco">Usar ${sugerida} pizzas</button>` : '');
    const b = $('use-reco');
    if (b) b.onclick = () => { qtyInput.value = sugerida; qtyTouched = false; repartir(); actualizar(); };
    return reco;
  }

  function validarCantidad() {
    const w = $('qty-warn');
    if (qty() && qty() < minimo()) {
      const que = minimo() === M().minimo ? `"${M().corto}"` : 'compras por mayor';
      w.textContent = `El mínimo para ${que} es ${minimo()} pizzas. Calculamos el precio con ${minimo()}.`;
      w.classList.add('show');
    } else w.classList.remove('show');
  }

  /* ── Precio por mayor: avisa cuánto cuesta llegar al mínimo mayorista con pizzas selladas ── */
  function upsell(n) {
    const box = $('upsell');
    const pm = R.porMayor;
    if (modalidad() !== 'selladas' || n >= pm.minimo || esNegocio()) { box.hidden = true; return; }
    const ahora = R.cotizar('selladas', n).total;
    const cien = R.cotizar('selladas', pm.minimo).total;
    const extra = cien <= ahora
      ? `<strong>¡${pm.minimo} pizzas te salen más baratas que tus ${n} actuales!</strong> (${R.formatCLP(ahora)}).`
      : `Son solo ${R.formatCLP(cien - ahora)} más que tus ${n} pizzas actuales, por ${pm.minimo - n} pizzas extra.`;
    box.innerHTML = `💡 Desde ${pm.minimo} pizzas pagas precio por mayor: <strong>${R.formatCLP(pm.precio)} + IVA c/u</strong>. ${pm.minimo} pizzas = ${R.formatCLP(cien)} con IVA. ${extra}<br><button type="button" id="use-mayor">Llevar a ${pm.minimo} pizzas</button>`;
    box.hidden = false;
    $('use-mayor').onclick = () => { setQty(pm.minimo); ocultarConfirmacion(); };
  }

  /* ── Resumen ── */
  function ocultarConfirmacion() {
    $('q-done').hidden = true;
    $('send').hidden = false;
  }

  // Envío: incluido en las comunas de R.comunasEnvio; en el resto de la RM, a cotizar.
  const envio = () => {
    const c = R.normalizar($('comuna').value);
    if (!c) return '';
    return R.comunasEnvio.some(x => R.normalizar(x) === c) ? 'Incluido' : 'A cotizar';
  };

  function actualizar() {
    const m = M();
    const neg = esNegocio();
    $('fecha-wrap').hidden = $('inv-wrap').hidden = $('r-fecha-row').hidden = $('r-inv-row').hidden = neg;
    ['negocio-wrap', 'mensual-wrap', 'muestras-wrap', 'r-negocio-row', 'r-mensual-row', 'r-muestras-row'].forEach(id => { $(id).hidden = !neg; });
    $('horno-wrap').hidden = modalidad() !== 'selladas';
    $('r-horno-row').hidden = !(modalidad() === 'selladas' && $('horno').checked);

    recomendacion();
    validarCantidad();
    estadoSabores();

    const n = qtyEfectiva();
    const c = R.cotizar(modalidad(), n);
    const total = c.total;
    upsell(n);
    $('r-neto-row').hidden = $('r-iva-row').hidden = !c.mayor;
    if (c.mayor) { $('r-neto').textContent = R.formatCLP(c.neto); $('r-iva').textContent = R.formatCLP(c.iva); }
    $('r-mod').textContent = c.mayor ? 'Pizzas selladas · por mayor' : m.corto;
    $('r-evento').textContent = $('tipo').value || '—';
    $('r-fecha').textContent = fmtFecha($('fecha').value) || '—';
    $('r-comuna').textContent = $('comuna').value.trim() || '—';
    $('r-inv').textContent = invitados() ? `${invitados()} personas` : '—';
    $('r-negocio').textContent = $('negocio').value.trim() || '—';
    $('r-mensual').textContent = mensual() ? `${mensual()} pizzas` : '—';
    $('r-muestras').textContent = $('muestras').value;
    $('r-envio').textContent = envio() || '—';
    $('r-qty').textContent = `${n} pizzas · ≈${n * R.porcionesPorPizza} porciones`;
    $('r-precio').textContent = c.precioTxt;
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
    qtyInput.value = esNegocio() ? Math.max(mensual(), minimo())
      : inv ? Math.max(R.recomendar(inv), minimo()) : minimo();
    repartir();
  }

  document.querySelectorAll('input[name="modalidad"]').forEach(r => r.addEventListener('change', () => {
    if (qty() < minimo()) qtyInput.value = minimo();
    autoQty(); repartir(); actualizar();
  }));
  $('tipo').addEventListener('change', () => {
    // Un negocio compra pizzas selladas por mayor.
    if (esNegocio() && modalidad() === 'servicio') document.querySelector('input[name="modalidad"][value="selladas"]').checked = true;
    if (qty() < minimo()) qtyInput.value = minimo();
    autoQty(); repartir(); actualizar();
  });
  $('mensual').addEventListener('input', () => { autoQty(); actualizar(); });
  document.querySelectorAll('input[name="flv-mode"]').forEach(r => r.addEventListener('change', () => { repartir(); actualizar(); }));
  $('invitados').addEventListener('input', () => { autoQty(); actualizar(); });
  ['tipo', 'fecha', 'comuna', 'direccion', 'horno', 'negocio', 'muestras'].forEach(id => {
    $(id).addEventListener('input', actualizar);
    $(id).addEventListener('change', actualizar);
  });
  // Cualquier cambio después de enviar deja el resumen de WhatsApp desactualizado: se vuelve a enviar.
  document.getElementById('q-form').addEventListener('input', ocultarConfirmacion);
  document.getElementById('q-form').addEventListener('change', ocultarConfirmacion);

  document.querySelectorAll('#qty-stepper button').forEach(b => b.addEventListener('click', () => {
    setQty((qty() || minimo()) + Number(b.dataset.d));
    ocultarConfirmacion();
  }));
  qtyInput.addEventListener('input', () => { qtyTouched = true; repartir(); actualizar(); });
  qtyInput.addEventListener('change', () => { if (qty() < minimo()) setQty(minimo()); });

  flvRows.forEach(row => {
    const inp = row.querySelector('input');
    row.querySelectorAll('button').forEach(b => b.addEventListener('click', () => {
      inp.value = Math.max(0, (parseInt(inp.value, 10) || 0) + Number(b.dataset.d));
      actualizar();
      ocultarConfirmacion();
    }));
    inp.addEventListener('input', actualizar);
  });

  /* ── Enviar ── */
  function mostrarError(texto, foco) {
    const e = $('q-err');
    e.textContent = texto;
    e.hidden = !texto;
    if (foco) foco.focus();
  }

  $('q-edit').addEventListener('click', () => {
    ocultarConfirmacion();
    document.getElementById('q-form').scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  $('send').addEventListener('click', async () => {
    const nombre = $('nombre').value.trim();
    const tel = $('telefono').value.trim();
    const email = $('email').value.trim();
    const comuna = $('comuna').value.trim();
    const neg = esNegocio();
    const negocio = $('negocio').value.trim();
    const faltan = [];
    if (neg && !negocio) faltan.push(['negocio', 'nombre del negocio']);
    if (!nombre) faltan.push(['nombre', 'nombre']);
    if (!tel) faltan.push(['telefono', 'WhatsApp']);
    if (!comuna) faltan.push(['comuna', 'comuna']);
    if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) faltan.push(['email', 'un email válido']);
    if (faltan.length) {
      mostrarError('Completa: ' + faltan.map(f => f[1]).join(', ') + '.', $(faltan[0][0]));
      return;
    }
    if (!estadoSabores()) {
      mostrarError(`La suma de sabores (${sumaSabores()}) no coincide con el total de pizzas (${qtyEfectiva()}). Ajústala o elige "Aleatorio equitativo".`);
      $('flv-status').scrollIntoView({ behavior: 'smooth', block: 'center' });
      return;
    }
    mostrarError('');

    const m = M();
    const n = qtyEfectiva();
    const c = R.cotizar(modalidad(), n);
    const total = c.total;
    const conHorno = modalidad() === 'selladas' && $('horno').checked;
    const dir = $('direccion').value.trim();
    const coment = $('comentarios').value.trim();
    const sabores = modoSabores() === 'equitativo'
      ? 'Aleatorio equitativo (partes iguales entre los 6 sabores)'
      : flvInputs.map((inp, i) => ({ n: SABORES[i], q: parseInt(inp.value, 10) || 0 }))
          .filter(x => x.q > 0).map(x => `${x.n}: ${x.q}`).join(', ');
    const NL = String.fromCharCode(10);

    const msg = [
      `🍕 *COTIZACIÓN — ROBLE PIZZAS*`, '',
      `👤 *Nombre:* ${nombre}`,
      `📞 *WhatsApp:* ${tel}`,
      email ? `✉️ *Email:* ${email}` : null,
      `🎉 *Evento o negocio:* ${$('tipo').value || 'No indicado'}`,
      neg ? `🏢 *Negocio:* ${negocio}` : null,
      neg ? null : `📅 *Fecha:* ${fmtFecha($('fecha').value) || 'Por definir'}`,
      invitados() ? `👥 *Invitados:* ${invitados()}` : null,
      neg && mensual() ? `📦 *Pizzas al mes (estimado):* ${mensual()}` : null,
      neg ? `🧪 *Quiere muestras:* ${$('muestras').value}` : null,
      `📍 *Lugar:* ${dir ? dir + ', ' : ''}${comuna}`,
      `🚚 *Envío:* ${envio()}`, '',
      `🔥 *Modalidad:* ${m.nombre}${c.mayor ? ' — precio por mayor' : ''}`,
      modalidad() === 'selladas' ? `♨️ *Horno:* ${conHorno ? 'Necesito que me faciliten horno(s)' : 'No necesito'}` : null,
      `🍕 *Pizzas:* ${n} (≈${n * R.porcionesPorPizza} porciones)`,
      `🧾 *Sabores:* ${sabores}`, '',
      `💵 *Precio por pizza:* ${c.precioTxt}`,
      c.mayor ? `🧮 *Neto:* ${R.formatCLP(c.neto)} + IVA ${R.formatCLP(c.iva)}` : null,
      `💰 *Total referencial${c.mayor ? ' con IVA' : ''}:* ${R.formatCLP(total)}${conHorno ? ' + horno a cotizar' : ''}`,
      `💳 *Anticipo 40%:* ${R.formatCLP(total * R.anticipo)}`, '',
      `☎️ *Prefiero que me llamen:* ${$('horario').value}`,
      coment ? `📝 *Comentarios:* ${coment}` : null, '',
      `_Precio referencial. Agendaremos una llamada para revisar los detalles._`
    ].filter(l => l !== null).join(NL);

    $('send').disabled = true;
    const recibido = await R.enviarFormulario({
      nombre, whatsapp: tel, email, tipo: $('tipo').value, negocio: neg ? negocio : '', pizzasAlMes: neg ? mensual() || null : null,
      muestras: neg ? $('muestras').value : '', envio: envio(), fecha: neg ? '' : $('fecha').value, comuna, direccion: dir,
      invitados: invitados(), modalidad: m.nombre + (c.mayor ? ' (por mayor)' : ''), pizzas: n, sabores, total, neto: c.neto || null, iva: c.iva || null, horno: conHorno, horario: $('horario').value, comentarios: coment
    });
    $('send').disabled = false;

    $('q-done-title').textContent = recibido ? '¡Recibimos tu cotización!' : '¡Tu cotización está lista!';
    $('q-done-text').textContent = recibido
      ? 'Te contactaremos para agendar una llamada y afinar cantidades, sabores y logística. Si quieres adelantarte, escríbenos por WhatsApp con el resumen.'
      : 'Último paso: envíanos el resumen por WhatsApp y agendamos una llamada para afinar cantidades, sabores y logística.';
    $('q-done-wsp').href = `https://wa.me/${R.whatsapp}?text=${encodeURIComponent(msg)}`;
    $('send').hidden = true;
    $('q-done').hidden = false;
    $('q-done').scrollIntoView({ behavior: 'smooth', block: 'center' });
  });

  /* ── Inicio ── */
  if (!qty()) autoQty();
  repartir();
  actualizar();
})();
