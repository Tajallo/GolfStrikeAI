import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

idx = text.find('function getClubPhysics')
if idx != -1:
    print(text[idx:idx+1500])
else:
    print('getClubPhysics not found')
