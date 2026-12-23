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
  let compraTouched = false;

  const modalidad = () => document.querySelector('input[name="modalidad"]:checked').value;
  const modoSabores = () => document.querySelector('input[name="flv-mode"]:checked').value;
  const M = () => R.modalidades[modalidad()];
  // Tipo de compra de las pizzas selladas: 'constante' (40 o más por semana o mes) u 'ocasional'. Define el precio.
  // Un negocio que declara menos de 40 pizzas al mes no alcanza la compra constante.
  const pocasAlMes = () => esNegocio() && mensual() > 0 && mensual() < R.porMayor.minimo;
  const compraElegida = () => document.querySelector('input[name="compra"]:checked').value;
  const compra = () => pocasAlMes() ? 'ocasional' : compraElegida();
  const marcarCompra = v => { document.querySelector(`input[name="compra"][value="${v}"]`).checked = true; };
  const compraTxt = () => compra() === 'constante' ? 'Compra constante (semanal o mensual)' : 'Compra ocasional';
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
  if (['constante', 'ocasional'].includes(params.get('compra'))) { marcarCompra(params.get('compra')); compraTouched = true; }
  // Sin elección previa: un negocio parte como compra constante y un evento, como ocasional.
  const autoCompra = () => { if (!compraTouched) marcarCompra(esNegocio() ? 'constante' : 'ocasional'); };
  autoCompra();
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
        ? `${compraTxt()}: <strong>${R.formatCLP(pm[compra()])} + IVA c/u</strong> (${R.formatCLP(pm[compra()] * (1 + pm.iva))} con IVA), desde ${pm.minimo} pizzas. Cada pizza rinde 6 porciones.` +
          (compraElegida() === 'constante' && pocasAlMes() ? ` <strong>Ojo:</strong> la compra constante es desde ${pm.minimo} pizzas al mes; con menos, calculamos como compra ocasional.` : '')
        : `Para compras de negocio te recomendamos pizzas selladas: si compras ${pm.minimo} o más cada semana o cada mes, pagas ${R.formatCLP(pm.constante)} + IVA c/u.`;
      return 0;
    }
    if (!inv) {
      box.innerHTML = `Pide la cantidad de pizzas que quieras, desde ${minimo()}: no necesitas calcular por persona. Cada pizza de 14×34 cm rinde ≈6 porciones.`;
      return 0;
    }
    const reco = R.recomendar(inv);
    const sugerida = Math.max(reco, minimo());
    box.innerHTML = `Como referencia, para <strong>${inv} personas</strong> sugerimos <strong>${reco} pizzas</strong> (≈ ${reco * R.porcionesPorPizza} porciones). Puedes pedir la cantidad que quieras.` +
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

  /* ── Resumen ── */
  function ocultarConfirmacion() {
    $('q-done').hidden = true;
    $('send').hidden = false;
  }

  // Despacho en las comunas de R.comunasEnvio: incluido en compra constante y R.despacho + IVA en compra ocasional.
  // En el resto de la RM, y con servicios, a cotizar.
  const enSectorOriente = () => { const c = R.normalizar($('comuna').value); return !!c && R.comunasEnvio.some(x => R.normalizar(x) === c); };
  const despacho = () => modalidad() === 'selladas' && compra() === 'ocasional' && enSectorOriente() ? R.despacho : 0;
  const envio = () => {
    if (!$('comuna').value.trim()) return '';
    if (modalidad() !== 'selladas' || !enSectorOriente()) return 'A cotizar';
    return despacho() ? `${R.formatCLP(R.despacho)} + IVA` : 'Incluido';
  };

  function actualizar() {
    const m = M();
    const neg = esNegocio();
    $('fecha-wrap').hidden = $('inv-wrap').hidden = $('r-fecha-row').hidden = $('r-inv-row').hidden = neg;
    ['negocio-wrap', 'mensual-wrap', 'muestras-wrap', 'r-negocio-row', 'r-mensual-row', 'r-muestras-row'].forEach(id => { $(id).hidden = !neg; });
    $('horno-wrap').hidden = $('compra-wrap').hidden = modalidad() !== 'selladas';
    $('r-horno-row').hidden = !(modalidad() === 'selladas' && $('horno').checked);

    recomendacion();
    validarCantidad();
    estadoSabores();

    const n = qtyEfectiva();
    const c = R.cotizar(modalidad(), n, compra(), despacho());
    // Con servicios no hay precio publicado: el resumen dice «A cotizar».
    ['r-precio-row', 'r-neto-row', 'r-iva-row', 'r-pay'].forEach(id => { $(id).hidden = !!c.aCotizar; });
    $('r-serv-row').hidden = !c.aCotizar;
    $('r-mod').textContent = c.aCotizar ? m.corto : 'Pizzas selladas · compra ' + compra();
    $('r-evento').textContent = $('tipo').value || '—';
    $('r-fecha').textContent = fmtFecha($('fecha').value) || '—';
    $('r-comuna').textContent = $('comuna').value.trim() || '—';
    $('r-inv').textContent = invitados() ? `${invitados()} personas` : '—';
    $('r-negocio').textContent = $('negocio').value.trim() || '—';
    $('r-mensual').textContent = mensual() ? `${mensual()} pizzas` : '—';
    $('r-muestras').textContent = $('muestras').value;
    $('r-envio').textContent = envio() || 'Según comuna';
    $('r-qty').textContent = `${n} pizzas · ≈${n * R.porcionesPorPizza} porciones`;
    $('r-total').textContent = $('m-total').textContent = c.aCotizar ? 'A cotizar' : R.formatCLP(c.total);
    $('r-total-sub').textContent = m.incluye + (modalidad() === 'selladas' && $('horno').checked ? ' · + horno a cotizar' : '') +
      (modalidad() === 'selladas' && (!envio() || envio() === 'A cotizar') ? ' · no incluye despacho' : '');
    if (c.aCotizar) return;
    $('r-precio').textContent = c.precioTxt;
    $('r-neto').textContent = R.formatCLP(c.neto);
    $('r-iva').textContent = R.formatCLP(c.iva);
    $('r-ant').textContent = R.formatCLP(c.total * R.anticipo);
    $('r-saldo').textContent = R.formatCLP(c.total * (1 - R.anticipo));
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
  document.querySelectorAll('input[name="compra"]').forEach(r => r.addEventListener('change', () => { compraTouched = true; actualizar(); }));
  $('tipo').addEventListener('change', () => {
    autoCompra();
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
    const c = R.cotizar(modalidad(), n, compra(), despacho());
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
      `🔥 *Modalidad:* ${m.nombre}`,
      c.aCotizar ? '👨‍🍳 *Servicios:* pizzero, horno, gas y garzón (a cotizar)' : `🔁 *Tipo de compra:* ${compraTxt()}`,
      modalidad() === 'selladas' ? `♨️ *Horno:* ${conHorno ? 'Necesito que me faciliten horno(s)' : 'No necesito'}` : null,
      `🍕 *Pizzas:* ${n} (≈${n * R.porcionesPorPizza} porciones)`,
      `🧾 *Sabores:* ${sabores}`, '',
      ...(c.aCotizar ? ['💰 *Total:* a cotizar'] : [
        `💵 *Precio por pizza:* ${c.precioTxt}`,
        `🧮 *Neto:* ${R.formatCLP(c.neto)} + IVA ${R.formatCLP(c.iva)}`,
        `💰 *Total referencial con IVA:* ${R.formatCLP(c.total)}${conHorno ? ' + horno a cotizar' : ''}${envio() === 'A cotizar' ? ' + despacho a cotizar' : ''}`,
        `💳 *Anticipo 40%:* ${R.formatCLP(c.total * R.anticipo)}`]), '',
      `☎️ *Prefiero que me llamen:* ${$('horario').value}`,
      coment ? `📝 *Comentarios:* ${coment}` : null, '',
      c.aCotizar ? '_Quiero que me coticen los servicios para mi evento._' : '_Precio referencial. Agendaremos una llamada para revisar los detalles._'
    ].filter(l => l !== null).join(NL);

    $('send').disabled = true;
    const recibido = await R.enviarFormulario({
      nombre, whatsapp: tel, email, tipo: $('tipo').value, negocio: neg ? negocio : '', pizzasAlMes: neg ? mensual() || null : null,
      muestras: neg ? $('muestras').value : '', envio: envio(), fecha: neg ? '' : $('fecha').value, comuna, direccion: dir,
      invitados: invitados(), modalidad: m.nombre + (c.aCotizar ? ' (a cotizar)' : ' (compra ' + compra() + ')'), pizzas: n, sabores, total: c.total || null, neto: c.neto || null, iva: c.iva || null, horno: conHorno, horario: $('horario').value, comentarios: coment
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
