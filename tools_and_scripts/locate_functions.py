import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

funcs = ['renderProComparison', 'renderPhotoStripCanvases', 'handleSmartUpload', 'resetUpload', 'clubSpec']
for fn in funcs:
    idx = text.find('function ' + fn)
    print(f'{fn} found at index {idx}')
