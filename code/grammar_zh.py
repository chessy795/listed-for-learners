"""Paper 4, grammar layer, Chinese. GF 0025-2021 grammar items (572; MIT copy of the official appendix).
Triage (reported per level): (a) word lists (副词 etc.: any listed word counts), (b) frames with Chinese anchors
(万一……就……, 之所以……是因为……), (c) abstract constructions with no anchor (形容词谓语句, 主谓短语作主语): dropped.
Anchors match whole jieba tokens (or a run of tokens that spells them), in order within the subtitle line, so 都
does not fire inside 首都. The list has no example sentences, so the recall check is: every kept item must fire at
least once in the corpus (reported). Usage: python grammar_zh.py triage | score"""
import sys, re, csv, json, glob, hashlib, collections, os
import jieba, opencc
jieba.setLogLevel(60)
T2S = opencc.OpenCC('t2s')
LV = {'一级': 1, '二级': 2, '三级': 3, '四级': 4, '五级': 5, '六级': 6, '高等': 7}
CAT = ('名词|动词|形容词|副词|代词|数词|量词|介词|连词|助词|叹词|拟声词|数量短语|名词性词语|动词性词语|形容词性词语|'
       '主语|谓语|宾语|定语|状语|补语|句子|小句|短语|词语|成分|疑问代词|人称代词|指示代词|数量|时间|处所|方位词|方位|'
       '能愿动词|离合词|动宾|动量|名量|时量|单音节|双音节|重叠|结构|格式|句型|句式|主谓|中心语|人|事物|某|一般|'
       '肯定|否定|疑问|陈述|祈使|感叹|反问|表示|用于|用法|等等?|及|或|如|例如|其他|形式|情况|意义|相同|不同')
COMMON = set('的了是不也就都在有和很来去上下得着过好完会到起开出回进一个多这那要能说看想对')
META = re.compile(r'句|短语|词语|成分|作(主|谓|宾|定|状|补)语|表示|用法|结构|离合词|重叠|方位|数量|概数|时间|处所|领有|存在|特征|说明|类属|等同')
def triage(content, kind, label):
    """returns (type, alternatives): type a = word list, b = anchored frame / quoted marker / literal phrase, c = abstract"""
    c = content.replace('\n', ' ')
    if kind == '词类' or (('、' in c) and '：' in c and kind in ('短语', '句子成分')):
        body = c.split('：', 1)[1] if '：' in c else c
        alts = []
        for w in re.split(r'[、；;，,\s]', body):
            w = re.sub(r'（.*?）|\(.*?\)|\d', '', w)
            w = re.sub(r'[^\u4e00-\u9fff/]', '', w)
            if w and not META.search(w): alts += [[[x]] for x in w.split('/') if x]
        return ('a', alts) if alts else ('c', [])
    alts = []
    for sub in [x for x in re.split(r'[（(]\d+[)）]', c) if x.strip()]:
        q = re.findall(r'[“"]([^”"]+)[”"]', sub)
        if '……' in sub or '+' in sub or '＋' in sub or 'X' in sub:
            t = sub.split('：', 1)[1] if '：' in sub else sub
            t = re.sub(r'（[^（）]*）|\([^()]*\)|\d', '', t)
            t = re.sub(CAT, ' ', t)
            pieces = [p for p in re.split(r'[^\u4e00-\u9fff/]+', t) if re.search(r'[\u4e00-\u9fff]', p) and not META.search(p)]
            fr = [[x for x in p.split('/') if x] for p in pieces]
            # a frame made only of very common one-character words (动词+好, A的A) cannot be told from ordinary text;
            # a one-slot formula in a sentence-component row (动词+错/懂/完 as complement) needs POS tags: abstract
            if kind == '句子成分' and len(fr) < 2: continue
            if len(fr) < 2 and any(len(x) < 2 for an in fr for x in an): continue   # audit v1: one-character single-anchor frames ~45% precise
            if fr and any(any(x not in COMMON for x in an) for an in fr): alts.append(fr)
        elif q:
            # quoted markers: only “X”字句 names a detectable construction; 用“是”表示强调 etc. cannot be told from plain use
            if '字句' in sub:
                for x in q:
                    for y in re.split(r'[、/]', re.sub(r'\d', '', x)):
                        if re.search(r'[\u4e00-\u9fff]', y) and len(y) >= 2: alts.append([[y]])   # one-character 字句 markers (有, 把, 被) are plain words
        elif kind in ('固定格式', '口语格式', '语素') or label in ('固定短语', '其他'):
            t = re.sub(r'（[^（）]*）|\([^()]*\)|\d', '', sub)
            pieces = [p for p in re.split(r'[^\u4e00-\u9fff/]+', t) if re.search(r'[\u4e00-\u9fff]', p)]
            fr = [[x for x in p.split('/') if x] for p in pieces]
            # 真有你/他/她的: a slash inside a phrase swaps one word, it does not make 他 an alternative of the phrase
            fr = [[x for x in an if len(x) == max(map(len, an))] for an in fr]
            if pieces and not any(META.search(p) for p in pieces) and any(any(x not in COMMON for x in an) for an in fr): alts.append(fr)
    return ('b', alts) if alts else ('c', [])

def load():
    items = []
    for r in csv.DictReader(open('grammar/hsk30_grammar.csv', encoding='utf8')):
        ty, alts = triage(r['语法内容'], r['语法项目'], r['细目'] or r['类别'])
        items.append({'no': r['No.'], 'level': LV[r['级别']], 'label': r['细目'] or r['类别'], 'content': r['语法内容'], 'type': ty, 'alts': alts})
    # numbered senses (还1 L1 / 还4 L4) cannot be told apart in text: a single-word alternative counts only at the
    # lowest level that lists it; an item left with nothing is reported as 'dup'
    seen = set()
    for it in sorted(items, key=lambda x: x['level']):
        keep = []
        for alt in it['alts']:
            if len(alt) == 1 and len(alt[0]) == 1:
                if alt[0][0] in seen: continue
                seen.add(alt[0][0])
            keep.append(alt)
        if it['alts'] and not keep: it['type'] = 'dup'
        it['alts'] = keep
    return items

GWORDS = set()
GLUE = set('不没都也就还才再又很太最别在把被给跟从')   # function words jieba glues to the next word (不知道, 没想到, 都是)
def spell_at(toks, i, a):
    if a in GLUE and len(toks[i]) > 1 and toks[i][0] == a and toks[i] not in GWORDS: return i + 1
    acc = ''
    for j in range(i, min(len(toks), i + 6)):
        acc += toks[j]
        if acc == a: return j + 1
        if not a.startswith(acc): return -1
    return -1

def match(toks, alt):
    # returns the (start, end) token span of the first match, or None
    pos = 0; s0 = None
    for anchor in alt:
        hit = -1
        for i in range(pos, len(toks)):
            for a in anchor:
                e = spell_at(toks, i, a)
                if e > 0: hit = e; break
            if hit > 0:
                if s0 is None: s0 = i
                break
        if hit < 0: return None
        pos = hit
        if len(alt) > 1 and pos - s0 > 10: return None
    return (s0, pos)
def hits(toks, items):
    # longest match wins (as in ja/ko): an item whose span sits inside a longer item's span is not counted
    sp = []
    for k, it in enumerate(items):
        for alt in it['alts']:
            m = match(toks, alt)
            if m: sp.append((m[0], m[1], k)); break
    return {k for a0, a1, k in sp if not any(b0 <= a0 and a1 <= b1 and (b1 - b0) > (a1 - a0) for b0, b1, j in sp if j != k)}

if sys.argv[1] == 'triage':
    items = load(); c = collections.Counter((it['level'], it['type']) for it in items)
    print('level  a(word list)  b(frame/marker/phrase)  c(abstract, dropped)  dup(sense already at a lower level)')
    for L in range(1, 8):
        n = sum(c[(L, t)] for t in ('a', 'b', 'c', 'dup')); print(L, c[(L, 'a')], c[(L, 'b')], c[(L, 'c')], c[(L, 'dup')], f"{c[(L, 'c')]/n:.0%} abstract")
    import random; random.seed(int(os.environ.get('SEED', 1)))
    for it in random.sample(items, 30): print(it['level'], it['type'], it['content'].replace('\n', ' ')[:45], '->', it['alts'][:3])

if sys.argv[1] == 'score':
    items = [it for it in load() if it['alts']]
    EXCL = os.environ.get('EXCL')   # sensitivity: drop items the precision audit flagged (regex on item content)
    if EXCL: n0 = len(items); items = [it for it in items if not re.search(EXCL, it['content'])]; print('excluded', n0 - len(items), 'items', flush=True)
    GWORDS.update({a for it in load() for alt in it['alts'] for an in alt for a in an})
    for w in GWORDS: jieba.add_word(w, freq=1000)
    HAN = re.compile(r'[\u4e00-\u9fff]')
    MAXLINES = int(os.environ.get('MAXL', 10**9)); lines = []
    import random; AUD = random.Random(11); AUDS = []
    test = lambda v: int(hashlib.md5(v.encode()).hexdigest(), 16) % 2 == 1
    for f in sorted(glob.glob('data/yodas/data/zh000/text/*.txt')):
        for ln in open(f, encoding='utf8'):
            if ' ' not in ln: continue
            sid, txt = ln.rstrip('\n').split(' ', 1)
            toks = [t for t in jieba.lcut(T2S.convert(txt)) if HAN.search(t)]
            hs = hits(toks, items)
            lines.append((sid.rsplit('-', 3)[0], hs))
            if hs and AUD.random() < 0.003 and test(lines[-1][0]): AUDS.append((txt, sorted(hs)))
            if len(lines) >= MAXLINES: break
        if len(lines) >= MAXLINES: break
    test = lambda v: int(hashlib.md5(v.encode()).hexdigest(), 16) % 2 == 1
    out = {'items_kept': len(items), 'items_by_type': dict(collections.Counter(it['type'] for it in items))}
    for TAG, keepk in (('all', lambda k: True), ('frames', lambda k: items[k]['type'] == 'b')):
        lines_t = [(v, {k for k in hs if keepk(k)}) for v, hs in lines]
        freq = collections.Counter(); rng = collections.defaultdict(set); tf = collections.Counter()
        for v, hs in lines_t:
            for k in hs:
                if test(v): tf[k] += 1
                else: freq[k] += 1; rng[k].add(v)
        ks = [k for k in range(len(items)) if keepk(k)]
        spoken = sorted(ks, key=lambda k: -freq[k] * len(rng[k]))
        TH = [hs for v, hs in lines_t if test(v) and hs]
        def cov(S): return sum(tf[k] for k in S) / max(1, sum(tf.values())), sum(hs <= S for hs in TH) / max(1, len(TH))
        rows = []
        for L in range(1, 7):
            H = {k for k in ks if items[k]['level'] <= L}; S = set(spoken[:len(H)])
            if not H: continue
            h, s = cov(H), cov(S)
            rows.append({'level': L, 'size': len(H), 'list': h, 'spoken': s, 'overlap': len(H & S) / len(H)})
            print(f'{TAG} HSK<={L} n={len(H)}  occurrences covered {h[0]:.1%} vs {s[0]:.1%}   grammar lines all-known {h[1]:.1%} vs {s[1]:.1%}  overlap {len(H & S)/len(H):.0%}', flush=True)
        out['rows_' + TAG] = rows; out['test_lines_with_grammar_' + TAG] = len(TH)
        for L in (1, 2):
            HL = {k for k in ks if items[k]['level'] <= L}
            out[f'{TAG}_later_in_spoken_top_L{L}size'] = [(items[k]['content'].replace(chr(10), ' ')[:40], items[k]['level'], tf[k]) for k in spoken[:len(HL)] if items[k]['level'] > L]
        if TAG == 'all': freq_all, rng_all, tf_all = freq, rng, tf
    freq, rng, tf = freq_all, rng_all, tf_all
    out['rows'] = out['rows_all']
    name = lambda k: items[k]['content'].replace('\n', ' ')[:40]
    H1 = {k for k, it in enumerate(items) if it['level'] == 1}
    out['l1_rare'] = sorted([(name(k), tf[k]) for k in H1], key=lambda x: x[1])[:30]
    out['never_seen'] = [(name(k), items[k]['level']) for k in range(len(items)) if tf[k] + freq[k] == 0]
    out['per_item'] = sorted([(name(k), items[k]['level'], tf[k], freq[k], len(rng[k])) for k in range(len(items))], key=lambda x: -x[2])
    AUD.shuffle(AUDS)
    with open('zh_grammar_audit_sample' + ('_excl' if EXCL else '') + '.jsonl', 'w', encoding='utf8') as o:
        for txt, ks in AUDS[:120]:
            k = AUD.choice(ks); o.write(json.dumps({'line': txt, 'item_id': k, 'item': items[k]['content'].replace(chr(10), ' '), 'type': items[k]['type']}, ensure_ascii=False) + '\n')
    json.dump(out, open('zh_grammar_results' + ('_excl' if EXCL else '') + '.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('frames, later items in spoken top L2 size:', out['frames_later_in_spoken_top_L2size'][:20])
    print('L1 rare:', out['l1_rare'][:15]); print('never seen:', len(out['never_seen']))
