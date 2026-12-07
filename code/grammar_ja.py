"""Paper 4, grammar layer, Japanese. hanabira JLPT N5-N1 grammar points (CC BY 4.0; unofficial levels) ->
fugashi (unidic-lite) morpheme patterns of (lemma, pos1). Each item title is cleaned (romaji, A/B/Verb/Noun slots,
punctuation removed), split on ～ into segments, alternatives expanded; a segment's pattern must occur in at least one
of the item's own example sentences (recall check). Same scoring as grammar_ko.py: within-inventory order test,
longest match wins. Usage: python grammar_ja.py build | score"""
import sys, re, json, itertools, glob, hashlib, collections, os
import fugashi
tg = fugashi.Tagger()
LV = {5: 1, 4: 2, 3: 3, 2: 4, 1: 5}; NAMES = ['N5', 'N4', 'N3', 'N2', 'N1']

def morphs(txt):
    out = []
    for w in tg(txt):
        f = w.feature
        if f.pos1 in ('補助記号', '空白'): continue
        lem = (f.lemma or w.surface).split('-')[0]
        out.append((lem, f.pos1))
    return out

def clean(title):
    t = re.sub(r'\([^()]*[A-Za-z][^()]*\)', '', title)          # romaji gloss
    t = re.sub(r'（[^（）]*）', '～', t)                            # （場所） style slot labels
    t = re.sub(r'[いな]-[Aa]djective', '～', t)
    t = re.sub(r'(?<![A-Za-z])(Verb|Noun|Adjective|Adj|Phrase|Sentence|Number|Question word|Counter|Person|Place|Time|A|B)(?![a-z])[-a-z]*', '～', t)
    t = re.sub(r'[。、？?！!「」…・+＋:：]', '～', t)
    t = re.sub(r'[A-Za-z]+', '～', t)
    return t

def variants(seg):
    seg = seg.strip()
    parts = re.split(r'(\([^)]*\))', seg)
    opts = [[p[1:-1], ''] if p.startswith('(') else [p] for p in parts]
    out = set()
    for combo in itertools.product(*opts):
        v = ''.join(combo)
        for ch in itertools.product(*[c.split('/') for c in v.split()]):
            w = ''.join(ch).strip()
            if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', w): out.add(w)
    return sorted(out, key=len, reverse=True)

FUNC = {'助詞', '助動詞', '接尾辞'}
COMMON_JA = set('です だ 為る 有る 居る の が は を に と も で て た ない ます か よ ね や へ から まで より う'.split())
def find(seq, pat, start=0):
    for i in range(start, len(seq) - len(pat) + 1):
        if seq[i:i + len(pat)] == pat: return i
    return -1

DUMMY = (('食べ', '食べる'), ('行き', '行く'), ('本', '本'), ('高', '高い'), ('静か', '静か'))
def cands(v):
    """the segment as Kiwi-style real text: glued to a dummy verb / noun / adjective, dummy removed"""
    out = []
    for d, lem in DUMMY:
        m = morphs(d + v)
        if m and m[0][0] == lem and len(m) > 1: out.append(m[1:])
    m = morphs(v)
    if m: out.append(m)
    seen, u = set(), []
    for c in sorted(out, key=len, reverse=True):
        if tuple(c) not in seen: seen.add(tuple(c)); u.append(c)
    return u

def anchor(title, exs):
    segs = [g for g in re.split(r'[～〜~]+', clean(title)) if re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', g)]
    if not segs: return None
    ms = [morphs(e) for e in exs]
    core = len(re.sub(r'[～〜~ ]', '', clean(title)))
    pats = []
    for g in segs:
        hit = None
        # contiguous first; then the space-separated words of the segment as ordered pieces with gaps
        trials = [[v] for v in variants(g)] + [[w for w in v.split()] for v in [g.strip()] if len(v.split()) > 1]
        for tr in trials:
            pieces = []
            for w in tr:
                ok = None
                for c in cands(w):
                    if len(c) == 1 and c[0][1] in FUNC and len(c[0][0]) == 1 and core > 2 and len(tr) == 1 and len(segs) == 1: continue
                    if any(find(m, c) >= 0 for m in ms): ok = c; break
                if ok is None: break
                pieces.append(ok)
            if len(pieces) == len(tr):
                # all pieces in order inside one example
                if any(_inorder(m, pieces) for m in ms): hit = pieces; break
        if hit is None: return None
        pats.extend(hit)
    # over-short patterns cannot stand for the item: lone content words (く する -> する) and patterns made only of the
    # commonest function words (でしょう -> です, うが…うが -> が…が) unless the item itself is that short
    flat = [x for p in pats for x in p]
    if core > 2 and len(flat) == 1 and flat[0][1] in ('動詞', '名詞', '形容詞', '副詞'): return None
    if core > 2 and len(flat) <= 2 and all(x[0] in COMMON_JA for x in flat): return None
    return pats

def _inorder(m, pieces):
    pos = 0
    for p in pieces:
        i = find(m, p, pos)
        if i < 0: return False
        pos = i + len(p)
    return True

if sys.argv[1] == 'build':
    pats, fail = {}, []; n = 0
    for N in (5, 4, 3, 2, 1):
        for x in json.load(open(f'grammar/hanabira/ja_N{N}.json', encoding='utf8')):
            n += 1
            exs = [e['jp'] for e in x.get('examples', []) if e.get('jp')]
            p = anchor(x['title'], exs)
            if not p: fail.append((N, x['title'])); continue
            key = json.dumps(p, ensure_ascii=False)
            if key not in pats: pats[key] = {'items': [], 'level': LV[N], 'pattern': p}
            pats[key]['level'] = min(pats[key]['level'], LV[N]); pats[key]['items'].append(x['title'])
    json.dump(list(pats.values()), open('grammar/ja_patterns.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    byl = collections.Counter(p['level'] for p in pats.values())
    print(f'items {n}  anchored {n - len(fail)}  distinct patterns {len(pats)}  failed {len(fail)}  per level {sorted(byl.items())}')
    for f in fail[:60]: print('FAIL', f)

if sys.argv[1] == 'score':
    P = json.load(open('grammar/ja_patterns.json', encoding='utf8'))
    EXCL = os.environ.get('EXCL')   # sensitivity: drop patterns the precision audit flagged (regex on item names)
    if EXCL:
        n0 = len(P); P = [p for p in P if not any(re.search(EXCL, it) for it in p['items'])]; print('excluded', n0 - len(P), 'patterns', flush=True)
    for p in P: p['segs'] = [[tuple(x) for x in seg] for seg in p['pattern']]
    first = collections.defaultdict(list)
    for k, p in enumerate(P): first[p['segs'][0][0]].append(k)
    def hits(m):
        spans = []
        cand = {k for x in m for k in first.get(x, ())}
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
        return {k for a0, a1, k in spans
                if not any(b0 <= a0 and a1 <= b1 and (b1 - b0) > (a1 - a0) for b0, b1, j in spans if j != k)}
    MAXLINES = int(os.environ.get('MAXL', 400_000)); lines = []
    import random; AUD = random.Random(11); AUDS = []
    for f in sorted(glob.glob('data/yodas/data/ja000/text/*.txt')):
        for ln in open(f, encoding='utf8'):
            if ' ' not in ln: continue
            sid, txt = ln.rstrip('\n').split(' ', 1)
            lines.append((sid.rsplit('-', 3)[0], hits(morphs(txt))))
            if lines[-1][1] and AUD.random() < 0.003 and int(hashlib.md5(lines[-1][0].encode()).hexdigest(), 16) % 2 == 1: AUDS.append((txt, sorted(lines[-1][1])))
            if len(lines) >= MAXLINES: break
        if len(lines) >= MAXLINES: break
    test = lambda v: int(hashlib.md5(v.encode()).hexdigest(), 16) % 2 == 1
    freq = collections.Counter(); rng = collections.defaultdict(set); tf = collections.Counter()
    for v, hs in lines:
        for k in hs:
            if test(v): tf[k] += 1
            else: freq[k] += 1; rng[k].add(v)
    spoken = sorted(range(len(P)), key=lambda k: -freq[k] * len(rng[k]))
    TH = [hs for v, hs in lines if test(v) and hs]
    def cov(S): return sum(tf[k] for k in S) / max(1, sum(tf.values())), sum(hs <= S for hs in TH) / len(TH)
    out = {'patterns': len(P), 'test_lines_with_grammar': len(TH), 'rows': []}
    name = lambda k: ' / '.join(P[k]['items'])
    for L in range(1, 5):
        H = {k for k, p in enumerate(P) if p['level'] <= L}; S = set(spoken[:len(H)])
        h, s = cov(H), cov(S)
        out['rows'].append({'level': NAMES[L - 1], 'size': len(H), 'list': h, 'spoken': s, 'overlap': len(H & S) / len(H)})
        print(f'{NAMES[L-1]} n={len(H)}  occurrences covered {h[0]:.1%} vs {s[0]:.1%}   grammar lines all-known {h[1]:.1%} vs {s[1]:.1%}  overlap {len(H & S)/len(H):.0%}')
    H1 = {k for k, p in enumerate(P) if p['level'] == 1}
    out['later_items_in_spoken_top_N5size'] = [(name(k), NAMES[P[k]['level'] - 1], tf[k]) for k in spoken[:len(H1)] if P[k]['level'] > 1][:40]
    out['n5_rare'] = sorted([(name(k), tf[k]) for k in H1], key=lambda x: x[1])[:40]
    out['per_item'] = sorted([(name(k), P[k]['level'], tf[k], freq[k], len(rng[k])) for k in range(len(P))], key=lambda x: -x[2])
    AUD.shuffle(AUDS)
    with open('ja_grammar_audit_sample' + ('_excl' if EXCL else '') + '.jsonl', 'w', encoding='utf8') as o:
        for txt, ks in AUDS[:120]:
            k = AUD.choice(ks); o.write(json.dumps({'line': txt, 'item_id': k, 'item': ' / '.join(P[k]['items'])}, ensure_ascii=False) + '\n')
    json.dump(out, open('ja_grammar_results' + ('_excl' if EXCL else '') + '.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('later items in spoken top:', out['later_items_in_spoken_top_N5size'][:20])
    print('N5 rare:', out['n5_rare'][:20])
