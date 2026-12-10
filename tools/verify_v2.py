# patch2.xp3 되읽기 검사: 각 파일을 복호해 확인
import sys, os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'v1ref', 'tools', 'scripts'))
import extract, krcrypt, xp3, xp3write, struct, psb, tlg5, io
from PIL import Image
import numpy as np
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'patch', 'patch2.xp3')
D = {d[1]: d for d in json.load(open(os.path.join(ROOT, 'keys', 'donors.json')))}
U = {v['h']: v for v in json.load(open(os.path.join(ROOT, 'keys', 'ui_keys2.json'))).values()}
f, ents, names = extract.open_arc(P)
idx = xp3.read_index(P); p = 0; hn = []
while p < len(idx):
    tag = idx[p:p+4]; sz, = struct.unpack('<Q', idx[p+4:p+12]); body = idx[p+12:p+12+sz]; p += 12+sz
    if tag == b'hnfn': h, nl = struct.unpack('<IH', body[:6]); hn.append(body[6:6+nl*2].decode('utf-16le'))
md5 = {xp3write.md5name(n): n for n in hn}
bad = 0
for e in ents:
    n = md5[e['name']]; raw = extract.rawdata(f, e); h = e['adler']
    if n.endswith(('.ttf',)): print('ok', n, len(raw)); continue
    if h in U and n.endswith('.pimg'):
        k = U[h]; d = krcrypt.apply(raw, h, k['kh'], k['kb'])
        d = bytearray(d); d[0] = ord('P')  # 원본 파일마다 특수 XOR로 깨지는 바이트(평문 첫 바이트, langselect는 0x1f)
        if n.startswith('langselect'): d[0x1f] = 0
        x = psb.PSB(bytes(d))
        print('ok', n, len(raw), len(x.chunkoffs)); continue
    _, _, kh, kb, _, _ = D[h]; d = krcrypt.apply(raw, h, kh, kb)
    if n.endswith('.png'):
        im = Image.open(io.BytesIO(bytes(d))); im.load(); print('ok', n, im.size); continue
    assert d[:2] == b'\xff\xfe', n
    t = bytes(d[2:]).decode('utf-16-le')
    print('ok', n, len(t), t.count('\r\n'))
