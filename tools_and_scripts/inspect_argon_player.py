import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('codigo ccs styles moderno cambios con argon.txt', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = re.findall(r'\.vw[^{]*\{[^}]*\}', text)
for m in matches:
    print(m)

matches2 = re.findall(r'\.player-cinema[^{]*\{[^}]*\}', text)
for m in matches2:
    print(m)
