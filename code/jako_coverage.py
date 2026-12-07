"""Paper 4, Japanese and Korean: graded list vs a spoken-frequency list of the same size, on held-out YouTube speech
(YODAS ja000 / ko000, manual subtitles), same design as zh_coverage.py.
Units: dictionary lemmas of words. Particles, auxiliaries, verb endings and symbols are left out for BOTH lists,
because the graded lists treat them as grammar, not vocabulary. A multi-unit list entry (e.g. 図書館 = 図書 + 館)
credits its parts, which favours the graded list (conservative).
ja: JLPT N5-N1 (jamsinclair/open-anki-jlpt-decks, MIT, tanos-based; no official list since 2010), fugashi + unidic_lite.
ko: KRDict vocabulary grade (초급/중급/고급; CC BY-SA 2.0 KR), kiwipiepy."""
import sys, glob, hashlib, json, re, collections, csv
import os; LANG = sys.argv[1]; MAXLINES = int(os.environ.get('MAXL', 400_000))
import os
ABL = os.environ.get('ABL') == '1'      # robustness: proper nouns and interjections/fillers out of both sides
LIST = os.environ.get('LIST', '')       # ko: LIST=topik uses TOPIK I/II vocabulary instead of KRDict grades
SPONT = os.environ.get('SPONT') == '1'
SUF = ('_abl' if ABL else '') + (('_' + LIST) if LIST else '') + ('_spont' if SPONT else '')
FILL = {'ja': re.compile(r'えー|えっと|えと|あのー|まあ|うーん|うん|ええ|あー|なんか'),
        'ko': re.compile(r'(?<![가-힣])(음+|어+|아+|그+|뭐|막|약간|진짜|좀)(?![가-힣])'),
        'en': re.compile(r"\b(uh|um|uhm|erm|you know|i mean)\b", re.I)}.get(LANG)
SPF = collections.Counter(); SPN = collections.Counter()
NF = [0]   # function tokens dropped from the last line passed to units()
if LANG == 'ja':
    import fugashi
    tg = fugashi.Tagger()
    SKIP = ('助詞', '助動詞', '補助記号', '空白', '記号')
    def units(txt):
        out = []; NF[0] = 0
        for w in tg(txt):
            f = w.feature
            if f.pos1 in ('助詞', '助動詞'): NF[0] += 1
            if f.pos1 in SKIP or f.pos2 == '数詞' or not f.lemma or f.lemma == '*': continue
            if ABL and (f.pos2 == '固有名詞' or f.pos1 in ('感動詞', 'フィラー')): continue
            out.append(f.lemma.split('-')[0])
        return out
    levels = {}
    for n, L in ((5, 1), (4, 2), (3, 3), (2, 4), (1, 5)):
        for r in csv.DictReader(open(f'jlpt/n{n}.csv', encoding='utf8')):
            for e in re.split(r'[;、,]', r['expression']):
                e = re.sub(r'[（(].*?[)）〜~]', '', e).strip()
                if e: levels[e] = min(L, levels.get(e, 9))
    NAMES = ['N5', 'N4', 'N3', 'N2', 'N1']
elif LANG == 'en':
    # Anchor language. CEFR-J 1.5 (A1-B2, Tono Lab TUFS, free with citation) + Octanove C1/C2 (CC BY-SA 4.0).
    # Same rule as ja/ko: words the lists file as grammar (articles, prepositions, be/do/have forms, modals,
    # infinitive to, numerals) are left out of speech AND list. Pronouns and conjunctions stay, as in ja/ko.
    import simplemma
    FUNCPOS = {'preposition', 'be-verb', 'do-verb', 'have-verb', 'modal auxiliary', 'infinitive-to', 'number'}
    rows = [(r, f) for f in ('en/cefrj-vocabulary-profile-1.5.csv', 'en/octanove-vocabulary-profile-c1c2-1.0.csv')
            for r in csv.DictReader(open(f, encoding='utf8'))]
    posof = collections.defaultdict(set)
    for r, f in rows:
        for e in r['headword'].split('/'): posof[e.strip().lower()].add(r['pos'])
    FUNC = {w for w, p in posof.items() if ' ' not in w and p <= FUNCPOS} | {'a', 'an', 'the'}
    import html, lemminflect
    LISTW = {w for w in posof if ' ' not in w}
    LV = {}
    for r, f in rows:
        for e in r['headword'].split('/'):
            e = e.strip().lower(); LV[e] = min(LV.get(e, 9), {'A1': 1, 'A2': 2, 'B1': 3, 'B2': 4, 'C1': 5, 'C2': 6}.get(r['CEFR'], 9))
    FIX = {'ca': 'can', 'wo': 'will', 'sha': 'shall'}
    ORDER = ('VERB', 'NOUN', 'ADJ', 'ADV', 'PROPN', 'PRON', 'ADP', 'AUX', 'DET', 'CCONJ', 'SCONJ', 'INTJ', 'NUM')
    from functools import lru_cache
    @lru_cache(maxsize=None)
    def lemma(w):
        # surface or any dictionary lemma that is a list headword wins (favours the list: conservative);
        # otherwise the first lemma by POS order; unknown words stay as they are
        al = lemminflect.getAllLemmas(w)
        cands = [w] + [l.lower() for p in ORDER for l in al.get(p, ())]
        hit = [c for c in cands if c in LISTW]
        if hit: return min(hit, key=lambda c: LV.get(c, 9))   # lowest-level reading: working -> work (A1)
        return cands[1] if len(cands) > 1 else w
    DROPPED = collections.Counter()
    KNOWN = lambda w: bool(lemminflect.getAllLemmas(w)) or w in LISTW
    INTJ = {w for w, p in posof.items() if 'interjection' in p} | set('oh uh um ah wow yeah hmm mm huh hey yep nope ooh aw whoa yo ha haha'.split())
    TELE = re.compile(r'srtcnt|difftime|fnum|longtitude|latitude|dtrue|\biso\s*[:=]|\bev\s*[:=]')
    def toks(txt):
        t = html.unescape(txt).replace('’', "'").replace('‘', "'").lower()
        if TELE.search(t): return []          # drone / GPS telemetry captions, not speech
        t = re.sub(r"\bcannot\b", 'can not', t)
        return re.findall(r"[^\W\d_]+(?:'[^\W\d_]+)?", t)
    def units(txt):
        out = []; NF[0] = 0
        for w in toks(txt):
            for c in ("n't", "'s", "'re", "'m", "'ll", "'ve", "'d"):
                if w.endswith(c): w = w[:-len(c)]; break
            w = FIX.get(w, w)
            if w in FUNC: NF[0] += 1
            if not w or w in FUNC or "'" in w or not w.isascii() or (len(w) == 1 and w != 'i'): continue
            l = lemma(w)
            if l in FUNC: NF[0] += 1; continue
            if ABL and (l in INTJ or not KNOWN(l)): DROPPED[l] += 1; continue   # interjections/fillers; out-of-dictionary words (mostly names)
            out.append(l)
        return out
    def english_video(texts):
        # YODAS en000 holds some non-English videos; keep a video if >=85% of its words are English dictionary words
        ws = [w for t in texts for w in toks(t)]
        return bool(ws) and sum(w.isascii() and KNOWN(w.split("'")[0]) for w in ws) / len(ws) >= 0.85
    G = {'A1': 1, 'A2': 2, 'B1': 3, 'B2': 4, 'C1': 5, 'C2': 6}; levels = {}
    for r, f in rows:
        if r['CEFR'] in G:
            for e in r['headword'].split('/'):
                e = e.strip().lower()
                if e: levels[e] = min(G[r['CEFR']], levels.get(e, 9))
    NAMES = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2']
else:
    from kiwipiepy import Kiwi
    import pandas as pd
    kw = Kiwi()
    KEEP = {'NNG', 'NNP', 'NNB', 'NP', 'VV', 'VA', 'VX', 'VCN', 'MM', 'MAG', 'MAJ', 'IC', 'XR'}
    def lem(form, tag): return form + '다' if tag in ('VV', 'VA', 'VX', 'VCN') else form
    def units(txt):
        tk = kw.tokenize(txt)
        NF[0] = sum(1 for t in tk if t.tag[0] in 'JE' or t.tag.startswith('VCP'))   # particles, endings, copula
        return [lem(t.form, t.tag.split('-')[0]) for t in tk if t.tag.split('-')[0] in KEEP
                and not (ABL and t.tag.split('-')[0] in ('NNP', 'IC'))]
    G = {'초급': 1, '중급': 2, '고급': 3}; levels = {}
    for t in pd.read_parquet('data/krdict_hf/train.parquet')['text']:
        m = re.search(r'어휘 등급: ([^,]+)', t); h = re.match(r'표제어: ([^,]+)', t)
        if m and h and m.group(1) in G and '구분: 단어' in t:
            w = re.sub(r'\d+$', '', h.group(1).strip()).replace('-', '')
            if w: levels[w] = min(G[m.group(1)], levels.get(w, 9))
    NAMES = ['초급', '중급', '고급']
    if LIST == 'nikl':   # NIKL 국제 통용 한국어 표준 교육과정 4단계 vocabulary, 1-6급 (official curriculum; TOPIK has no list)
        levels = {}
        for r in csv.DictReader(open('official/nikl_4stage_grades_via_github_mirror/vocab_levels.csv', encoding='utf-8-sig')):
            w = re.sub(r'\d+$', '', r['item'].strip()).replace('-', '')
            if w: levels[w] = min(int(r['level']), levels.get(w, 9))
        NAMES = ['1급', '2급', '3급', '4급', '5급', '6급']
    if LIST == 'topik':
        levels = {}
        for f, L in (('grammar/user_ko/topik-1671.csv', 1), ('grammar/user_ko/topik-2662.csv', 2)):
            for r in csv.DictReader(open(f, encoding='utf8')):
                w = re.sub(r'[（(].*?[)）]|\d', '', r['item']).strip()
                if w: levels[w] = min(L, levels.get(w, 9))
        NAMES = ['TOPIK I', 'TOPIK II']
if LANG == 'ko':   # number words and dates (팔월, 십일월, 일흔) are written as digits in subtitles: out, like ja 数詞
    NUMK = re.compile(r'^([일이삼사오육륙칠팔구십백천만억]+|하나|둘|셋|넷|다섯|여섯|일곱|여덟|아홉|열|스물|서른|마흔|쉰|예순|일흔|여든|아흔)(월|일|년|시|분|초|번|살|층|원)?$')
    levels = {e: l for e, l in levels.items() if not NUMK.match(e) or e in ('일', '이', '시', '번', '열', '구', '천', '사', '오', '만', '백', '둘')}   # ambiguous single syllables stay (favours the list)
# map each list entry to the units it is made of (single unit = itself)
entry_units = {e: set(units(e)) for e in levels}
dropped = [e for e in levels if not entry_units[e]]   # numbers, particles, endings: not counted on either side
levels = {e: l for e, l in levels.items() if entry_units[e]}
def known(L): return {u for e, l in levels.items() if l <= L for u in entry_units[e]}
lines = []; raw = []; nraw = 0
# cap on RAW subtitle lines (not kept lines), so baseline, ABL and SPONT runs read exactly the same videos
for f in sorted(glob.glob(f'data/yodas/data/{LANG}000/text/*.txt')):
    for ln in open(f, encoding='utf8'):
        if ' ' not in ln: continue
        nraw += 1
        if nraw > MAXLINES: break
        sid, txt = ln.rstrip('\n').split(' ', 1); vid = sid.rsplit('-', 3)[0]
        if FILL is not None: SPF[vid] += len(FILL.findall(txt))
        # SPONT: the filler strings that select videos are removed from the text on both halves before scoring,
        # so the selection rule cannot score itself
        u = units(FILL.sub(' ', txt) if SPONT else txt)
        SPN[vid] += len(u)
        if LANG == 'en': raw.append((vid, txt))
        if u: lines.append((vid, u, NF[0]))
    if nraw > MAXLINES: break
if LANG == 'en':
    bytxt = collections.defaultdict(list)
    for v, t in raw: bytxt[v].append(t)
    keepv = {v for v, ts in bytxt.items() if english_video(ts)}
    print('english videos kept', len(keepv), 'of', len(bytxt), flush=True)
    lines = [x for x in lines if x[0] in keepv]
test = lambda v: int(hashlib.md5(v.encode()).hexdigest(), 16) % 2 == 1
freq = collections.Counter(); rng = collections.defaultdict(set)
for v, u, _ in lines:
    if not test(v):
        for t in u: freq[t] += 1; rng[t].add(v)
spoken = sorted(freq, key=lambda w: -freq[w] * len(rng[w]))
import random
def make_test(keep):
    T = [(v, u, nf) for v, u, nf in lines if test(v) and keep(v)]
    return T, [t for _, u, _ in T for t in u], sum(nf for _, _, nf in T)
def cov(S, T, TL, NFT):
    c = sum(t in S for t in TL)
    return (c / len(TL), sum(all(t in S for t in u) for _, u, _ in T) / len(T),
            sum(sum(t not in S for t in u) <= 1 for _, u, _ in T) / len(T), (c + NFT) / (len(TL) + NFT))
def boot_gap(H, S, T, n=1000):
    # video-level bootstrap of the token-coverage gap (spoken minus list), 95% interval
    pv = collections.defaultdict(lambda: [0, 0, 0])
    for v, u, _ in T:
        p = pv[v]; p[0] += len(u); p[1] += sum(t in H for t in u); p[2] += sum(t in S for t in u)
    vs = list(pv.values()); rnd = random.Random(7); g = []
    for _ in range(n):
        smp = [vs[rnd.randrange(len(vs))] for _ in vs]; N = sum(x[0] for x in smp)
        g.append((sum(x[2] for x in smp) - sum(x[1] for x in smp)) / N)
    g.sort(); return g[int(0.025 * n)], g[int(0.975 * n)]
def run(T, TL, NFT, tag):
    rows = []
    for L, nm in enumerate(NAMES, 1):
        H = known(L); n = sum(1 for l in levels.values() if l <= L); S = set(spoken[:len(H)])   # equal budget in units
        h, s = cov(H, T, TL, NFT), cov(S, T, TL, NFT); ci = boot_gap(H, S, T)
        rows.append({'level': nm, 'entries': n, 'units': len(H), 'list': h, 'spoken': s, 'gap_ci95': ci})
        print(f"{tag} {nm:>4} entries={n:>6} units={len(H):>6}  tokens {h[0]:.1%} vs {s[0]:.1%} (gap CI {ci[0]:.1%}..{ci[1]:.1%})  all-known {h[1]:.1%} vs {s[1]:.1%}  <=1 unknown {h[2]:.1%} vs {s[2]:.1%}  all-token {h[3]:.1%} vs {s[3]:.1%}", flush=True)
    return rows
T, TL, NFT = make_test(lambda v: True)
out = {'lang': LANG, 'raw_line_cap': MAXLINES, 'entries': len(levels), 'dropped_entries': len(dropped), 'dropped_examples': dropped[:30],
       'videos_train': len({v for v, _, _ in lines if not test(v)}), 'videos_test': len({v for v, _, _ in T}),
       'test_tokens': len(TL), 'test_function_tokens': NFT, 'test_lines': len(T)}
out['rows'] = run(T, TL, NFT, 'full')
if SPONT:
    keeps = {v for v in SPN if SPF[v] >= 3 and SPF[v] >= 0.02 * max(1, SPN[v])}
    T2, TL2, NFT2 = make_test(lambda v: v in keeps)
    out['spont'] = {'videos_test': len({v for v, _, _ in T2}), 'test_tokens': len(TL2), 'test_lines': len(T2)}
    print('spontaneous test videos', out['spont'], flush=True)
    if TL2: out['rows_spont'] = run(T2, TL2, NFT2, 'spont')
K1 = known({'ko': 1, 'ja': 2, 'en': 2}[LANG]); tf = collections.Counter(TL)
out['spoken_top_not_in_first_levels'] = [w for w in spoken[:300] if w not in K1][:60]
out['beginner_rare_in_speech'] = sorted({u for e, l in levels.items() if l == 1 for u in entry_units[e]}, key=lambda w: tf[w])[:60]
if LANG == 'en' and ABL: out['abl_dropped_top'] = DROPPED.most_common(80)
json.dump(out, open(f'{LANG}_results{SUF}.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(out['videos_train'], out['videos_test'], out['test_tokens'], out['test_lines'])
print('spoken, not in first levels:', ' '.join(out['spoken_top_not_in_first_levels'][:40]))
print('beginner, rare in speech:', ' '.join(out['beginner_rare_in_speech'][:40]))
