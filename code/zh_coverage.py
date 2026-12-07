"""Paper 4, Chinese: HSK 3.0 (GF 0025-2021 word list, hsk30.csv, MIT) vs a spoken-frequency list of the same size,
scored on held-out YouTube speech (YODAS zh000). Videos are split in half by a hash of the video id: the spoken list is
built on the training half (frequency x range), coverage is measured on the test half. HSK words are added to the
jieba dictionary so segmentation can produce every HSK word (no tokenizer penalty for the list)."""
import csv, glob, hashlib, json, re, collections, sys
import jieba, opencc
jieba.setLogLevel(60)
T2S = opencc.OpenCC('t2s')
HAN = re.compile(r'^[㐀-鿿]+$')
import os as _os
LISTZ = _os.environ.get('LIST', '')   # '' = GF 0025-2021 standard (hsk30.csv); 'hsk2026' = Nov 2025 HSK exam syllabus
if LISTZ == 'hsk2026':
    HSK = [{'Level': r['level'], 'Simplified': r['item']} for r in csv.DictReader(open('official/hsk_2026_syllabus/hsk2026_vocab_levels.csv', encoding='utf-8-sig'))]
else:
    HSK = list(csv.DictReader(open('data/syllabus/hsk30/hsk30.csv', encoding='utf8')))
lvl = {}
for r in HSK:
    L = 7 if r['Level'] in ('7', '7-9') or r['Level'].startswith('7') else int(r['Level'])
    for w in re.split(r'[|｜/]', r['Simplified']):
        w = re.sub(r'[（(].*?[)）]|\d', '', w).strip()
        if w: lvl[w] = min(L, lvl.get(w, 9))
for w in list(lvl):  # transcripts often drop erhua: 一下儿 -> 一下
    if len(w) > 1 and w.endswith('儿') and w[:-1] not in lvl: lvl[w[:-1]] = lvl[w]
for w in lvl: jieba.add_word(w, freq=1000)
from functools import lru_cache
@lru_cache(maxsize=None)
def split_hsk(t):
    # a token jieba glued together (这个, 不是) becomes HSK words if it splits fully into them (fewest pieces); else kept
    if t in lvl or len(t) > 8: return (t,)
    best = [None] * (len(t) + 1); best[0] = ()
    for i in range(len(t)):
        if best[i] is None: continue
        for j in range(i + 1, len(t) + 1):
            if t[i:j] in lvl and (best[j] is None or len(best[i]) + 1 < len(best[j])): best[j] = best[i] + (t[i:j],)
    return best[-1] if best[-1] else (t,)
import os
ALIGN = os.environ.get('ALIGN') == '1'
# ALIGN=1: same treatment as ja/ko. Particles (HSK 'Aux' function words) and pure numerals are grammar, not
# vocabulary: they are removed from the speech AND from the list, so neither side is credited for them.
FUNC = set('的地得了着过吗呢吧啊呀啦嘛哇呗喽咯嘞啰之所矣') | {'罢了', '而已', '似的'}
NUMC = set('一二三四五六七八九十百千万亿零〇两几半')
drop = lambda u: ALIGN and (u in FUNC or (all(c in NUMC for c in u) and u not in ('十分', '万一', '千万', '一一', '一半', '半天')))
NF = [0]
def UNITS(txt):
    us = [u for t in jieba.lcut(T2S.convert(txt)) if HAN.match(t) for u in split_hsk(t)]
    kept = [u for u in us if not drop(u)]; NF[0] = len(us) - len(kept)   # particles / numerals dropped under ALIGN
    return kept
HAN = re.compile(r'^[\u3400-\u9fff]+$')
lines = []
SPONT = _os.environ.get('SPONT') == '1'
FILLZ = re.compile(r'嗯|呃|额|欸|诶|哎|唉|哈哈|嘛|啦|呀|喔|噢')
SPF = collections.Counter(); SPN = collections.Counter()
for f in sorted(glob.glob('data/yodas/data/zh000/text/*.txt')):
    for ln in open(f, encoding='utf8'):
        ln = ln.rstrip('\n')
        if not ln or ' ' not in ln: continue
        sid, txt = ln.split(' ', 1); vid = sid.rsplit('-', 3)[0]; st = T2S.convert(txt)
        SPF[vid] += len(FILLZ.findall(st))
        toks = UNITS(FILLZ.sub(' ', st) if SPONT else txt)   # SPONT: selector fillers removed on both halves
        SPN[vid] += len(toks)
        if toks: lines.append((vid, toks, NF[0]))
test = lambda v: int(hashlib.md5(v.encode()).hexdigest(), 16) % 2 == 1
freq = collections.Counter(); rng = collections.defaultdict(set)
for v, toks, _ in lines:
    if not test(v):
        for t in toks: freq[t] += 1; rng[t].add(v)
nvid = len({v for v, _, _ in lines if not test(v)})
score = {w: freq[w] * len(rng[w]) / nvid for w in freq}   # frequency weighted by share of videos using it
spoken = sorted(score, key=lambda w: -score[w])
import random
def make_test(keep):
    T = [x for x in lines if test(x[0]) and keep(x[0])]
    return T, [t for _, u, _ in T for t in u], sum(nf for _, _, nf in T)
def cov(S, T, TL, NFT):
    c = sum(t in S for t in TL)
    return (c / len(TL), sum(all(t in S for t in u) for _, u, _ in T) / len(T),
            sum(sum(t not in S for t in u) <= 1 for _, u, _ in T) / len(T), (c + NFT) / (len(TL) + NFT))
def boot_gap(H, S, T, n=1000):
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
    for L in range(1, 8):
        H = {w for w, l in lvl.items() if l <= L and not drop(w)}; S = set(spoken[:len(H)])
        h, s = cov(H, T, TL, NFT), cov(S, T, TL, NFT); ci = boot_gap(H, S, T)
        rows.append({'level': L if L < 7 else '7-9', 'size': len(H), 'hsk': h, 'spoken': s, 'overlap': len(H & S) / len(H), 'gap_ci95': ci})
        print(f"{tag} HSK<={L if L<7 else '7-9'} n={len(H):>6}  tokens {h[0]:.1%} vs {s[0]:.1%} (gap CI {ci[0]:.1%}..{ci[1]:.1%})   all-known {h[1]:.1%} vs {s[1]:.1%}   <=1 unknown {h[2]:.1%} vs {s[2]:.1%}   all-token {h[3]:.1%} vs {s[3]:.1%}", flush=True)
    return rows
T, TL, NFT = make_test(lambda v: True)
out = {'videos_train': nvid, 'videos_test': len({v for v, _, _ in T}), 'test_tokens': len(TL), 'test_function_tokens': NFT, 'test_lines': len(T)}
out['rows'] = run(T, TL, NFT, 'full')
if SPONT:
    keepv = {v for v in SPN if SPF[v] >= 3 and SPF[v] >= 0.02 * max(1, SPN[v])}
    T2, TL2, NFT2 = make_test(lambda v: v in keepv)
    out['spont'] = {'videos_test': len({v for v, _, _ in T2}), 'test_tokens': len(TL2), 'test_lines': len(T2)}
    print('spontaneous test videos', out['spont'], flush=True)
    if TL2: out['rows_spont'] = run(T2, TL2, NFT2, 'spont')
H3 = {w for w, l in lvl.items() if l <= 3 and not drop(w)}
out['spoken_top200_not_in_hsk1_3'] = [w for w in spoken[:300] if w not in H3][:60]
out['spoken_top200_not_in_hsk_at_all'] = [w for w in spoken[:500] if w not in lvl][:60]
tf = collections.Counter(TL)
out['hsk1_2_rare_in_speech'] = sorted([w for w, l in lvl.items() if l <= 2 and not drop(w)], key=lambda w: tf[w])[:60]
json.dump(out, open(('zh_results_aligned' if ALIGN else 'zh_results') + (('_' + LISTZ) if LISTZ else '') + ('_spont' if SPONT else '') + '.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(out['videos_train'], out['videos_test'], out['test_tokens'], out['test_lines'])
print('not in HSK1-3:', ' '.join(out['spoken_top200_not_in_hsk1_3'][:40]))
print('not in HSK:', ' '.join(out['spoken_top200_not_in_hsk_at_all'][:40]))
print('HSK1-2 rare:', ' '.join(out['hsk1_2_rare_in_speech'][:40]))
