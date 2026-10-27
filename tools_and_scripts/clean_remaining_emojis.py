import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace modal close buttons:
close_svg = '<svg class="icon-svg sm" viewBox="0 0 24 24" style="stroke:currentColor"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>'
html = re.sub(r'(<button\b[^>]*onclick="close[^>]*>[^<]*)✕([^<]*</button>)', rf'\1{close_svg}\2', html)
html = html.replace('>✕</button>', f'>{close_svg}</button>')

second_pass = [
    # Summary setup tags
    ('🏌️ Zurdo · Palo:', 'Zurdo · Palo:'),
    ('🏌️‍♂️ Diestro · Palo:', 'Diestro · Palo:'),
    ('🏌️ Zurdo', 'Zurdo'),
    ('🏌️‍♂️ Diestro', 'Diestro'),
    ('✏️ Cambiar vídeo / opciones', '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M17 3a2.85 2.83 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5Z"/></svg>Cambiar vídeo / opciones'),
    ('🔄 Nuevo Swing', '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5M3 12a9 9 0 0 0 9 9 9.75 9.75 0 0 0 6.74-2.74L21 16"/><path d="M16 21h5v-5"/></svg>Nuevo Swing'),
    ('>🎯 Impacto 240fps</button>', '><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="3" fill="var(--lime)"/></svg>Impacto 240fps</button>'),
    (
        '<small style="color:var(--ok);font-size:10px;font-weight:700;display:block">👤 1. FRENTE (Face-on)</small>',
        '<small style="color:var(--ok);font-size:10px;font-weight:700;display:block"><svg class="icon-svg sm ok" viewBox="0 0 24 24" style="margin-right:3px"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>1. FRENTE (Face-on)</small>'
    ),
    (
        '<small style="color:var(--lead);font-size:10px;font-weight:700;display:block">🏌️ 2. ATRÁS (DTL)</small>',
        '<small style="color:var(--lead);font-size:10px;font-weight:700;display:block"><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:3px"><circle cx="12" cy="12" r="9"/><path d="m10 8 4 4-4 4"/></svg>2. ATRÁS (DTL)</small>'
    ),
    (
        '<small style="color:var(--lime);font-size:10px;font-weight:700;display:block">🎯 3. IMPACTO (Golfboy)</small>',
        '<small style="color:var(--lime);font-size:10px;font-weight:700;display:block"><svg class="icon-svg sm lime" viewBox="0 0 24 24" style="margin-right:3px"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="3" fill="var(--lime)"/></svg>3. IMPACTO (Golfboy)</small>'
    ),
    (
        '<b style="color:var(--ok);font-size:11px">👤 Frente</b>',
        '<b style="color:var(--ok);font-size:11px">Frente</b>'
    ),
    (
        '<b style="color:var(--lead);font-size:11px">🏌️ Atrás</b>',
        '<b style="color:var(--lead);font-size:11px">Atrás (DTL)</b>'
    ),
    (
        '<span id="impact-delta-label">⏱ 0.00s</span>',
        '<span id="impact-delta-label">T 0.00s</span>'
    ),
    (
        '<b style="color:var(--ok);font-size:13px">⚪ Bola Oficial Reglamentaria: 42,67 mm (1,68 pulg.)</b>',
        '<b style="color:var(--ok);font-size:13px">Bola Oficial Reglamentaria: 42,67 mm (1,68 pulg.)</b>'
    ),
    ('<option value="real" selected>⚪ Bola Real de Golf (Reglamentaria)</option>', '<option value="real" selected>Bola Real de Golf (Reglamentaria)</option>'),
    ('<option value="foam">🟡 Bola de Red / Espuma (Compensar a vuelo real)</option>', '<option value="foam">Bola de Red / Espuma (Compensar a vuelo real)</option>'),
    ('<option value="mat" selected>🟩 Alfombrilla de Prácticas (Mat)</option>', '<option value="mat" selected>Alfombrilla de Prácticas (Mat)</option>'),
    ('<option value="grass">🌿 Césped Natural (Fairway / Tee)</option>', '<option value="grass">Césped Natural (Fairway / Tee)</option>'),
    # Framing guide modal points
    ('📍 <b>Colocación:</b>', '<b style="color:var(--tx)">Posición:</b>'),
    ('⚠ <b>¡Ojo!:</b>', '<b style="color:var(--warn)">Atención:</b>'),
    ('📏 <b>Distancia y altura:</b>', '<b style="color:var(--tx)">Distancia y altura:</b>'),
    ('🎯 <b>Mide:</b>', '<b style="color:var(--lime)">Métricas clave:</b>'),
    ('📐 <b>Encuadre:</b>', '<b style="color:var(--tx)">Encuadre:</b>'),
    # Modal celebration
    (
        '<div style="font-size:42px;margin-bottom:10px">🎉</div>',
        '<div style="display:flex;justify-content:center;margin-bottom:14px"><div style="width:52px;height:52px;border-radius:50%;background:rgba(210,255,40,0.15);border:1px solid var(--lime);display:flex;align-items:center;justify-content:center"><svg class="icon-svg lg" viewBox="0 0 24 24" style="stroke:#0F1412;stroke-width:2.2"><polyline points="20 6 9 17 4 12"/></svg></div></div>'
    ),
    # Session list item emojis
    ('<span class="swing-time">⏱ ${(s.off+s.PH.im/FPS).toFixed(1)}s</span>', '<span class="swing-time">${(s.off+s.PH.im/FPS).toFixed(1)}s</span>'),
    ("<span class=\"swing-alerts\">${b ? '⚠️ ' + b : '✅ Checkpoints en rango Tour'}</span>", "<span class=\"swing-alerts\">${b ? '▲ ' + b : '✓ Rango Tour'}</span>"),
    ("<span>📊 <b>Tempo promedio de la sesión:</b> ${tm.toFixed(2)}:1</span>", "<span><b>Tempo promedio de la sesión:</b> ${tm.toFixed(2)}:1</span>"),
    ("<b>📅 ${s.d}</b>", "<b>${s.d}</b>"),
    ("${x.ok ? `<div class=\"m-target-chip\">🎯 Tour: <b>${x.ok[0]} a ${x.ok[1]} ${x.u}</b></div>` : '<div class=\"m-target-chip neutral\">Métrica de Referencia</div>'}",
     "${x.ok ? `<div class=\"m-target-chip\">Tour: <b>${x.ok[0]} a ${x.ok[1]} ${x.u}</b></div>` : '<div class=\"m-target-chip neutral\">Referencia</div>'}"),
    ("ctx.fillText('⛳ ' + flight.carry_m + 'm', carryX, groundY - 8);", "ctx.fillText(flight.carry_m + ' m', carryX, groundY - 8);"),
    ("LM.smash >= 1.44 ? '★ Excelente compresión'", "LM.smash >= 1.44 ? 'Excelente compresión'"),
    ("phase='★ IMPACTO ★'", "phase='IMPACTO'"),
    # Alert texts
    ("if (statusEl) statusEl.textContent = '⏳ Cargando swing de demostración (demo_swing.mp4)...';",
     "if (statusEl) statusEl.textContent = 'Cargando swing de demostración (demo_swing.mp4)...';"),
    ("if (statusEl) statusEl.textContent = '⚡ Swing de demostración cargado. Iniciando análisis...';",
     "if (statusEl) statusEl.textContent = 'Swing de demostración cargado. Analizando...';"),
    ("$('multi-card-title').textContent = '✓ 3 VÍDEOS DETECTADOS (SETUP TRIPLE PROFESIONAL)';",
     "$('multi-card-title').textContent = '3 VÍDEOS DETECTADOS (TRIPLE CÁMARA)';"),
    ("$('multi-card-title').textContent = '✓ 2 VÍDEOS DETECTADOS (MODO DUAL)';",
     "$('multi-card-title').textContent = '2 VÍDEOS DETECTADOS (DUAL 3D)';"),
    ("$('st').textContent = `✅ 3 cámaras listas:", "$('st').textContent = `3 cámaras listas:"),
    ("$('st').textContent = `✅ 2 cámaras listas:", "$('st').textContent = `2 cámaras listas:"),
    ("alert('📸 Tira de fotos exportada. Preparada para compartir con tu coach.');", "alert('Tira de fotos exportada con éxito.');"),
    ("alert('🖼️ Ficha de golpe guardada en formato imagen HD (1080x1920) para Stories de Instagram.');", "alert('Ficha de golpe exportada en alta definición.');"),
]

count = 0
for old, new in second_pass:
    if old in html:
        html = html.replace(old, new)
        count += 1
    else:
        print(f"Notice second pass: not found: {old[:40]}...")

print(f"Applied {count} of {len(second_pass)} second pass replacements")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Second pass complete! index.html saved.")
