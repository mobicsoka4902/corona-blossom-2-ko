# translation/polish/c01_XX.tsv (번호 \t 고친 한국어) 를 translation/ko/c01_XX.tsv 에 반영
# 검사: %D$vlN; 등 코드·글꼴 마크업이 같은 순서로 남아 있는지, 괄호 모양이 같은지, 가나·한자가 안 섞였는지
import re, os, glob, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOK = re.compile(r'%D\$vl\d+;|%f[^;]*;|#[0-9a-f]*;')
def toks(t): return TOK.findall(t)
def shell(t): return (t[:1] if t[:1] in '「≪『（(' else '', t[-1:] if t[-1:] in '」≫』）)' else '')
bad = 0; total = 0
for pf in sorted(glob.glob(os.path.join(ROOT, 'translation', 'polish', '*.tsv'))):
    b = os.path.basename(pf)
    kf = os.path.join(ROOT, 'translation', 'ko', b)
    lines = [l.rstrip('\n').split('\t', 1) for l in open(kf, encoding='utf-8') if l.strip()]
    ko = dict(lines); n = 0
    for ln, l in enumerate(open(pf, encoding='utf-8'), 1):
        l = l.rstrip('\n')
        if not l.strip(): continue
        i, new = l.split('\t', 1)
        old = ko[i]
        err = []
        if toks(old) != toks(new): err.append('codes')
        if shell(old) != shell(new): err.append('brackets')
        if re.search(r'[㐀-鿿ぁ-ゖァ-ヺ]', TOK.sub('', new)): err.append('cjk')
        if '\t' in new: err.append('tab')
        if err:
            bad += 1; print(b, i, err, '\n  old:', old, '\n  new:', new)
            continue
        if new != old: n += 1
        ko[i] = new
    total += n
    if not bad and '--check' not in sys.argv:
        open(kf, 'w', encoding='utf-8', newline='\n').write(''.join(f'{i}\t{ko[i]}\n' for i, _ in lines))
    print(b, 'changed', n)
print('total', total, 'bad', bad)
sys.exit(1 if bad else 0)
