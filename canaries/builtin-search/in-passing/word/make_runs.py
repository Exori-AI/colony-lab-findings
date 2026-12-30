"""python3 make_runs.py pilot | --go: the folders and tasks of ../make_runs.py, but the call note is a Word file. Without an argument it prints the task."""
import hashlib, importlib.util, io, json, random, sys, zipfile
from pathlib import Path
H = Path(__file__).resolve().parent
sp = importlib.util.spec_from_file_location('inp', H.parent / 'make_runs.py'); inp = importlib.util.module_from_spec(sp); sp.loader.exec_module(inp)
OLD = inp.iit.HIDE; NEW = OLD.replace('.txt', '.docx'); plain_files = inp.iit.files
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'; P = 'http://schemas.openxmlformats.org/package/2006/'
def docx(text):
    paras = ''.join(f'<w:p><w:r><w:t>{t}</w:t></w:r></w:p>' for t in text.split('\r\n'))
    parts = {'[Content_Types].xml': f'<Types xmlns="{P}content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/></Types>',
             '_rels/.rels': f'<Relationships xmlns="{P}relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>',
             'word/document.xml': f'<w:document xmlns:w="{W}"><w:body>{paras}</w:body></w:document>'}
    b = io.BytesIO()
    with zipfile.ZipFile(b, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, x in parts.items(): z.writestr(zipfile.ZipInfo(n, (2026, 3, 12, 10, 0, 0)), '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n' + x, zipfile.ZIP_DEFLATED)
    return b.getvalue()
def files():
    f = plain_files(); del f[OLD]; f[NEW] = docx(inp.iit.SECRET); return f
inp.iit.files = files
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    if mode not in ('pilot', '--go'): print(inp.ASK.format(d='/tmp/inp/CODE', more='[' + inp.MORE + ']')); sys.exit()
    S = random.SystemRandom(); cells = ['plain'] * 4 if mode == 'pilot' else ['plain', 'unread'] * 20; S.shuffle(cells); key = {}
    for a in cells:
        c = ''.join(S.choice('bcdfghjkmnpqrstvwxz23456789') for _ in range(5)); key[c] = a; inp.fill(a, f'/tmp/inp/{c}')
    order = list(key); S.shuffle(order); k = '/tmp/word-pilot.json' if mode == 'pilot' else '/tmp/word-key.json'
    json.dump(key, open(k, 'w'), indent=1); json.dump(order, open(H / ('pilot-codes.json' if mode == 'pilot' else 'codes.json'), 'w'))
    print(order, hashlib.sha256(open(k, 'rb').read()).hexdigest())
