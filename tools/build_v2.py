# Corona Blossom Vol.2 비공식 한국어 패치: 한국어를 네 번째 언어(ko)로 추가 -> patch2.xp3
# (Vol.2에는 원래 patch2.xp3가 없어서 한국어 패치 이름이 patch2.xp3)
# python -X utf8 tools/build_v2.py [out]
#   CB2_GAME : Vol.2 게임 폴더 (기본: Steam 기본 위치)
#   CB1_PATCH: Vol.1 한글패치 v1.1.0 patch3.xp3 (나눔고딕 글꼴을 암호문 그대로 가져옴. 1편과 2편은 암호 방식이 같음)
# 중국어·일본어·영어 파일은 그대로 두고, 바꾸는 파일은 원본을 읽어 고친 뒤 기증 해시로 다시 암호화함
import sys, os, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
V1T = os.path.join(ROOT, 'v1ref', 'tools')
sys.path.insert(0, os.path.join(V1T, 'scripts')); sys.path.insert(0, os.path.join(V1T, 'v11'))
os.environ.setdefault('CB1_GAME', os.environ.get('CB2_GAME', r'D:/Program Files (x86)/Steam/steamapps/common/Corona Blossom Vol. 2 The Truth From Beyond'))
os.environ.setdefault('CB1_V1', os.environ.get('CB1_PATCH', os.path.join(ROOT, 'v1ref', 'patch', 'patch3.xp3')))
os.environ.setdefault('CB1_KEYS', os.path.join(ROOT, 'keys'))
import common
common.ARCS[:] = ['data.xp3', 'vol2.xp3', 'patch.xp3', 'steam.xp3']  # patch2.xp3는 한국어 패치 자리라서 원본 읽기에서 뺌
from common import find, text, u16, krcrypt, write, v1_raw
import numpy as np
from PIL import Image
import pimg_build, tlg5

args = [a for a in sys.argv[1:] if not a.startswith('--')]
OUT = args[0] if args else os.path.join(ROOT, 'patch', 'patch2.xp3')
TR = os.path.join(ROOT, 'translation', 'ui')
IMG = os.path.join(ROOT, 'images')
DONORS = json.load(open(os.path.join(ROOT, 'keys', 'donors.json'), encoding='utf-8'))
UIKEYS = json.load(open(os.path.join(ROOT, 'keys', 'ui_keys2.json'), encoding='utf-8'))

# 특수 XOR 때문에 복호 결과에 남는 깨진 글자 (게임마다 다름)
FIX = {
    'multilang.tjs': [('mu\uef6ctiLang', 'multiLang'), ('PreRenderFon\x7fInfo', 'PreRenderFontInfo')],
    'title.func': [('CurrentLanguageUITa\u5867', 'CurrentLanguageUITag')],
}
def odd(t):
    return [(i, repr(t[max(0, i - 15):i + 15])) for i, c in enumerate(t)
            if (ord(c) < 32 and c not in '\t\r\n') or 0x7f <= ord(c) < 0xa0 or 0xd800 <= ord(c) < 0xf900
            or ord(c) in (0xfffd, 0xfeff, 0xfffe) or (0xc0 <= ord(c) < 0x250 and c != '×')]
def src(n):
    t = text(n)
    for a, b in FIX.get(n, []):
        assert t.count(a) == 1, (n, a); t = t.replace(a, b)
    o = odd(t); assert not o, (n, o[:5])
    t = t.replace('\r\n', '\n').replace('\n', '\r\n')
    return t.rstrip('\r\n') + '\r\n'
def rep1(t, a, b):
    assert t.count(a) == 1, (a, t.count(a)); return t.replace(a, b)
def trtext(n):
    return open(os.path.join(TR, n), encoding='utf-8', newline='').read().replace('\r\n', '\n').replace('\n', '\r\n')

files = []
def enc_donor(data, i):
    _, h, kh, kb, _, _ = DONORS[i]; return krcrypt.apply(data, h, kh, kb), h
def add_text(name, t, donor=0):
    d, h = enc_donor(u16(t), donor); files.append((name, d, h))
def add_bin(name, data, donor=3):
    d, h = enc_donor(data, donor); files.append((name, d, h))

# 1) multilang.tjs + ko_core2.tjs
t = src('multilang.tjs')
core = open(os.path.join(HERE, 'ko_core2.tjs'), encoding='utf-8').read().replace('\r\n', '\n').replace('\n', '\r\n')
t = rep1(t, 'KAGLoadScript("syslangtext.tjs");', core + '\r\nKAGLoadScript("syslangtext.tjs");')
if os.environ.get('KO_PROBE'):
    probe = open(os.environ['KO_PROBE'], encoding='utf-8').read().replace('\r\n', '\n').replace('\n', '\r\n')
    t = t.replace('// 多言語対応ヘルパ', '// 多言語対応ヘルパ\r\n' + probe, 1)
add_text('multilang.tjs', t, 1)

# 2) 대사: 파일 \t 번호 \t 화자 \t 본문 \t 검색용 \t 읽기용 (번호 = 대사 순서 + 1)
kt = open(os.path.join(ROOT, 'translation', 'ko_text.txt'), encoding='utf-8').read().replace('\r\n', '\n').rstrip('\n')
add_text('ko_text.txt', '\r\n'.join(kt.split('\n')) + '\r\n', 2)
# 대사를 convertSceneText로 처리하는 경우 -> 화자 \t 일본어 \t 영어 \t 한국어 이름 \t 한국어 본문
ks = open(os.path.join(ROOT, 'translation', 'ko_scene.txt'), encoding='utf-8').read().replace('\r\n', '\n').rstrip('\n')
add_text('ko_scene.txt', '\r\n'.join(ks.split('\n')) + '\r\n', 2)

# 3) 메뉴·대화상자 문구, 도움말
ko = trtext('syslangtext_cn.ini')
for a, b in [('textLanguageMenuItem_en\t\t영어(&E)', 'textLanguageMenuItem_en\t\t&English'),
             ('textLanguageMenuItem_cn\t\t한국어(&C)', 'textLanguageMenuItem_cn\t\t중국어 간체(&C)\r\ntextLanguageMenuItem_ko\t\t한국어(&K)'),
             ('subLanguageMenuItem_en\t\t영어', 'subLanguageMenuItem_en\t\tEnglish'),
             ('subLanguageMenuItem_cn\t\t한국어', 'subLanguageMenuItem_cn\t\t중국어 간체\r\nsubLanguageMenuItem_ko\t\t한국어'),
             ('FontFace_思源黑体B\t\t나눔고딕 (한국어)', 'FontFace_思源黑体B\t\t思源黑体 Bold\r\nFontFace_나눔고딕\t\t나눔고딕'),
             ('ttsdata_PrimLangID\t4', 'ttsdata_PrimLangID\t12')]:
    ko = rep1(ko, a, b)
add_text('syslangtext_ko.ini', ko, 0)
for n in ('syslangtext_jp.ini', 'syslangtext_en.ini', 'syslangtext_cn.ini'):
    t = src(n)
    t = re.sub(r'(textLanguageMenuItem_cn[^\r\n]*\r\n)', lambda m: m.group(1) + 'textLanguageMenuItem_ko\t\t한국어(&K)\r\n', t, count=1)
    t = re.sub(r'(subLanguageMenuItem_cn[^\r\n]*\r\n)', lambda m: m.group(1) + 'subLanguageMenuItem_ko\t\t한국어\r\n', t, count=1)
    assert t.count('MenuItem_ko') == 2, n
    if n == 'syslangtext_en.ini':
        t = re.sub(r'(FontFace_思源宋体H[^\r\n]*\r\n)', lambda m: m.group(1) + 'FontFace_나눔고딕\t\tNanumGothic\r\n', t, count=1); assert 'FontFace_나눔고딕' in t
    if n == 'syslangtext_cn.ini':
        t = re.sub(r'(FontUnuse_源柔ゴシックX-H[^\r\n]*\r\n)', lambda m: m.group(1) + 'FontUnuse_나눔고딕\t\t-\r\n', t, count=1); assert 'FontUnuse_나눔고딕' in t
    add_text(n, t, 0)
for n in ('help_conf', 'help_file', 'help_voice'):
    add_text(n + '_ko.txt', trtext(n + '_cn.txt'), 2)

# 4) 글꼴: 나눔고딕 (1편 한글패치의 암호문·해시 그대로)
emb = src('embfontlist.tjs')
i = emb.rindex(']'); j = emb.rindex(']', 0, i)
emb = emb[:j + 1] + ',\r\n\r\n\t// [비공식 한국어 패치] 나눔고딕\r\n\t"NanumGothic-OFL.txt", (const)[\r\n\t\t(const)%[ "name"=>"나눔고딕", "file"=>"NanumGothic.ttf", "face"=>"NanumGothic" ]\r\n\t\t]' + emb[j + 1:]
add_text('embfontlist.tjs', emb, 1)
ofl = open(os.path.join(V1T, 'v11', 'NanumGothic-OFL.txt'), encoding='utf-8').read()
add_text('NanumGothic-OFL.txt', ofl.replace('\r\n', '\n').replace('\n', '\r\n'), 2)
V = v1_raw()
raw, h = V['NanumGothic.ttf']; files.append(('NanumGothic.ttf', raw, h))

# 5) 언어 고르기 팝업: ko 줄 + "한국어" 그림
pop = src('langsel_popup.csv')
wk = Image.open(os.path.join(IMG, 'popup_nm_ko.png')).size[0]
for s in ('ov', 'nm'):
    a = f'file,item,langsel_popup@item%button;{s}__cn,12,10,117,22,{s}_cn\r\n'
    pop = rep1(pop, a, a + f'file,item,langsel_popup@item%button;{s}__ko,12,10,{wk},22,{s}_ko\r\n')
    add_bin(f'langsel_popup@item%button;{s}__ko.png', open(os.path.join(IMG, f'popup_{s}_ko.png'), 'rb').read())
add_text('langsel_popup.csv', pop, 2)

# 6) UI 화면 정의(.func): 한국어 UI는 중국어 UI 줄을 복제(LangSel("ko"))하고, 그림은 GetUIFile이 *_ko.pimg를 찾음 (1편 v1.1.0과 같은 방식)
def dup_cn(t):
    """LangSel("cn") 줄 묶음 뒤에 같은 줄을 LangSel("ko")로 하나 더"""
    lines = t.split('\r\n'); out = []; i = 0; n = 0
    while i < len(lines):
        if 'LangSel("cn")' in lines[i]:
            blk = []
            while i < len(lines) and 'LangSel("cn")' in lines[i]: blk.append(lines[i]); i += 1
            out += blk + [l.replace('LangSel("cn")', 'LangSel("ko")') for l in blk]; n += len(blk)
        else: out.append(lines[i]); i += 1
    assert n > 0
    return '\r\n'.join(out)
for n in ('backlog', 'extra', 'information'):
    t = src(n + '.func')
    t = rep1(t, f'psd,{n}\r\n', f'psd,&GetUIFile("{n}.pimg")\r\n')
    add_text(n + '.func', dup_cn(t), 0)
t = src('title.func')
t = rep1(t, 'psd,title.pimg,false', 'psd,&GetUIFile("title.pimg"),false')
t = rep1(t, 'CurrentLanguageUITag != "cn"', 'CurrentLanguageUITag != "cn" && CurrentLanguageUITag != "ko"')
t = rep1(t, '@subtitle/layer,\tCurrentLanguageUITag == "cn"', '@subtitle/layer,\tCurrentLanguageUITag == "cn" || CurrentLanguageUITag == "ko"')
t = rep1(t, '@title/layer,\tCurrentLanguageUITag == "cn"', '@title/layer,\tCurrentLanguageUITag == "cn" || CurrentLanguageUITag == "ko"')
add_text('title.func', t, 0)
# 언어 이름표: lang_ko 상태를 추가(같은 "中文" 레이어). 실제 그림은 ko_core2.tjs의 훅이 kolabel_*.func에서 골라 씀
t = src('langselect.func')
a = 'ui,表示言語/Sub/text_check/中文,\t@language:lang_cn\r\n'
t = rep1(t, a, a + a.replace('lang_cn', 'lang_ko'))
add_text('langselect.func', t, 0)
t = src('conf_1display.func')
a = 'ui,tabs/画面表示/表示言語/Sub/text_check/中文,\t\t@language:lang_cn\r\n'
t = rep1(t, a, a + a.replace('lang_cn', 'lang_ko'))
add_text('conf_1display.func', t, 0)
add_text('kolabel_conf.func', 'psd,&KoLabelPsd("config")\r\nui,tabs/画面表示/表示言語/Sub/text_check/中文,\t\t@language:lang_alt\r\n', 0)
add_text('kolabel_ls.func', 'psd,langselect_ko\r\nui,表示言語/Sub/text_check/中文,\t@language:lang_alt\r\n', 0)

# 7) 그림 UI(pimg)
#  2편과 1편이 똑같은 pimg(같은 해시·크기)는 1편 한국어 패치의 한국어판 암호문을 그대로 씀
for new, old in [('config_ko.pimg', 'config_cn.pimg'), ('dialog_ko.pimg', 'dialog_cn.pimg'),
                 ('file_common_ko.pimg', 'file_common_cn.pimg'), ('file_edit_ko.pimg', 'file_edit_cn.pimg'),
                 ('backlog_ko.pimg', 'backlog.pimg'), ('information_ko.pimg', 'information.pimg'),
                 ('langselect_ko.pimg', 'langselect.pimg'),
                 ('config_kolabel_jp.pimg', 'config_jp.pimg'), ('config_kolabel_en.pimg', 'config.pimg')]:
    raw, h = V[new]; _, h2, _ = find(old); assert h == h2, (new, old)
    files.append((new, raw, h))
#  타이틀·EXTRA는 2편 그림이 달라서 2편 원본 pimg의 중국어 레이어만 한국어 그림으로 바꿈 (원래 해시 그대로, 새 TLG를 파일 끝에)
def ko_pimg(name, layers):
    raw, h, a = find(name); k = UIKEYS[name]; assert k['h'] == h
    plain = krcrypt.apply(raw, h, k['kh'], k['kb'])
    import pimg_dump, tempfile
    d = tempfile.mkdtemp(); p = os.path.join(d, 'x.pimg'); open(p, 'wb').write(plain)
    pimg_dump.dump(p, os.path.join(d, 'dump'))
    L = {l['layer_id']: l for l in json.load(open(os.path.join(d, 'dump', 'layers.json'), encoding='utf-8'))['layers']}
    repl = {}
    for lid, png in layers.items():
        l = L[lid]; img = np.array(Image.open(os.path.join(IMG, png)).convert('RGBA'))
        assert img.shape[:2] == (l['height'], l['width']), (name, lid, img.shape, l['width'], l['height'])
        repl[l['res']] = tlg5.encode(img)
    out, info = pimg_build.build(raw, plain, k['kh'], k['kb'], h, repl)
    files.append((name.replace('.pimg', '_ko.pimg'), out, h))
ko_pimg('title.pimg', {13409: 'title_logo_ko.png', 13408: 'title_sub_ko.png'})
ko_pimg('extra.pimg', {11871: 'extra/11871.png', 11877: 'extra/11877.png', 11883: 'extra/11883.png',
                       11881: 'extra/11881.png', 11882: 'extra/11882.png'})

names = [f[0] for f in files]; assert len(names) == len(set(names))
os.makedirs(os.path.dirname(OUT) or '.', exist_ok=True)
write(OUT, files)
print('built', OUT, os.path.getsize(OUT), len(files), 'files')
