# translation/ko/*.tsv + work/v2_rows.json -> translation/ko_text.txt
# 열: 파일 \t 번호(대사 순서+1) \t 화자 \t 본문 \t 검색용 \t 읽기용
import json, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = json.load(open(os.path.join(ROOT, 'translation', 'glossary.json'), encoding='utf-8'))['jp_names']
def name(n):
    if n is None: return ''
    return NAMES[n]
rows = json.load(open(os.path.join(ROOT, 'work', 'v2_rows.json'), encoding='utf-8'))
out = []; scene = []
for scn, rs in rows.items():
    b = scn[:6]
    ko = dict(l.rstrip('\n').split('\t', 1) for l in open(os.path.join(ROOT, 'translation', 'ko', b + '.tsv'), encoding='utf-8') if l.strip())
    for i, r in enumerate(rs):
        t = ko[str(i)]
        plain = re.sub(r'%D\$vl\d+;', '', t)
        out.append('\t'.join([b + '.ks', str(i + 1), name(r['disp'] or r['spk']), t, plain, plain]))
        for x in (r['spk'] or '', r['jp'], r['en'] or ''): assert '\t' not in x and '\n' not in x
        scene.append('\t'.join([r['spk'] or '', r['jp'], r['en'] or '', name(r['disp'] or r['spk']), t, plain]))
open(os.path.join(ROOT, 'translation', 'ko_text.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
# 엔진은 대사를 convertSceneText([화자, 표시이름, [[이름,본문] x3], ...])로 바꿈 -> 화자·일본어·영어로 찾음
# 칸: 화자, 일본어, 영어, 한국어 이름, 한국어 본문, 한국어 본문(%D 코드 뺀 것)
open(os.path.join(ROOT, 'translation', 'ko_scene.txt'), 'w', encoding='utf-8', newline='\n').write('\n'.join(scene) + '\n')
print(len(out), len(scene))
