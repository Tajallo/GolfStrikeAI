import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

text = text.replace('⏱ Backswing:', 'Backswing:')
text = text.replace('🎯 Downswing:', 'Downswing:')
text = text.replace('⚡ Ratio:', 'Ratio Tempo:')
text = text.replace('🎯 Tour:', 'Tour:')
text = text.replace('⚠️ Sin créditos', 'Sin créditos')
text = text.replace('🎉 ¡Análisis', '¡Análisis')
text = text.replace('🎉 ¡Bienvenido', '¡Bienvenido')
text = text.replace('🟢 01. Auto-Record', '01. Auto-Record')
text = text.replace('⚠️ Se requieren', 'Se requieren')
text = text.replace('<span style="font-size:18px">⚡</span>', '<svg class="icon-svg sm" viewBox="0 0 24 24" style="stroke:var(--lime);fill:var(--lime)"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)

print('Cleaned up remaining text strings successfully!')
