import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's inspect the sections we replaced:
checks = [
    'function clubSpec',
    'function onManualViewChange',
    'function syncCanvasToVideo',
    'async function capturePhaseFrames',
    'function handleSmartUpload',
    'function renderUploadManager',
    'function renderProComparison',
    'function renderPhotoStripCanvases',
    'function downloadPhotoStrip',
    'function fix(k)'
]

for ch in checks:
    idx = text.find(ch)
    if idx != -1:
        # print first 150 chars
        print(f"OK: {ch} found at {idx}: {text[idx:idx+80].replace(chr(10), ' ')}")
    else:
        print(f"FAILED: {ch} NOT found!")
