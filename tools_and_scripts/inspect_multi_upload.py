import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('multiFiles')
if idx != -1:
    print(text[idx-200:idx+1500])
else:
    print('multiFiles not found')
