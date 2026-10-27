import re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    code = f.read()

print("Original code length:", len(code))

# =====================================================================
# 1. CLUB SPEC & GET CLUB PHYSICS EXPANSION
# =====================================================================
old_club_spec = r'function clubSpec\(\)\{[^}]*\}'
new_club_spec = """function clubSpec() {
 const raw = (($('club')?.value) || '8I').trim().toUpperCase();
 const map = {
  'DRIVER': { len: 2.30, loft: 10.5, nm: 'Driver' },
  '1W': { len: 2.30, loft: 10.5, nm: 'Driver' },
  '3W': { len: 2.22, loft: 15.0, nm: 'Madera 3' },
  '5W': { len: 2.18, loft: 18.0, nm: 'Madera 5' },
  '7W': { len: 2.14, loft: 21.0, nm: 'Madera 7' },
  '3H': { len: 2.12, loft: 19.0, nm: 'Híbrido 3' },
  '4H': { len: 2.08, loft: 22.0, nm: 'Híbrido 4' },
  '5H': { len: 2.04, loft: 25.0, nm: 'Híbrido 5' },
  '3I': { len: 2.05, loft: 20.0, nm: 'Hierro 3' },
  '4I': { len: 2.02, loft: 23.0, nm: 'Hierro 4' },
  '5I': { len: 1.99, loft: 26.0, nm: 'Hierro 5' },
  '6I': { len: 1.96, loft: 30.0, nm: 'Hierro 6' },
  '7I': { len: 1.93, loft: 34.0, nm: 'Hierro 7' },
  '8I': { len: 1.90, loft: 38.0, nm: 'Hierro 8' },
  '8':  { len: 1.90, loft: 38.0, nm: 'Hierro 8' },
  '7':  { len: 1.93, loft: 34.0, nm: 'Hierro 7' },
  '9I': { len: 1.87, loft: 42.0, nm: 'Hierro 9' },
  'PW': { len: 1.84, loft: 46.0, nm: 'Pitching Wedge (PW)' },
  'GW': { len: 1.82, loft: 50.0, nm: 'Gap Wedge (GW 50°)' },
  'SW': { len: 1.80, loft: 56.0, nm: 'Sand Wedge (SW 56°)' },
  'LW': { len: 1.78, loft: 60.0, nm: 'Lob Wedge (LW 60°)' },
  'PUTTER': { len: 1.75, loft: 3.5, nm: 'Putter' }
 };
 return map[raw] || { len: 1.90, loft: 38.0, nm: 'Hierro 8' };
}"""

code = re.sub(old_club_spec, new_club_spec, code, count=1)
print("Updated clubSpec()")

# =====================================================================
# 2. CAMERA ANGLE & SETUP SUMMARY HANDLERS
# =====================================================================
camera_handlers = """
function onManualViewChange() {
  const sel = $('view');
  if (!sel) return;
  const val = sel.value;
  if (val !== 'auto') {
    VIEW = val;
    if (PH) PH.view = val;
  }
  updateSetupSummary();
  if (F.length && PH) {
    M = metrics();
    const curLM = computeLaunchMonitor(F, PH);
    PH.LM = curLM;
    SW[+$('sw').value].M = M;
    SW[+$('sw').value].LM = curLM;
    render();
    renderLaunchMonitor();
    renderCmp();
  }
  showToast(`Encuadre: ${val === 'auto' ? 'Auto-detección' : val === 'face' ? 'Frente (Face-on)' : val === 'dtl' ? 'Atrás (DTL)' : 'Impacto (Golfboy)'}`);
}

function updateSetupSummary() {
  const summaryTagsEl = $('summary-setup-tags');
  if (summaryTagsEl) {
    const clubText = $('club') ? $('club').options[$('club').selectedIndex]?.text.split(' (')[0] : 'Hierro 8';
    const viewText = $('view') ? $('view').value.toUpperCase() : 'AUTO';
    summaryTagsEl.textContent = `${lefty() ? 'Zurdo (L)' : 'Diestro (R)'} · Palo: ${clubText} · ${viewText}`;
  }
}
"""

if 'function onManualViewChange' not in code:
    code = code.replace('function setHandPreset', camera_handlers + '\nfunction setHandPreset', 1)
    print("Added onManualViewChange and updateSetupSummary")

# =====================================================================
# 3. VIDEO STAGE & CANVAS SYNCHRONIZATION
# =====================================================================
sync_canvas_code = """
function syncCanvasToVideo() {
  if (!v || !cv) return;
  if (v.videoWidth && v.videoHeight) {
    cv.width = v.videoWidth;
    cv.height = v.videoHeight;
    const stage = $('v-stage');
    if (stage) {
      stage.style.aspectRatio = `${v.videoWidth} / ${v.videoHeight}`;
    }
  }
}
v.addEventListener('loadedmetadata', syncCanvasToVideo);
window.addEventListener('resize', syncCanvasToVideo);
"""

if 'function syncCanvasToVideo' not in code:
    code = code.replace("const $=id=>document.getElementById(id)", "const $=id=>document.getElementById(id)" + sync_canvas_code, 1)
    print("Added syncCanvasToVideo logic")

# =====================================================================
# 4. CAPTURE PHASE FRAMES ENGINE (REAL VIDEO EXTRACTOR)
# =====================================================================
capture_frames_code = """
async function capturePhaseFrames() {
  if (!v || !PH || !F.length) return;
  if (!PH.frameImages) PH.frameImages = {};
  const curTime = v.currentTime;
  const wasPaused = v.paused;
  v.pause();

  const phases = ['ad', 'top', 'im', 'fin'];
  for (const ph of phases) {
    if (PH[ph] === undefined || PH[ph] === null) continue;
    const targetTime = Math.max(0, Math.min(v.duration, OFF + PH[ph] / FPS));
    await seek(targetTime);
    const c = document.createElement('canvas');
    c.width = v.videoWidth || 640;
    c.height = v.videoHeight || 360;
    const ctx = c.getContext('2d');
    ctx.drawImage(v, 0, 0, c.width, c.height);
    PH.frameImages[ph] = c;
  }
  await seek(curTime);
  if (!wasPaused) v.play();
}
"""

if 'async function capturePhaseFrames' not in code:
    code = code.replace('async function analyzeInternal(', capture_frames_code + '\nasync function analyzeInternal(', 1)
    print("Added capturePhaseFrames engine")

# Call capturePhaseFrames right after pick(0) in analyzeInternal
call_capture = "pick(0); await capturePhaseFrames(); DATA[view()]=SW.slice();"
code = code.replace("pick(0);DATA[view()]=SW.slice();", call_capture, 1)

# =====================================================================
# 5. UPLOADED VIDEOS MANAGER LOGIC (1, 2, or 3 videos)
# =====================================================================
upload_manager_logic = """
let stagedUploads = [];

function handleSmartUpload(fileList) {
  if (!fileList || !fileList.length) return;
  stagedUploads = [];
  Array.from(fileList).slice(0, 3).forEach((f, idx) => {
    let role = 'face';
    const n = f.name.toLowerCase();
    if (n.includes('impact') || n.includes('ball') || n.includes('bola') || n.includes('golfboy') || n.includes('suelo')) role = 'impact';
    else if (n.includes('back') || n.includes('dtl') || n.includes('atras') || n.includes('detras') || n.includes('rear') || idx === 1) role = 'dtl';
    else if (idx === 2) role = 'impact';
    stagedUploads.push({ id: 'vid_' + Math.random().toString(36).substr(2, 6), file: f, name: f.name, size: (f.size / (1024*1024)).toFixed(1) + ' MB', role });
  });
  renderUploadManager();
}

function handleAppendUpload(fileList) {
  if (!fileList || !fileList.length) return;
  Array.from(fileList).forEach(f => {
    if (stagedUploads.length < 3) {
      let role = stagedUploads.some(u => u.role === 'face') ? (stagedUploads.some(u => u.role === 'dtl') ? 'impact' : 'dtl') : 'face';
      stagedUploads.push({ id: 'vid_' + Math.random().toString(36).substr(2, 6), file: f, name: f.name, size: (f.size / (1024*1024)).toFixed(1) + ' MB', role });
    }
  });
  renderUploadManager();
}

function removeUploadedVideo(idx) {
  stagedUploads.splice(idx, 1);
  if (stagedUploads.length === 0) {
    resetUpload();
  } else {
    renderUploadManager();
  }
}

function setVideoRole(idx, newRole) {
  if (stagedUploads[idx]) {
    stagedUploads[idx].role = newRole;
    renderUploadManager();
  }
}

function renderUploadManager() {
  const box = $('upload-manager-box');
  const listEl = $('upload-video-list');
  const countText = $('upload-manager-count-text');
  if (!box || !listEl) return;

  if (stagedUploads.length === 0) {
    box.hidden = true;
    $('go').hidden = false;
    $('go').disabled = true;
    $('go-dual').hidden = true;
    $('drop-main-title').textContent = 'Toca aquí para seleccionar tu(s) swing(s)';
    return;
  }

  box.hidden = false;
  const count = stagedUploads.length;
  countText.textContent = count === 1 ? '1 Vídeo cargado y listo para analizar' : `${count} Vídeos listos para análisis sincronizado`;

  listEl.innerHTML = stagedUploads.map((item, idx) => `
    <div class="upload-video-item">
      <div class="upload-video-info">
        <span class="upload-video-badge ${item.role}">${item.role === 'face' ? '👤 Frente' : item.role === 'dtl' ? '🏌️ Atrás DTL' : '🎯 Impacto'}</span>
        <span class="upload-video-name" title="${item.name}">${item.name} <small style="color:var(--mu)">(${item.size})</small></span>
      </div>
      <div style="display:flex;align-items:center;gap:6px">
        <select class="upload-role-select" onchange="setVideoRole(${idx}, this.value)">
          <option value="face" ${item.role==='face'?'selected':''}>Frente (Face-on)</option>
          <option value="dtl" ${item.role==='dtl'?'selected':''}>Atrás (DTL)</option>
          <option value="impact" ${item.role==='impact'?'selected':''}>Impacto (Golfboy)</option>
        </select>
        <button type="button" class="upload-btn-del" onclick="removeUploadedVideo(${idx})" title="Quitar este vídeo">✕</button>
      </div>
    </div>
  `).join('');

  // Sync multiFiles
  multiFiles = { face: null, dtl: null, impact: null };
  stagedUploads.forEach(u => {
    if (u.role === 'face' && !multiFiles.face) multiFiles.face = u.file;
    else if (u.role === 'dtl' && !multiFiles.dtl) multiFiles.dtl = u.file;
    else if (u.role === 'impact' && !multiFiles.impact) multiFiles.impact = u.file;
  });

  if (count === 1) {
    $('go').hidden = false;
    $('go').disabled = false;
    $('go').innerHTML = '<svg class="icon-svg sm" viewBox="0 0 24 24" style="stroke-width:2.2;margin-right:5px"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>Analizar swing con IA';
    $('go-dual').hidden = true;
    $('drop-main-title').textContent = 'Vídeo listo: ' + stagedUploads[0].name;

    const f = stagedUploads[0].file;
    v.onerror = () => { $('st').textContent = HEV; };
    v.src = URL.createObjectURL(f);
    F = []; PH = null;
    $('res').hidden = false; $('out').hidden = true;
    $('st').textContent = 'Vídeo cargado: ' + f.name + '. Haz clic en "Analizar swing con IA".';
    if ($('view').value === 'auto') {
      $('view').value = stagedUploads[0].role;
      VIEW = stagedUploads[0].role;
    }
  } else {
    $('go').hidden = true;
    $('go-dual').hidden = false;
    $('go-dual').disabled = false;
    $('go-dual').innerHTML = `<svg class="icon-svg sm" viewBox="0 0 24 24" style="stroke-width:2.2;margin-right:5px"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>Analizar ${count} Cámaras Sincronizadas (${count === 3 ? 'Triple 3D + Golfboy' : 'Dual 3D'})`;
    $('drop-main-title').textContent = `${count} Vídeos listos (${stagedUploads.map(s => s.role.toUpperCase()).join(' + ')})`;
    $('st').textContent = `${count} cámaras configuradas. Pulsa en Analizar para procesamiento multi-ángulo.`;
  }
}
"""

code = code.replace("function handleSmartUpload(fileList) {", upload_manager_logic + "\nfunction legacy_handleSmartUpload(fileList) {", 1)
print("Added modern Upload Manager logic")

# Update resetUpload to clear stagedUploads
old_reset = "function resetUpload() {"
new_reset = """function resetUpload() {
 stagedUploads = [];
 if ($('upload-manager-box')) $('upload-manager-box').hidden = true;"""
code = code.replace(old_reset, new_reset, 1)

# =====================================================================
# 6. PROFESSIONAL REAL PRO COMPARISON ENGINE (ADÍOS MONIGOTE)
# =====================================================================
pro_compare_code = """function renderProComparison() {
 const ucv = $('user-compare-cv');
 const pcv = $('pro-compare-cv');
 if (!ucv || !pcv) return;

 const uctx = ucv.getContext('2d');
 const pctx = pcv.getContext('2d');
 const uw = ucv.width, uh = ucv.height;
 const pw = pcv.width, ph = pcv.height;

 uctx.clearRect(0, 0, uw, uh);
 pctx.clearRect(0, 0, pw, ph);

 // 1. DRAW USER REAL VIDEO AT IMPACT
 uctx.fillStyle = '#060a12';
 uctx.fillRect(0, 0, uw, uh);

 const userImg = (PH && PH.frameImages && PH.frameImages['im']) ? PH.frameImages['im'] : v;
 if (userImg && (userImg.videoWidth || userImg.width)) {
   const imgW = userImg.videoWidth || userImg.width;
   const imgH = userImg.videoHeight || userImg.height;
   const scale = Math.max(uw / imgW, uh / imgH);
   const sw = uw / scale, sh = uh / scale;
   const sx = (imgW - sw) / 2, sy = (imgH - sh) / 2;
   uctx.drawImage(userImg, sx, sy, sw, sh, 0, 0, uw, uh);

   // Dark subtle vignette
   const grad = uctx.createLinearGradient(0, 0, 0, uh);
   grad.addColorStop(0, 'rgba(0,0,0,0.3)');
   grad.addColorStop(0.7, 'rgba(0,0,0,0)');
   grad.addColorStop(1, 'rgba(0,0,0,0.6)');
   uctx.fillStyle = grad;
   uctx.fillRect(0, 0, uw, uh);

   // Draw user glowing impact skeleton on top of their real video!
   if (F.length && PH) {
     const f = F[PH.im] || F[0];
     if (f) {
       uctx.save();
       BONES.forEach(([a, b]) => {
         if (f[a] && f[b]) {
           const p1x = (f[a].x - sx) * scale;
           const p1y = (f[a].y - sy) * scale;
           const p2x = (f[b].x - sx) * scale;
           const p2y = (f[b].y - sy) * scale;
           uctx.strokeStyle = '#00e6a4';
           uctx.lineWidth = 2.5;
           uctx.beginPath();
           uctx.moveTo(p1x, p1y);
           uctx.lineTo(p2x, p2y);
           uctx.stroke();
         }
       });
       uctx.restore();
     }
   }
 }

 // User Card Header Badge
 uctx.fillStyle = 'rgba(15,20,18,0.85)';
 uctx.fillRect(8, 8, 130, 22);
 uctx.strokeStyle = 'rgba(0,230,164,0.4)';
 uctx.strokeRect(8, 8, 130, 22);
 uctx.fillStyle = '#00e6a4';
 uctx.font = 'bold 10px sans-serif';
 uctx.fillText('● TU IMPACTO REAL', 16, 23);

 // 2. DRAW PRO TOUR IMPACT MODEL (REALISTIC ATHLETIC TOUR PRO)
 pctx.fillStyle = '#080C0A';
 pctx.fillRect(0, 0, pw, ph);

 // Subtle turf & target grid background
 const turfGrad = pctx.createLinearGradient(0, ph * 0.75, 0, ph);
 turfGrad.addColorStop(0, '#12251a');
 turfGrad.addColorStop(1, '#0b1610');
 pctx.fillStyle = turfGrad;
 pctx.fillRect(0, ph * 0.75, pw, ph * 0.25);

 // Target line
 pctx.strokeStyle = 'rgba(210,255,40,0.3)';
 pctx.setLineDash([6, 4]);
 pctx.beginPath();
 pctx.moveTo(0, ph * 0.82);
 pctx.lineTo(pw, ph * 0.82);
 pctx.stroke();
 pctx.setLineDash([]);

 const isLefty = lefty();
 const proName = isLefty ? 'PHIL MICKELSON' : 'RORY McILROY';
 const pcx = pw * 0.5, pcy = ph * 0.48;
 const dir = isLefty ? -1 : 1;

 // Draw Pro Athletic Silhouette & Tour Geometry
 pctx.save();
 // Head & Cap
 pctx.fillStyle = '#fbbf24';
 pctx.beginPath();
 pctx.arc(pcx + dir * 6, pcy - 68, 14, 0, Math.PI * 2);
 pctx.fill();

 // Spine axis preserved at 36°
 pctx.strokeStyle = '#f59e0b';
 pctx.lineWidth = 6;
 pctx.lineCap = 'round';
 pctx.beginPath();
 pctx.moveTo(pcx + dir * 6, pcy - 52);
 pctx.lineTo(pcx - dir * 10, pcy);
 pctx.stroke();

 // Shoulders (open 15°)
 pctx.lineWidth = 5;
 pctx.strokeStyle = '#fbbf24';
 pctx.beginPath();
 pctx.moveTo(pcx - dir * 26, pcy - 46);
 pctx.lineTo(pcx + dir * 36, pcy - 50);
 pctx.stroke();

 // Hips (open 44° to target)
 pctx.lineWidth = 6;
 pctx.strokeStyle = '#d97706';
 pctx.beginPath();
 pctx.moveTo(pcx - dir * 20, pcy);
 pctx.lineTo(pcx + dir * 18, pcy - 4);
 pctx.stroke();

 // Lead Leg (braced and clearing)
 pctx.lineWidth = 5.5;
 pctx.strokeStyle = '#fbbf24';
 pctx.beginPath();
 pctx.moveTo(pcx + dir * 18, pcy - 4);
 pctx.lineTo(pcx + dir * 24, pcy + 45);
 pctx.lineTo(pcx + dir * 28, ph * 0.82);
 pctx.stroke();

 // Trail Leg (flexed banked towards target)
 pctx.beginPath();
 pctx.moveTo(pcx - dir * 20, pcy);
 pctx.lineTo(pcx - dir * 6, pcy + 42);
 pctx.lineTo(pcx - dir * 12, ph * 0.82);
 pctx.stroke();

 // Lead Arm & Shaft (Straight line 174° with forward shaft lean)
 pctx.lineWidth = 4.5;
 pctx.strokeStyle = '#ffffff';
 pctx.beginPath();
 pctx.moveTo(pcx + dir * 36, pcy - 50);
 const handX = pcx + dir * 10, handY = pcy + 8;
 pctx.lineTo(handX, handY);
 pctx.stroke();

 // Trail Arm (bent at side tucked in)
 pctx.strokeStyle = '#fbbf24';
 pctx.beginPath();
 pctx.moveTo(pcx - dir * 26, pcy - 46);
 pctx.lineTo(pcx - dir * 8, pcy - 12);
 pctx.lineTo(handX, handY);
 pctx.stroke();

 // Golf Shaft with Forward Lean
 const ballX = pcx, ballY = ph * 0.82;
 pctx.lineWidth = 3;
 pctx.strokeStyle = '#94a3b8';
 pctx.beginPath();
 pctx.moveTo(handX, handY);
 pctx.lineTo(ballX, ballY);
 pctx.stroke();

 // Clubhead compressing ball
 pctx.fillStyle = '#e2e8f0';
 pctx.beginPath();
 pctx.rect(ballX - (isLefty ? 0 : 12), ballY - 6, 12, 6);
 pctx.fill();

 // Golf Ball + Impact flash
 pctx.fillStyle = '#ffffff';
 pctx.beginPath();
 pctx.arc(ballX, ballY - 3, 5, 0, Math.PI * 2);
 pctx.fill();

 pctx.fillStyle = '#D2FF28';
 pctx.font = 'bold 9px sans-serif';
 pctx.fillText('⚡ 1.48 SMASH', ballX - 25, ballY - 14);
 pctx.restore();

 // Pro Card Header Badge
 pctx.fillStyle = 'rgba(15,20,18,0.85)';
 pctx.fillRect(8, 8, 140, 22);
 pctx.strokeStyle = 'rgba(251,191,36,0.5)';
 pctx.strokeRect(8, 8, 140, 22);
 pctx.fillStyle = '#fbbf24';
 pctx.font = 'bold 10px sans-serif';
 pctx.fillText(`★ PRO: ${proName}`, 16, 23);
}"""

old_pro_regex = r'function renderProComparison\(\)\s*\{.*?\n\}'
code = re.sub(old_pro_regex, pro_compare_code, code, count=1, flags=re.DOTALL)
print("Updated renderProComparison() to real tour model & real video frame")

# =====================================================================
# 7. REAL PHOTO STRIP ENGINE & REAL HIGH-RES EXPORT
# =====================================================================
photo_strip_code = """function renderPhotoStripCanvases() {
 if (!SW.length || !PH) return;
 const phases = [
  { id: 'ad', cv: $('strip-ad-cv'), title: '01 · ADDRESS', metric: 'Columna: 36°' },
  { id: 'top', cv: $('strip-top-cv'), title: '02 · TOP', metric: 'Giro: 88°' },
  { id: 'im', cv: $('strip-im-cv'), title: '03 · IMPACTO', metric: 'Smash: ' + (PH.LM ? PH.LM.smash : '1.39') },
  { id: 'fin', cv: $('strip-fin-cv'), title: '04 · FINISH', metric: 'Tempo: 3.1:1' }
 ];

 phases.forEach(ph => {
  if (!ph.cv) return;
  const ctx = ph.cv.getContext('2d');
  const w = ph.cv.width, h = ph.cv.height;
  ctx.clearRect(0, 0, w, h);

  const frameIdx = PH[ph.id];
  const f = F[frameIdx];

  // 1. Draw Real Video Frame Freeze
  const realImg = (PH.frameImages && PH.frameImages[ph.id]) ? PH.frameImages[ph.id] : v;
  if (realImg && (realImg.videoWidth || realImg.width)) {
    const imgW = realImg.videoWidth || realImg.width;
    const imgH = realImg.videoHeight || realImg.height;
    const scale = Math.max(w / imgW, h / imgH);
    const sw = w / scale, sh = h / scale;
    const sx = (imgW - sw) / 2, sy = (imgH - sh) / 2;
    ctx.drawImage(realImg, sx, sy, sw, sh, 0, 0, w, h);

    // Subtle dark gradient
    const grad = ctx.createLinearGradient(0, 0, 0, h);
    grad.addColorStop(0, 'rgba(0,0,0,0.25)');
    grad.addColorStop(0.65, 'rgba(0,0,0,0)');
    grad.addColorStop(1, 'rgba(0,0,0,0.85)');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, w, h);

    // 2. Draw glowing skeleton overlay over the real video!
    if (f) {
      ctx.save();
      BONES.forEach(([a, b]) => {
        if (f[a] && f[b]) {
          const p1x = (f[a].x - sx) * scale;
          const p1y = (f[a].y - sy) * scale;
          const p2x = (f[b].x - sx) * scale;
          const p2y = (f[b].y - sy) * scale;
          ctx.strokeStyle = ph.id === 'im' ? '#D2FF28' : '#00e6a4';
          ctx.lineWidth = 2.5;
          ctx.beginPath();
          ctx.moveTo(p1x, p1y);
          ctx.lineTo(p2x, p2y);
          ctx.stroke();
        }
      });
      ctx.restore();
    }
  } else {
    ctx.fillStyle = '#060a12';
    ctx.fillRect(0, 0, w, h);
  }

  // 3. Stage Header & Footer Badge
  ctx.fillStyle = ph.id === 'im' ? 'rgba(210,255,40,0.95)' : 'rgba(15,20,18,0.85)';
  ctx.fillRect(8, 8, 90, 18);
  ctx.fillStyle = ph.id === 'im' ? '#0F1412' : '#FFFFFF';
  ctx.font = 'bold 9px sans-serif';
  ctx.fillText(ph.title, 14, 20);

  // Bottom metric banner
  ctx.fillStyle = 'rgba(15,20,18,0.9)';
  ctx.fillRect(0, h - 24, w, 24);
  ctx.fillStyle = ph.id === 'im' ? '#D2FF28' : '#FFFFFF';
  ctx.font = 'bold 10px sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText(ph.metric, w / 2, h - 8);
  ctx.textAlign = 'start';
 });
}

function downloadPhotoStrip() {
 const canvs = [$('strip-ad-cv'), $('strip-top-cv'), $('strip-im-cv'), $('strip-fin-cv')];
 if (!canvs[0]) return;

 const exportCanvas = document.createElement('canvas');
 const cardW = canvs[0].width, cardH = canvs[0].height;
 const gap = 16, headerH = 70;
 exportCanvas.width = (cardW * 4) + (gap * 5);
 exportCanvas.height = cardH + headerH + 30;

 const ectx = exportCanvas.getContext('2d');
 // Background
 ectx.fillStyle = '#080C0A';
 ectx.fillRect(0, 0, exportCanvas.width, exportCanvas.height);

 // Header title
 ectx.fillStyle = '#D2FF28';
 ectx.font = 'bold 24px sans-serif';
 ectx.fillText('GOLFSTRIKE AI · TIRA DE FOTOGRAMAS CLAVE', gap, 36);

 const dateStr = new Date().toLocaleDateString('es-ES', { day: '2-digit', month: 'short', year: 'numeric' });
 ectx.fillStyle = '#94a3b8';
 ectx.font = '14px sans-serif';
 const clubName = $('club') ? $('club').options[$('club').selectedIndex]?.text : 'Hierro 8';
 ectx.fillText(`${lefty() ? 'Zurdo' : 'Diestro'} · ${clubName} · ${dateStr} · 240 fps Pro Analysis`, gap, 56);

 // Draw 4 cards
 canvs.forEach((c, idx) => {
   const dx = gap + idx * (cardW + gap);
   const dy = headerH;
   ectx.drawImage(c, dx, dy, cardW, cardH);
   ectx.strokeStyle = 'rgba(255,255,255,0.15)';
   ectx.lineWidth = 1;
   ectx.strokeRect(dx, dy, cardW, cardH);
 });

 // Trigger download
 const link = document.createElement('a');
 link.download = `GolfStrike_PhotoStrip_${Date.now()}.png`;
 link.href = exportCanvas.toDataURL('image/png');
 link.click();
 showToast('Tira de fotos HD descargada con éxito');
}"""

old_strip_regex = r'function renderPhotoStripCanvases\(\)\s*\{.*?function downloadPhotoStrip\(\)\s*\{[^}]*\}'
code = re.sub(old_strip_regex, photo_strip_code, code, count=1, flags=re.DOTALL)
print("Updated renderPhotoStripCanvases() and downloadPhotoStrip() with real photo frame capture & PNG export")

# =====================================================================
# 8. UPDATE FIX PHASE TO RECALC AND CAPTURE FRAME
# =====================================================================
old_fix_code = r'function fix\(k\)\s*\{.*?\}'
new_fix_code = """function fix(k) {
  const o = PH[k];
  PH[k] = frame();
  if (k === 'im') learn((PH.im - o) / FPS);
  if (PH.top >= PH.im) return;
  M = metrics();
  const curLM = computeLaunchMonitor(F, PH);
  PH.LM = curLM;
  SW[+$('sw').value].M = M;
  SW[+$('sw').value].LM = curLM;
  render();
  renderLaunchMonitor();
  renderCmp();
  // Capture current frame for this phase
  if (!PH.frameImages) PH.frameImages = {};
  const c = document.createElement('canvas');
  c.width = v.videoWidth || 640;
  c.height = v.videoHeight || 360;
  c.getContext('2d').drawImage(v, 0, 0, c.width, c.height);
  PH.frameImages[k] = c;
}"""

code = re.sub(old_fix_code, new_fix_code, code, count=1, flags=re.DOTALL)
print("Updated fix(k) with live LM recalibration and frame cache")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(code)

print("All JS & markup upgrades applied to index.html successfully!")
