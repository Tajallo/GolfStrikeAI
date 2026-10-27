import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Read index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# 1. Define modern SVG CSS styles
svg_css = """
/* ==========================================================================
   MINIMALIST VECTOR ICON SYSTEM (TrackMan / Argon Style)
   ========================================================================== */
.icon-svg {
  display: inline-block;
  width: 1.1em;
  height: 1.1em;
  stroke-width: 1.8;
  stroke: currentColor;
  fill: none;
  stroke-linecap: round;
  stroke-linejoin: round;
  vertical-align: -0.18em;
  flex-shrink: 0;
  transition: transform 0.15s ease, stroke 0.15s ease;
}
.icon-svg.sm { width: 14px; height: 14px; stroke-width: 1.8; }
.icon-svg.md { width: 17px; height: 17px; stroke-width: 1.8; }
.icon-svg.lg { width: 22px; height: 22px; stroke-width: 1.7; }
.icon-svg.xl { width: 28px; height: 28px; stroke-width: 1.6; }
.icon-svg.lime { stroke: var(--lime); }
.icon-svg.ok { stroke: var(--ok); }
.icon-svg.warn { stroke: var(--warn); }
.icon-svg.bad { stroke: var(--bad); }

.dropzone-icon .icon-svg {
  width: 26px;
  height: 26px;
  stroke: #0F1412;
  stroke-width: 1.8;
  vertical-align: 0;
}
.brand-logo-icon .icon-svg {
  width: 16px;
  height: 16px;
  stroke: var(--lime);
  fill: var(--lime);
  vertical-align: 0;
}
"""

if '.icon-svg {' not in html:
    html = html.replace('</style>', svg_css + '\n</style>', 1)
    print("Added .icon-svg CSS styles")

# 2. Add Lucide script as backup in <head> if needed
if 'lucide.min.js' not in html:
    html = html.replace('</head>', '  <script src="https://cdn.jsdelivr.net/npm/lucide@0.460.0/dist/umd/lucide.min.js" defer></script>\n</head>', 1)
    print("Added Lucide CDN script to <head>")

# 3. Targeted replacements for static markup
replacements = [
    # Brand logo
    (
        '<div class="brand-logo-icon">⚡</div>',
        '<div class="brand-logo-icon"><svg class="icon-svg" viewBox="0 0 24 24"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg></div>'
    ),
    # Credits pill
    (
        '🪙 <b id="credit-count">3</b>',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="stroke:currentColor;fill:none;vertical-align:-0.15em;margin-right:2px"><circle cx="8" cy="8" r="6"/><path d="M18 10a6 6 0 1 1-6 6"/></svg><b id="credit-count">3</b>'
    ),
    # Sync cloud banner
    (
        '<span style="font-size:16px">☁️</span>',
        '<svg class="icon-svg md" viewBox="0 0 24 24"><path d="M17.5 19H9a7 7 0 1 1 6.71-9h1.79a4.5 4.5 0 1 1 0 9Z"/></svg>'
    ),
    # Studio pills
    (
        '<span>🟢</span> 01. Auto-Record',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="3" fill="var(--ok)" stroke="none"/></svg> 01. Auto-Record'
    ),
    (
        '<span>⚙️</span> 02. Calibración 240fps',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><path d="M4 21v-7M4 10V3M12 21v-9M12 8V3M20 21v-5M20 12V3M2 14h4M10 8h4M18 16h4"/></svg> 02. Calibración 240fps'
    ),
    (
        '<span>🎞️</span> 03. Tira de Fotos',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M7 3v18M17 3v18M3 7.5h4M3 12h4M3 16.5h4M17 7.5h4M17 12h4M17 16.5h4"/></svg> 03. Tira de Fotos'
    ),
    (
        '<span>🏆</span> 04. Comparar con Pros',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M12 3v18"/></svg> 04. Comparar con Pros'
    ),
    (
        '<span>📤</span> 05. Compartir Ficha',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><path d="M4 12v8a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-8M16 6l-4-4-4 4M12 2v13"/></svg> 05. Compartir Ficha'
    ),
    # Overflow menu icons
    (
        '<span>🌐</span>',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><circle cx="12" cy="12" r="10"/><path d="M12 2a14.5 14.5 0 0 0 0 20M12 2a14.5 14.5 0 0 1 0 20M2 12h20"/></svg>'
    ),
    (
        '<span>📷</span>',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/></svg>'
    ),
    (
        '<span>📱</span>',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/></svg>'
    ),
    # Hand preset buttons
    (
        '🏌️ Zurdo (L)',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><circle cx="9" cy="6" r="2.5"/><path d="m14 19-3-6-4 2-2-4M14 13l2-6-3-2"/></svg>Zurdo (L)'
    ),
    (
        '🏌️‍♂️ Diestro (R)',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><circle cx="15" cy="6" r="2.5"/><path d="m10 19 3-6 4 2 2-4M10 13l-2-6 3-2"/></svg>Diestro (R)'
    ),
    # Dropzone central icon (previously cartoon 📹)
    (
        '<div class="dropzone-icon">📹</div>',
        '<div class="dropzone-icon"><svg class="icon-svg xl" viewBox="0 0 24 24"><polygon points="23 7 16 12 23 17 23 7"/><rect width="14" height="14" x="1" y="5" rx="2" ry="2"/></svg></div>'
    ),
    # Action tiles under dropzone
    (
        '<span>📸 Grabar Swing</span>',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/></svg><span>Grabar Swing</span>'
    ),
    (
        '<span>📁 Elegir Vídeo(s)</span>',
        '<svg class="icon-svg sm" viewBox="0 0 24 24"><path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/></svg><span>Elegir Vídeo(s)</span>'
    ),
    (
        '<span>⚡ Probar con Swing Demo</span>',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="stroke:var(--lime)"><polygon points="6 3 20 12 6 21 6 3" fill="var(--lime)"/></svg><span>Probar con Swing Demo</span>'
    ),
    # Links under dropzone
    (
        '📷 Guía de encuadre (DTL vs Frente)',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M9 3v18M3 9h18"/></svg>Guía de encuadre (DTL vs Frente)'
    ),
    (
        '📱 ¿Cómo sincronizar 2-3 móviles?',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/></svg>¿Cómo sincronizar 2-3 móviles?'
    ),
    # Main analyze button
    (
        '⚡ Analizar swing con IA',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="stroke-width:2.2;margin-right:5px"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>Analizar swing con IA'
    ),
    (
        '⚡ Analizar Multi-Cámara 3D',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="stroke-width:2.2;margin-right:5px"><path d="m12 3-1.912 5.813a2 2 0 0 1-1.275 1.275L3 12l5.813 1.912a2 2 0 0 1 1.275 1.275L12 21l1.912-5.813a2 2 0 0 1 1.275-1.275L21 12l-5.813-1.912a2 2 0 0 1-1.275-1.275L12 3Z"/></svg>Analizar Multi-Cámara 3D'
    ),
    # Camera switcher buttons
    (
        '>👤 Frente</button>',
        '><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>Frente</button>'
    ),
    (
        '>🏌️ Atrás (DTL)</button>',
        '><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><circle cx="12" cy="12" r="9"/><path d="m10 8 4 4-4 4"/></svg>Atrás (DTL)</button>'
    ),
    (
        '>🎯 Impacto (Golfboy)</button>',
        '><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="3" fill="var(--lime)"/></svg>Impacto (Golfboy)</button>'
    ),
    # Player viewport overlay dock
    (
        '>🦴 Esqueleto</button>',
        '><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:3px"><circle cx="12" cy="5" r="2"/><path d="M12 7v6M8 10l4-1 4 1M7 21l3-5 2 2 2-2 3 5"/></svg>Esqueleto</button>'
    ),
    (
        '>✋ Manos</button>',
        '><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:3px"><path d="M18 11V6a2 2 0 0 0-4 0v5M14 10V4a2 2 0 0 0-4 0v6M10 10.5V6a2 2 0 0 0-4 0v8"/><path d="M18 8a2 2 0 1 1 4 0v6a8 8 0 0 1-8 8h-2c-2.8 0-4.5-.86-5.99-2.34l-3.6-3.6a2 2 0 0 1 2.83-2.82L7 15"/></svg>Manos</button>'
    ),
    (
        '>🚀 Bola</button>',
        '><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:3px"><circle cx="12" cy="12" r="6"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4"/></svg>Bola</button>'
    ),
    (
        '>📐 Guías</button>',
        '><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:3px"><path d="M3 21h18M3 3v18M7 7h10M7 12h10M7 17h10"/></svg>Guías</button>'
    ),
    (
        '>🏆 Pro</button>',
        '><svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:3px"><path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6M18 9h1.5a2.5 2.5 0 0 0 0-5H18M4 22h16M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22M18 2H6v7a6 6 0 0 0 12 0V2Z"/></svg>Pro</button>'
    ),
    # Key points dock
    (
        '<span>📍 Fijar Top aquí</span>',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" x2="4" y1="22" y2="15"/></svg><span>Fijar Top</span>'
    ),
    (
        '<span>⚡ Fijar Impacto aquí</span>',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><circle cx="12" cy="12" r="10"/><line x1="12" x2="12" y1="2" y2="6"/><line x1="12" x2="12" y1="18" y2="22"/><line x1="2" x2="6" y1="12" y2="12"/><line x1="18" x2="22" y1="12" y2="12"/></svg><span>Fijar Impacto</span>'
    ),
    (
        '<span>🎯 Calibración de Puntos Clave:</span>',
        '<span style="font-weight:700;color:var(--tx)">Calibración de Fases:</span>'
    ),
    # Analysis tabs
    (
        '📊 Radar OLED',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:5px"><path d="M22 12h-4l-3 9L9 3l-3 9H2"/></svg>Radar OLED'
    ),
    (
        '🦴 Biomecánica & IA',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:5px"><circle cx="12" cy="5" r="2"/><path d="M12 7v6M8 10l4-1 4 1M7 21l3-5 2 2 2-2 3 5"/></svg>Biomecánica & IA'
    ),
    (
        '🎞️ Tira de Fotos',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:5px"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M7 3v18M17 3v18M3 7.5h4M3 12h4M3 16.5h4M17 7.5h4M17 12h4M17 16.5h4"/></svg>Tira de Fotos'
    ),
    (
        '🏆 Comparar Pro',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:5px"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M12 3v18"/></svg>Comparar Pro'
    ),
    # Post analysis buttons
    (
        '💾 Guardar Sesión',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/><polyline points="17 21 17 13 7 13 7 21"/><polyline points="7 3 7 8 15 8"/></svg>Guardar Sesión'
    ),
    (
        '🔄 Nuevo Análisis',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M21 12a9 9 0 0 0-9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5M3 12a9 9 0 0 0 9 9 9.75 9.75 0 0 0 6.74-2.74L21 16"/><path d="M16 21h5v-5"/></svg>Nuevo Análisis'
    ),
    (
        '📥 Descargar Vídeo MP4',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/></svg>Descargar Vídeo MP4'
    ),
    (
        '📤 Ficha Instagram',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>Ficha Instagram'
    ),
    # Modals titles
    (
        '<span>⚡</span> Iniciar Sesión en GolfStrike AI',
        '<svg class="icon-svg md" viewBox="0 0 24 24" style="stroke:var(--lime);fill:var(--lime);margin-right:6px"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>Iniciar Sesión en GolfStrike AI'
    ),
    (
        '<span>🎞️</span> Tira de Fotogramas Clave HD',
        '<svg class="icon-svg md" viewBox="0 0 24 24" style="margin-right:6px"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M7 3v18M17 3v18M3 7.5h4M3 12h4M3 16.5h4M17 7.5h4M17 12h4M17 16.5h4"/></svg>Tira de Fotogramas Clave HD'
    ),
    (
        '<span>🏆</span> Comparador Pro Tour',
        '<svg class="icon-svg md" viewBox="0 0 24 24" style="margin-right:6px"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M12 3v18"/></svg>Comparador Pro Tour'
    ),
    (
        '<span>📤</span> Ficha para Instagram Stories',
        '<svg class="icon-svg md" viewBox="0 0 24 24" style="margin-right:6px"><rect width="20" height="20" x="2" y="2" rx="5" ry="5"/><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"/><line x1="17.5" x2="17.51" y1="6.5" y2="6.5"/></svg>Ficha para Instagram Stories'
    ),
    (
        '🪙 Comprar créditos de análisis IA',
        '<svg class="icon-svg md" viewBox="0 0 24 24" style="stroke:var(--lime);margin-right:6px"><circle cx="8" cy="8" r="6"/><path d="M18 10a6 6 0 1 1-6 6"/></svg>Comprar créditos de análisis IA'
    ),
    (
        '📷 Guía de Encuadre para Máxima Fiabilidad',
        '<svg class="icon-svg md" viewBox="0 0 24 24" style="margin-right:6px"><path d="M14.5 4h-5L7 7H4a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2V9a2 2 0 0 0-2-2h-3l-2.5-3z"/><circle cx="12" cy="13" r="3"/></svg>Guía de Encuadre para Máxima Fiabilidad'
    ),
    (
        '📱 Grabar y Subir con 2 o 3 Móviles a la vez',
        '<svg class="icon-svg md" viewBox="0 0 24 24" style="margin-right:6px"><rect width="14" height="20" x="5" y="2" rx="2" ry="2"/><path d="M12 18h.01"/></svg>Grabar y Subir con 2 o 3 Móviles a la vez'
    ),
    (
        '🎯 Calibración Espacial de Bola y Escala',
        '<svg class="icon-svg md" viewBox="0 0 24 24" style="margin-right:6px"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>Calibración Espacial de Bola y Escala'
    ),
    (
        '📥 Descargar Tira de Fotos',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/></svg>Descargar Tira de Fotos'
    ),
    (
        '📥 Guardar Imagen',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/></svg>Guardar Imagen'
    ),
    (
        '💬 Enviar WhatsApp',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>Enviar WhatsApp'
    ),
    (
        'Ver en grande 🔍',
        'Ver en grande <svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-left:3px"><circle cx="11" cy="11" r="8"/><line x1="21" x2="16.65" y1="21" y2="16.65"/></svg>'
    ),
    (
        '🎞️ Generar y Descargar Tira de Fotos',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M7 3v18M17 3v18M3 7.5h4M3 12h4M3 16.5h4M17 7.5h4M17 12h4M17 16.5h4"/></svg>Generar y Descargar Tira de Fotos'
    ),
    (
        '🏆 Abrir Comparador Pro Tour',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><rect width="18" height="18" x="3" y="3" rx="2"/><path d="M12 3v18"/></svg>Abrir Comparador Pro Tour'
    ),
    (
        '🎯 Calibrar bola',
        '<svg class="icon-svg sm" viewBox="0 0 24 24" style="margin-right:4px"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>Calibrar bola'
    ),
]

replaced_count = 0
for old, new in replacements:
    if old in html:
        html = html.replace(old, new)
        replaced_count += 1
    else:
        print(f"Notice: pattern not found: {old[:40]}...")

print(f"Applied {replaced_count} of {len(replacements)} static replacements")

# 4. JavaScript dynamic string cleanups (remove cartoon emojis from alerts, labels, etc.)
js_replacements = [
    # delta label
    ("deltaLabel.textContent = '⚡ IMPACTO (0.00s)';", "deltaLabel.textContent = '● IMPACTO (0.00s)';"),
    ("deltaLabel.textContent = `⏱ ${(deltaSec).toFixed(2)}s a impacto`;", "deltaLabel.textContent = `T -${(Math.abs(deltaSec)).toFixed(2)}s a impacto`;"),
    ("deltaLabel.textContent = `⏱ +${(deltaSec).toFixed(2)}s follow-through`;", "deltaLabel.textContent = `T +${(deltaSec).toFixed(2)}s follow-through`;"),
    # status pills
    ("if (st === 'ok') return '<span class=\"m-status-pill ok\">✓ En Rango Tour</span>';",
     "if (st === 'ok') return '<span class=\"m-status-pill ok\"><svg class=\"icon-svg sm ok\" viewBox=\"0 0 24 24\"><polyline points=\"20 6 9 17 4 12\"/></svg> En Rango Tour</span>';"),
    ("if (st === 'warn') return '<span class=\"m-status-pill warn\">⚠ Ajustar</span>';",
     "if (st === 'warn') return '<span class=\"m-status-pill warn\"><svg class=\"icon-svg sm warn\" viewBox=\"0 0 24 24\"><path d=\"m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3Z\"/><line x1=\"12\" x2=\"12\" y1=\"9\" y2=\"13\"/><line x1=\"12\" x2=\"12.01\" y1=\"17\" y2=\"17\"/></svg> Ajustar</span>';"),
    ("if (st === 'bad') return '<span class=\"m-status-pill bad\">✕ Desviación</span>';",
     "if (st === 'bad') return '<span class=\"m-status-pill bad\"><svg class=\"icon-svg sm bad\" viewBox=\"0 0 24 24\"><circle cx=\"12\" cy=\"12\" r=\"10\"/><line x1=\"15\" y1=\"9\" x2=\"9\" y2=\"15\"/><line x1=\"9\" y1=\"9\" x2=\"15\" y2=\"15\"/></svg> Desviación</span>';"),
    # Tip box icon
    ('<span class="m-tip-icon">💡</span>', '<span class="m-tip-icon"><svg class="icon-svg sm lime" viewBox="0 0 24 24"><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5M9 18h6M10 22h4"/></svg></span>'),
    # Diagnostic alert icon
    ("${c==='bad'?'🚨':c==='warn'?'⚠️':'✅'}", "${c==='bad'?'●':c==='warn'?'▲':'✓'}"),
    # summary tags
    ("${lefty() ? '🏌️ Zurdo' : '🏌️‍♂️ Diestro'}", "${lefty() ? 'Zurdo (L)' : 'Diestro (R)'}"),
    # toasts
    ("showToast('💾 Sesión guardada con éxito en el historial');", "showToast('Sesión guardada con éxito en el historial');"),
    ("showToast(k==='top'?`📍 Top fijado en frame ${frame()}`:`⚡ Impacto fijado en frame ${frame()}`);", "showToast(k==='top'?`Top fijado en frame ${frame()}`:`Impacto fijado en frame ${frame()}`);"),
    # dropzone dynamic text
    ("$('drop-main-title').textContent = '📹📹📹 Toca aquí para elegir tu(s) swing(s)';", "$('drop-main-title').textContent = 'Toca aquí para seleccionar tu(s) swing(s)';"),
    ("$('drop-main-title').textContent = '✓ ' + f.name;", "$('drop-main-title').textContent = 'Seleccionado: ' + f.name;"),
    ("$('drop-main-title').textContent = '✓ 2 Vídeos listos para análisis Dual';", "$('drop-main-title').textContent = '2 Vídeos listos para análisis Dual';"),
    ("$('drop-main-title').textContent = '✓ 3 Vídeos listos (Frente + Atrás + Impacto Golfboy)';", "$('drop-main-title').textContent = '3 Vídeos listos (Frente + Atrás + Impacto Golfboy)';"),
    ("$('go-dual').textContent = '⚡ Analizar las 2 Cámaras a la vez (Dual 3D)';", "$('go-dual').innerHTML = '<svg class=\"icon-svg sm\" viewBox=\"0 0 24 24\" style=\"margin-right:5px\"><polygon points=\"13 2 3 14 12 14 11 22 21 10 12 10 13 2\"/></svg>Analizar las 2 Cámaras (Dual 3D)';"),
    ("$('go-dual').textContent = '⚡ Analizar las 3 Cámaras a la vez (Triple 3D + Golfboy)';", "$('go-dual').innerHTML = '<svg class=\"icon-svg sm\" viewBox=\"0 0 24 24\" style=\"margin-right:5px\"><polygon points=\"13 2 3 14 12 14 11 22 21 10 12 10 13 2\"/></svg>Analizar 3 Cámaras (Triple 3D + Golfboy)';"),
    # Empty history
    ("⛳ Aún no has guardado sesiones.", "Aún no has guardado sesiones."),
]

js_count = 0
for old, new in js_replacements:
    if old in html:
        html = html.replace(old, new)
        js_count += 1
    else:
        print(f"Notice JS: pattern not found: {old[:40]}...")

print(f"Applied {js_count} of {len(js_replacements)} JS replacements")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("index.html written successfully!")
