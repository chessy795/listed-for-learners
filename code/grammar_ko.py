"""Paper 4, grammar layer, Korean pilot. TOPIK I/II grammar items (233) -> Kiwi morpheme patterns.
Each pattern is learnt from the item's own example sentence: the item string is expanded into surface variants
((으) optional, A/B alternatives, (요)/(로) optional, dictionary -다 dropped), and the variant is located in the
example's morpheme stream as a contiguous span whose forms spell it. The span's (form, tag) sequence is the pattern,
so it fires on its own example by construction (recall check) and is tag-constrained elsewhere.
Usage: python grammar_ko.py build     -> grammar/ko_patterns.json + report of items that could not be anchored
       python grammar_ko.py score     -> ko_grammar_results.json (needs build)"""
import sys, re, csv, json, itertools, unicodedata
from kiwipiepy import Kiwi
kw = Kiwi()
JONG = {'ᆫ': 'ㄴ', 'ᆯ': 'ㄹ', 'ᆸ': 'ㅂ', 'ᆷ': 'ㅁ', 'ᆼ': 'ㅇ', 'ᆻ': 'ㅆ', 'ᆨ': 'ㄱ', 'ᆺ': 'ㅅ'}
CJ = {'ㄱ': 1, 'ㄴ': 4, 'ㄹ': 8, 'ㅁ': 16, 'ㅂ': 17, 'ㅅ': 19, 'ㅆ': 20, 'ㅇ': 21}

def compose(s):
    """attach a bare final consonant to the syllable before it: 으ㄴ -> 은, 가ㄹ -> 갈"""
    out = []
    for ch in s:
        if ch in CJ and out and '가' <= out[-1] <= '힣' and (ord(out[-1]) - 0xAC00) % 28 == 0:
            out[-1] = chr(ord(out[-1]) + CJ[ch])
        else: out.append(ch)
    return ''.join(out)

def norm(f): return ''.join(JONG.get(c, c) for c in unicodedata.normalize('NFC', f))

def variants(item):
    s = re.sub(r'[～〜~?？]', '', item).strip()
    # optional parts in parentheses: (으) (이) (요) (로) (서) (까) (는) ... -> with and without
    parts = re.split(r'(\([^)]*\))', s)
    opts = [[p[1:-1], ''] if p.startswith('(') else [p] for p in parts]
    out = set()
    for combo in itertools.product(*opts):
        v = ''.join(combo)
        # slash alternatives: split each space-separated chunk on '/'
        def alts(c):
            a = c.split('/')
            # 아/어/여야, 았/었/였으면, ㄴ/는다고: the tail written on the last option belongs to every option
            if len(a) > 1 and all(len(x) == 1 for x in a[:-1]) and len(a[-1]) > 1:
                tail = a[-1][1:]; a = [x + tail for x in a[:-1]] + [a[-1]]
            return a
        chunks = [alts(c) for c in v.split()]
        for ch in itertools.product(*chunks):
            w = compose(''.join(ch))
            if w.endswith('다') and len(w) > 1: out.add(w[:-1])
            out.add(w)
    return sorted({v for v in out if re.search('[가-힣ㄱ-ㅎ]', v)}, key=len, reverse=True)

COARSE = {'EF': 'E', 'EC': 'E', 'VV': 'V', 'VX': 'V', 'VA': 'V', 'XSV': 'V', 'XSA': 'V', 'JC': 'J', 'JX': 'J', 'JKB': 'J'}
FORM = {'거': '것'}
JALLO = {'가': '이', '를': '을', '는': '은', '와': '과', '이나': '나', '이랑': '랑', '이라도': '라도', '이야': '야', '이나마': '나마'}
ETMALLO = {'은': 'ㄴ', '는': 'ㄴ', '을': 'ㄹ'}
def unify(f, t):
    # allomorphs count as one form: 을/ㄹ, 으러/러, 으로/로, 이/가, 을/를, 은/는 (ETM ㄴ/는 merged: items list both)
    if t == 'ETM': return ETMALLO.get(f, f)
    if t.startswith('J') or t == 'J':
        f = JALLO.get(f, f)
        return f[1:] if f.startswith('으') and len(f) > 1 else f
    if t == 'E' and len(f) > 1:
        if f[0] == '으': return f[1:]
        if f[0] in '을은': return {'을': 'ㄹ', '은': 'ㄴ'}[f[0]] + f[1:]
    return f
def morphs(txt):
    out = []
    for t in kw.tokenize(txt):
        tag = COARSE.get(t.tag.split('-')[0], t.tag.split('-')[0]); f = FORM.get(norm(t.form), norm(t.form))
        f = unify(f, tag)
        if (f, tag) == ('데', 'NNB') and out and out[-1] == ('ㄴ', 'ETM'): out[-1] = ('ㄴ데', 'E'); continue   # Kiwi splits 는데 both ways
        if tag == 'E' and len(f) > 1 and f.endswith('요'): out += [(f[:-1], 'E'), ('요', 'J')]   # 을래요 = 을래 + 요
        else: out.append((f, tag))
    return out
ENDS = {('다', 'E'), ('어', 'E'), ('요', 'J'), ('지', 'E'), ('고', 'E')}

CONTENT = {'NNG', 'NNP', 'NR', 'NP', 'V', 'MAG', 'SN', 'SL', 'SH', 'XR', 'MM', 'SW', 'IC'}
STEMS = (('가', 'VV'), ('먹', 'VV'), ('학교', 'NNG'), ('책', 'NNG'))
def seg_candidates(seg):
    """analyse the item segment the way Kiwi analyses real text: glue it to a dummy stem, keep what follows the stem"""
    out = []
    for v in variants(seg):
        for st, tg in STEMS:
            m = [x for x in morphs(compose(st + v)) if x[1] not in ('SF', 'SP')]
            if m and m[0][0] == st and len(m) > 1: out.append(m[1:])
        m = [x for x in morphs(v) if x[1] not in ('SF', 'SP')]       # free-standing items (처럼, 아무, 얼마나)
        if m: out.append(m)
    more = []
    for c in out:
        while len(c) > 1 and tuple(c[-1]) in ENDS: c = c[:-1]          # sentence ending varies (다/어요/ㅂ니다)
        more.append(c)
        for k in (1, 2):                                                 # dummy-stem artefacts at the front (이/VCP, 으, 늘)
            if len(c) > k: more.append(c[k:])
    out = out + more
    seen, uniq = set(), []
    for c in sorted(out, key=len, reverse=True):
        k = tuple(c)
        if k not in seen: seen.add(k); uniq.append(c)
    return uniq

def same(a, b):   # endings fuse with neighbours (는군요, 거든요): an ending matches an ending that contains it
    return a == b or (a[1] == 'E' and b[1] == 'E' and len(a[0]) >= 2 and b[0].endswith(a[0]))
def find(seq, pat, start=0):
    for i in range(start, len(seq) - len(pat) + 1):
        if all(same(p, seq[i + k]) for k, p in enumerate(pat)): return i
    return -1

def anchor(item, ex):
    m = [x for x in morphs(ex)]
    segs = [g for g in re.split(r'\s*[～〜]\s*', item) if g.strip()]
    pats = []; pos = 0
    for g in segs:
        hit = None
        for c in seg_candidates(g):
            if all(t in CONTENT for _, t in c) and not (len(segs) > 1 or c[0][1] == 'MM' or len(c) > 1): continue
            mv = min(len(v) for v in variants(g))
            if sum(len(f) for f, _ in c) < (mv if len(c) == 1 else mv - 2): continue   # shrunk below the item itself
            core = re.sub(r'\(.*?\)|[～〜?？ ]', '', g)
            if len(c) == 1 and c[0][1] in ('ETM', 'E', 'EP') and len(c[0][0]) == 1 and mv > 2: continue
            i = find(m, c, pos)
            if i >= 0: hit = c; pos = i + len(c); break
        if not hit: return None, None
        pats.append(hit)
    return item, pats

def load_items():
    rows = []
    for f, L in (('grammar/user_ko/topik1-grammar_ex.csv', 1), ('grammar/user_ko/topik2-grammar_ex.csv', 2)):
        for r in csv.DictReader(open(f, encoding='utf8')): rows.append((r['item'], L, r['example']))
    return rows

if sys.argv[1] == 'build':
    pats, fail = {}, []
    for item, L, ex in load_items():
        v, span = anchor(item, ex)
        if span and re.sub(r'[()?？ ]', '', item).endswith('다'):   # dictionary-form item: the example's own ending is not part of it
            while len(span[-1]) > 1 and span[-1][-1][1] == 'E': span[-1] = span[-1][:-1]
        if not span: fail.append((item, ex, [' '.join(a+'/'+b for a,b in c) for c in seg_candidates(re.sub(r'[～〜]','',item))[:3]], morphs(ex))); continue
        key = json.dumps(span, ensure_ascii=False)
        if key not in pats: pats[key] = {'items': [], 'level': L, 'pattern': span}
        pats[key]['level'] = min(pats[key]['level'], L)   # same pattern listed twice -> lowest level
        pats[key]['items'].append(item)
    json.dump(list(pats.values()), open('grammar/ko_patterns.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    n = len(load_items())
    print(f'items {n}  anchored {n - len(fail)}  distinct patterns {len(pats)}  failed {len(fail)}')
    for f in fail: print('FAIL', f[0], '|', f[1], '|', f[2], '|', ' '.join(a + '/' + b for a, b in f[3]))

if sys.argv[1] == 'score':
    # Within-inventory test: the list's level order vs the same items re-ranked by spoken frequency x range
    # (training half), cut to the same size. It tests the ORDER only; spoken grammar outside the list is not seen.
    import glob, hashlib, collections, os
    P = json.load(open('grammar/ko_patterns.json', encoding='utf8'))
    for p in P: p['segs'] = [[tuple(x) for x in seg] for seg in p['pattern']]
    first = collections.defaultdict(list); efirst = []
    for k, p in enumerate(P):
        h = p['segs'][0][0]
        (efirst if h[1] == 'E' else first[h]).append(k)
    def hits(m):
        found = set()
        cand = set()
        for x in m:
            cand.update(first.get(x, ()))
            if x[1] == 'E': cand.update(efirst)
        spans = []   # (start, end, k) for every occurrence
        for k in cand:
            st = 0
            while True:
                pos = st; ok = True; s0 = None
                for seg in P[k]['segs']:
                    i = find(m, seg, pos)
                    if i < 0: ok = False; break
                    if s0 is None: s0 = i
                    pos = i + len(seg)
                if not ok: break
                spans.append((s0, pos, k)); st = s0 + 1
        # longest match wins: an occurrence lying inside a longer occurrence of another item does not count
        # (아/어야 inside 아/어야 하다, 게 inside 게 하다), so neither list gets double credit
        for a0, a1, k in spans:
            if not any(b0 <= a0 and a1 <= b1 and (b1 - b0) > (a1 - a0) for b0, b1, j in spans if j != k):
                found.add(k)
        return found
    MAXLINES = int(os.environ.get('MAXL', 400_000)); lines = []
    import random; AUD = random.Random(11); AUDS = []
    for f in sorted(glob.glob('data/yodas/data/ko000/text/*.txt')):
        for ln in open(f, encoding='utf8'):
            if ' ' not in ln: continue
            sid, txt = ln.rstrip('\n').split(' ', 1)
            lines.append((sid.rsplit('-', 3)[0], hits(morphs(txt))))
            if lines[-1][1] and AUD.random() < 0.003 and int(hashlib.md5(lines[-1][0].encode()).hexdigest(), 16) % 2 == 1: AUDS.append((txt, sorted(lines[-1][1])))
            if len(lines) >= MAXLINES: break
        if len(lines) >= MAXLINES: break
    test = lambda v: int(hashlib.md5(v.encode()).hexdigest(), 16) % 2 == 1
    freq = collections.Counter(); rng = collections.defaultdict(set); tf = collections.Counter(); ntok = 0
    for v, hs in lines:
        for k in hs:
            if test(v): tf[k] += 1
            else: freq[k] += 1; rng[k].add(v)
    spoken = sorted(range(len(P)), key=lambda k: -freq[k] * len(rng[k]))
    TL = [hs for v, hs in lines if test(v)]; TH = [hs for hs in TL if hs]
    def cov(S):
        occ = sum(tf[k] for k in S) / max(1, sum(tf.values()))
        allk = sum(hs <= S for hs in TH) / len(TH)
        return occ, allk
    out = {'patterns': len(P), 'test_lines': len(TL), 'test_lines_with_grammar': len(TH), 'rows': []}
    for L in (1,):
        H = {k for k, p in enumerate(P) if p['level'] <= L}; S = set(spoken[:len(H)])
        h, s = cov(H), cov(S)
        out['rows'].append({'level': 'TOPIK I', 'size': len(H), 'list': h, 'spoken': s, 'overlap': len(H & S) / len(H)})
        print(f'TOPIK I n={len(H)}  occurrences covered {h[0]:.1%} vs {s[0]:.1%}   grammar lines all-known {h[1]:.1%} vs {s[1]:.1%}  overlap {len(H & S)/len(H):.0%}')
    name = lambda k: ' / '.join(P[k]['items'])
    out['level2_in_spoken_top'] = [(name(k), tf[k]) for k in spoken[:len(H)] if P[k]['level'] == 2][:40]
    out['level1_rare'] = sorted([(name(k), tf[k]) for k in H], key=lambda x: x[1])[:40]
    out['never_seen'] = [name(k) for k in range(len(P)) if tf[k] + freq[k] == 0]
    out['per_item'] = sorted([(name(k), P[k]['level'], tf[k], freq[k], len(rng[k])) for k in range(len(P))], key=lambda x: -x[2])
    AUD.shuffle(AUDS)
    with open('ko_grammar_audit_sample.jsonl', 'w', encoding='utf8') as o:
        for txt, ks in AUDS[:120]:
            k = AUD.choice(ks); o.write(json.dumps({'line': txt, 'item_id': k, 'item': ' / '.join(P[k]['items'])}, ensure_ascii=False) + '\n')
    json.dump(out, open('ko_grammar_results.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('TOPIK II items in spoken top:', out['level2_in_spoken_top'][:20])
    print('TOPIK I items rare:', out['level1_rare'][:20])
    print('never seen:', len(out['never_seen']), out['never_seen'][:20])
