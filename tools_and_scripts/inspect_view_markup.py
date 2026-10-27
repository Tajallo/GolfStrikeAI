import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('id="view"')
if idx != -1:
    print('Found id="view" at index:', idx)
    print(text[idx-200:idx+400])
else:
    print('id="view" NOT found')

idx2 = text.find('id="wrap-smart-drop"')
if idx2 != -1:
    print('Found id="wrap-smart-drop" at index:', idx2)
    print(text[idx2-600:idx2+200])
