import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

print("Original html length:", len(html))

# -------------------------------------------------------------
# 1. CSS UPDATES: .video-stage, .select-modern, upload manager
# -------------------------------------------------------------
css_addons = """
/* Video Stage Perfect Alignment */
.video-stage {
  position: relative;
  display: inline-block;
  line-height: 0;
  max-height: 62vh;
  max-width: 100%;
  margin: 0 auto;
}
.video-stage video {
  display: block;
  max-height: 62vh;
  max-width: 100%;
  width: auto;
  height: auto;
  object-fit: contain;
  border-radius: 8px;
}
.video-stage canvas {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}
.select-modern {
  background: #FFFFFF;
  border: 1px solid var(--bd);
  color: var(--tx);
  border-radius: 12px;
  padding: 8px 12px;
  font-size: 13px;
  font-weight: 700;
  font-family: inherit;
  width: 100%;
  cursor: pointer;
  transition: all 0.2s;
  box-shadow: 0 1px 2px rgba(0,0,0,0.04);
}
.select-modern:focus {
  outline: none;
  border-color: #0F1412;
  box-shadow: 0 0 0 2px rgba(210,255,40,0.3);
}

/* Uploaded Videos Staging Manager */
.upload-manager-card {
  background: #FFFFFF;
  border: 1px solid var(--bd);
  border-radius: 16px;
  padding: 14px 16px;
  margin: 12px 0;
  box-shadow: 0 4px 12px rgba(0,0,0,0.03);
  animation: fadeIn 0.25s ease;
}
.upload-manager-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid #EEF2EB;
}
.upload-manager-title {
  font-size: 12px;
  font-weight: 800;
  color: #0F1412;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  display: flex;
  align-items: center;
  gap: 6px;
}
.upload-video-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  background: #F4F6F1;
  border: 1px solid #E2E8DD;
  border-radius: 12px;
  padding: 10px 12px;
  margin-bottom: 8px;
}
.upload-video-info {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
  flex: 1;
}
.upload-video-badge {
  background: #0F1412;
  color: #FFFFFF;
  font-size: 10px;
  font-weight: 800;
  padding: 4px 8px;
  border-radius: 6px;
  white-space: nowrap;
}
.upload-video-badge.face { background: #0284c7; }
.upload-video-badge.dtl { background: #059669; }
.upload-video-badge.impact { background: #d97706; }
.upload-video-name {
  font-size: 13px;
  font-weight: 700;
  color: #0F1412;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.upload-role-select {
  background: #FFFFFF;
  border: 1px solid var(--bd);
  color: var(--tx);
  border-radius: 8px;
  padding: 6px 10px;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
}
.upload-btn-del {
  background: none;
  border: none;
  color: var(--mu);
  font-size: 16px;
  cursor: pointer;
  padding: 4px 8px;
  border-radius: 6px;
}
.upload-btn-del:hover {
  color: #ef4444;
  background: rgba(239,68,68,0.1);
}
"""

if '.video-stage {' not in html:
    html = html.replace('</style>', css_addons + '\n</style>', 1)
    print("Added video stage and upload manager CSS")

# -------------------------------------------------------------
# 2. MARKUP: PALO & ENCUADRE DESPLEGABLES & VIDEO STAGE
# -------------------------------------------------------------

# Replace club selection & hidden camera with clean modern 3-column setup row
old_setup_pattern = r'<!-- Club Selection -->\s*<div>\s*<span[^>]*>PALO UTILIZADO</span>.*?<!-- Hidden Camera Selector for compatibility -->\s*<label id="lbl-camera" hidden>.*?</label>'

new_setup_markup = """<!-- Club & Camera Angle Selection (Visible & Modern) -->
      <div>
        <span style="font-size:11px;color:var(--mu);display:block;margin-bottom:4px;font-weight:600">PALO UTILIZADO</span>
        <select id="club" class="select-modern" onchange="recalcFlight(); updateSetupSummary();">
          <optgroup label="Maderas">
            <option value="Driver">Driver (10.5°)</option>
            <option value="3W">Madera 3 (15°)</option>
            <option value="5W">Madera 5 (18°)</option>
            <option value="7W">Madera 7 (21°)</option>
          </optgroup>
          <optgroup label="Híbridos">
            <option value="3H">Híbrido 3 (19°)</option>
            <option value="4H">Híbrido 4 (22°)</option>
            <option value="5H">Híbrido 5 (25°)</option>
          </optgroup>
          <optgroup label="Hierros">
            <option value="3I">Hierro 3 (20°)</option>
            <option value="4I">Hierro 4 (23°)</option>
            <option value="5I">Hierro 5 (26°)</option>
            <option value="6I">Hierro 6 (30°)</option>
            <option value="7I">Hierro 7 (34°)</option>
            <option value="8I" selected>Hierro 8 (38°)</option>
            <option value="9I">Hierro 9 (42°)</option>
          </optgroup>
          <optgroup label="Wedges">
            <option value="PW">Pitching Wedge (PW 46°)</option>
            <option value="GW">Gap Wedge (GW 50°)</option>
            <option value="SW">Sand Wedge (SW 56°)</option>
            <option value="LW">Lob Wedge (LW 60°)</option>
          </optgroup>
          <optgroup label="Putter">
            <option value="Putter">Putter</option>
          </optgroup>
        </select>
      </div>

      <!-- Camera Angle Selector (Now Visible & Clear) -->
      <div>
        <span style="font-size:11px;color:var(--mu);display:block;margin-bottom:4px;font-weight:600">ENCUADRE DE CÁMARA</span>
        <select id="view" class="select-modern" onchange="onManualViewChange()">
          <option value="auto" selected>⚡ Auto-detectar encuadre</option>
          <option value="face">👤 Frente al jugador (Face-on)</option>
          <option value="dtl">🏌️ Línea de Tiro / Atrás (DTL)</option>
          <option value="impact">🎯 Impacto a ras de suelo (Golfboy)</option>
        </select>
      </div>
    </div>
    <label id="lbl-camera" hidden></label>"""

if re.search(old_setup_pattern, html, re.DOTALL):
    html = re.sub(old_setup_pattern, new_setup_markup, html, flags=re.DOTALL)
    print("Replaced club and camera selector with modern visible dropdowns")
else:
    print("Notice: old_setup_pattern not matched via regex, trying alternative replacement")

# -------------------------------------------------------------
# 3. MARKUP: VIDEO STAGE WRAPPER INSIDE .vw
# -------------------------------------------------------------
old_vw_markup = """      <div class="vw">
        <video id="vid" playsinline muted></video>
        <canvas id="cv"></canvas>
        <div id="ph" hidden></div>"""

new_vw_markup = """      <div class="vw">
        <div class="video-stage" id="v-stage">
          <video id="vid" playsinline muted></video>
          <canvas id="cv"></canvas>
          <div id="ph" hidden></div>
        </div>"""

if old_vw_markup in html:
    html = html.replace(old_vw_markup, new_vw_markup)
    print("Updated .vw to use .video-stage wrapper")
else:
    print("Notice: old_vw_markup not found exactly")

# -------------------------------------------------------------
# 4. MARKUP: UPLOADED VIDEOS MANAGER CARD
# -------------------------------------------------------------
old_multi_card = r'<div id="multi-selected-card"[^>]*>.*?</div>\s*</div>\s*</div>'
# Let's inspect multi-selected-card exact block
idx_m = html.find('id="multi-selected-card"')
if idx_m != -1:
    end_m = html.find('<!-- Links under dropzone -->', idx_m)
    if end_m == -1:
        end_m = html.find('📷 Guía de encuadre', idx_m)
    if end_m != -1:
        # replace the multi card area with our new Uploaded Videos Manager component
        new_manager_markup = """<!-- Uploaded Videos Staging Manager -->
    <div id="upload-manager-box" class="upload-manager-card" hidden>
      <div class="upload-manager-header">
        <span class="upload-manager-title" id="upload-manager-title">
          <svg class="icon-svg sm ok" viewBox="0 0 24 24"><polyline points="20 6 9 17 4 12"/></svg>
          <span id="upload-manager-count-text">1 Vídeo cargado</span>
        </span>
        <button type="button" onclick="resetUpload()" style="font-size:11px;background:none;border:none;color:var(--mu);cursor:pointer;font-weight:700">✕ Quitar todo</button>
      </div>

      <!-- Video Items Container -->
      <div id="upload-video-list"></div>

      <!-- Add secondary camera button -->
      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:10px;padding-top:8px;border-top:1px dashed #E2E8DD">
        <label style="font-size:12px;color:#0F1412;cursor:pointer;font-weight:700;display:inline-flex;align-items:center;gap:6px">
          <svg class="icon-svg sm" viewBox="0 0 24 24"><line x1="12" y1="5" x2="12" y2="19"/><line x1="5" y1="12" x2="19" y2="12"/></svg>
          <span>Añadir otra cámara (DTL / Frente / Impacto)</span>
          <input type="file" accept="video/*" multiple hidden onchange="handleAppendUpload(this.files)">
        </label>
        <span style="font-size:11px;color:var(--mu)" id="upload-tip-text">Revisa el rol asignado a cada vídeo antes de analizar</span>
      </div>
    </div>

    <!-- Hidden fallback for legacy multi-selected-card references -->
    <div id="multi-selected-card" hidden>
      <span id="multi-card-title"></span>
      <span id="badge-wrap-face" hidden><span id="dual-label-face"></span></span>
      <span id="badge-wrap-dtl" hidden><span id="dual-label-dtl"></span></span>
      <span id="badge-wrap-impact" hidden><span id="dual-label-impact"></span></span>
    </div>

    """
        html = html[:idx_m-38] + new_manager_markup + html[end_m:]
        print("Replaced multi-selected-card with Uploaded Videos Staging Manager")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("HTML structure updated successfully!")
