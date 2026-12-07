# Listed for Learners, Missing from Speech: Graded Vocabulary and Grammar Lists against YouTube Speech in Chinese, Japanese and Korean

Peter Pang · Independent Researcher, Hong Kong · ORCID https://orcid.org/0009-0006-5503-0604

Correspondence: via the ORCID profile above · Preprint v1.1, December 2026 · not peer reviewed

## Abstract

Graded lists decide what learners of Chinese, Japanese and Korean meet first. We ask how much of real speech those lists cover once their size is held equal to a list drawn from speech itself. We use held-out YouTube subtitles (YODAS) in each language, with English as an anchor, and score the lists at two layers kept apart. The vocabulary layer compares each level of the official or standard list (GF 0025-2021 for Chinese, the JLPT N5–N1 lists for Japanese, the NIKL 4-stage curriculum for Korean, CEFR-J with Octanove C1/C2 for English) with a spoken list of the same number of units, ranked by frequency times range on the other half of the videos. At the beginner level the learner lists cover 42.8–46.4% of content tokens in Chinese, Japanese and Korean, while equal-size spoken lists cover 62.4–69.0%. The gap shrinks with list size and is 2.6–9.5 points at the top levels. English shows the smallest beginner gap (71.0 vs 80.2% at A1), and video-level bootstrap intervals on every gap exclude zero. The gap holds with function words counted as known, with names and fillers removed, with a second list per language, and in a subset of videos with many fillers. The grammar layer re-ranks each grammar inventory by spoken use. In Japanese, N5 grammar covers 46.0% of grammar-bearing lines, compared with 81.8% for the same number of points ranked by spoken use. Beginner lists miss discourse words and hedges (就是, まあ, 그냥, 진짜) and carry classroom vocabulary that speech barely uses (饺子, 八百屋, 칠판).

## 1. Introduction

A learner of Korean who finishes the first level of the national curriculum knows about 650 words. The question this paper asks is how far those 650 words go in the Korean people actually speak. A second question follows from the first, which is how much further the first 650 words would go if they were chosen from speech.

The first question has a long answer in vocabulary research. Coverage studies show that listeners need to know a large share of running words to follow speech, with thresholds near 90% and 95% for listening [van Zeeland & Schmitt 2013; Nation 2006], and that a few thousand frequent word families reach most of that coverage in films and television [Webb & Rodgers 2009a, 2009b]. Subtitle corpora have become a standard source of spoken-like frequency norms [Brysbaert & New 2009; Cai & Brysbaert 2010], and core vocabulary lists for English have been rebuilt from corpora [Brezina & Gablasova 2015; Browne 2014]. For the East Asian languages, frequency resources for learners exist [Xiao, Rayson & McEnery 2009; Cai & Brysbaert 2010], and Matsushita [2012] ordered Japanese vocabulary for learners from a written corpus. TUBELEX [Nohejl et al. 2025] built YouTube subtitle frequency lists for Chinese, Japanese and other languages and found them a close approximation of spoken vocabulary. A recent review of word-list research notes that most lists still come from written discourse [Dang & Webb 2025]. For grammar, Biber and Reppen [2002] showed that the order of English teaching materials often does not follow spoken frequency.

What these studies leave open is the second question, which needs a fair comparison, since a list of 650 words will always cover less than a list of 6,000. A learner list can only be judged against an alternative of the same size, scored on speech it was not built from, and that comparison is what we add. We take one official or standard list per language and compare every level against a spoken list cut to the same number of units, ranked on one half of a YouTube subtitle corpus and scored on the other half. We do this for words and, separately, for grammar items, in three East Asian languages with English as an anchor. The claim is narrow on purpose. Others have counted YouTube words and compared exam lists with frequency, and what we add is the intersection of four things, namely several languages, an equal budget, both word and grammar lists, and held-out speech.

## 2. Data

**Speech.** We use the manually uploaded subtitle portions of YODAS [Li et al. 2023] for Chinese (zh000), Japanese (ja000), Korean (ko000) and English (en000). Each line is a subtitle segment with a video ID. For Japanese, Korean and English we read the first 400,000 subtitle lines of each shard, and for Chinese we read the whole shard. We split videos into two halves by the MD5 hash of the video ID, so that one half trains the spoken ranking and the other half is the test set. For English we keep videos where at least 85% of words are English dictionary words.

| Language | Train videos | Test videos | Test content tokens | Test lines |
|---|---|---|---|---|
| Chinese | 957 | 985 | 1.35M | 199,809 |
| Japanese | 3,161 | 3,045 | 1.22M | 189,898 |
| Korean | 2,385 | 2,296 | 1.33M | 194,952 |
| English | 1,726 | 1,749 | 1.51M | 173,586 |

YODAS carries no channel IDs, so one channel can sit in both halves, a limit that Section 6 returns to.

**Lists and what survives matching.**

| Language | Vocabulary list | Listed | Scored | Grammar list | Listed | Scored |
|---|---|---|---|---|---|---|
| Chinese | GF 0025-2021, levels 1–6 and 7–9 | 11,000 | 10,962 units | GF 0025-2021 grammar | 572 | 406 (188 word-class rows, 218 frames) |
| Japanese | JLPT N5–N1 (community lists after Tanos) | 7,906 | 7,848 entries | Hanabira JLPT grammar (CC BY 4.0) | 828 | 656 anchored patterns |
| Korean | NIKL 4-stage curriculum, levels 1–6 | 10,635 | 9,948 entries | TOPIK I and II grammar with examples | 233 | 217 patterns |
| English | CEFR-J 1.5 A1–B2 + Octanove C1/C2 | 8,845 | 8,748 entries | — | — | — |

Vocabulary entries drop out when they cannot match any unit (bare numbers, suffixes, particles) or merge when homographs collapse to one form. The second lists are the HSK 2026 exam syllabus for Chinese, and KRDict grades and TOPIK I/II vocabulary for Korean. The JLPT has published no official list since 2010. The NIKL 4-stage grammar list (336 items) has no example sentences, which our Korean matcher needs, so we leave it to future work.

## 3. Method

### 3.1 Units

Each language is reduced to content units before counting. Chinese is segmented with jieba after traditional-to-simplified conversion, with list words added to the dictionary and tokens that split fully into list words split. Japanese is lemmatised with fugashi (UniDic), Korean is analysed with Kiwi into lemmas, and English is lemmatised with lemminflect. In all four languages we drop function units on both sides, so neither list is credited for them. These are particles and numerals in Chinese, particles and auxiliaries in Japanese, particles, endings and the copula in Korean, and articles, prepositions, auxiliaries, modals and infinitive *to* in English. Several choices favour the learner lists, since list words are added to the Chinese segmenter, English forms take the lowest-level list reading, and multi-unit list entries credit each of their parts. Each of these choices can only make the learner list look better. Units are not identical across languages, so we compare the learner list with the spoken list within each language and read cross-language contrasts by list size.

### 3.2 Equal-budget vocabulary comparison

For each level L the learner list H_L is the set of units at level L or below. The spoken list S_L is the top |H_L| units of the training half, ranked by frequency times range (the number of training videos that use the unit). We score both on the test half with four measures. They are the share of content tokens covered, the share of lines with every unit known, the share of lines with at most one unknown content unit, and all-token coverage, which adds the dropped function tokens back as known. All-token coverage is the measure comparable to listening thresholds. We report a 95% interval for each token-coverage gap from 1,000 bootstrap resamples of test videos.

### 3.3 Grammar: within-inventory order test

Grammar items do not reduce to units, so we match each item as a pattern. The Korean matcher learns each item's morpheme pattern from its own example sentence through Kiwi, with dummy stems and allomorph unification. The Japanese matcher builds fugashi patterns from dummy stems and keeps an item only if the pattern fires on one of its own examples. Chinese items are sorted into word-class rows (lists of grammar words such as 但是、如果、虽然), frames with anchors (万一……就……, 被 passives), and abstract constructions with no surface anchor, which are dropped. The dropped share is 48% of items at level 1, 27–31% at levels 2–3 and 17–28% above. In all three languages the longest match wins, so an item inside a longer item's span is not counted twice. Because Chinese word-class rows are words that the vocabulary layer already counts, we report Chinese grammar twice, once for all kept items and once for frames only.

The test then holds the inventory fixed. We re-rank the same items by frequency times range on the training half and cut the ranking to the size of each level. If the levels already follow spoken use, the re-ranked cut covers no more grammar occurrences than the level does. This test sees only order within the list and cannot see spoken grammar the list leaves out, so it bounds the gap from below.

**Precision audit.** We sampled 100 matched test lines per language and asked judges from two model families (Claude Haiku 5.5, and Gemini run in Google Antigravity) whether each line really uses the matched grammar point. No human coders were used. Both judges accepted 91% of Korean matches (agreement 95%, κ = 0.59), 73% of Japanese matches (agreement 88%, κ = 0.64) and 87% of Chinese word-class rows (80 of 92; agreement 97%). Japanese rejections cluster in three items whose surface strings are common particles (～が, Noun と～, な-Adjective に). Without the five patterns they cover, both judges accept 86% of the remaining Japanese matches (71 of 83), and we rerun Japanese without them (Section 4.3).

A first audit of Chinese frames alone went badly, with both judges accepting only 43 of 100 matches. Frames whose only anchor is one character (bare 在 for the progressive, 让 and 叫 for passives and pivots) mostly matched the plain word, and one-character 字句 markers such as 有 did the same. We moved such frames to the abstract set, which the test drops, and required the anchors of a multi-anchor frame to fall within ten tokens. We then reran the Chinese scoring and drew a fresh sample of 100 frame matches. Both judges accepted 86% of these (Haiku 88%, Gemini 86%, agreement 98%, κ = 0.91). The causal frame （由于）……所以…… makes up 54 of the 100 matches and passes 53 times, and since it sits in both lists from level 3 it adds nothing to the gap there. The other frames pass 33 of 46 times (72%). The pivot construction 兼语句2 fails both of its cases, so Section 4.3 also reports the frames without it. The rule change leaves levels 1 and 2 with only 22 frames, so Section 4.3 reads frames from level 3 up.

## 4. Results

### 4.1 Vocabulary

Figure 1 shows token coverage against list size for each language. In every language and at every level, the spoken list covers more of held-out speech than the learner list of the same size, and every bootstrap interval on the gap excludes zero.

![Figure 1](../figures/fig1_coverage.png)

*Figure 1. Share of held-out YouTube subtitle content tokens covered by each learner-list level (blue) and by a spoken list of the same size (orange). Level labels sit under the blue points. The C1 label is omitted in the English panel where it overlaps C2.*

| Language | First level | Content tokens, list vs spoken (gap 95% CI) | All tokens | Lines with ≤1 unknown | Top level | Content tokens |
|---|---|---|---|---|---|---|
| Chinese | HSK 1 (492 units) | 46.4 vs 69.0 (22.0–23.2) | 53.0 vs 72.8 | 15.1 vs 41.5 | 7–9 (10,962) | 94.6 vs 97.2 |
| Japanese | N5 (648) | 42.8 vs 62.4 (19.1–19.9) | 68.3 vs 79.1 | 23.8 vs 41.3 | N1 (7,190) | 81.9 vs 91.4 |
| Korean | 1급 (649) | 44.2 vs 62.7 (18.1–18.8) | 68.1 vs 78.7 | 21.1 vs 38.9 | 6급 (9,159) | 84.9 vs 92.3 |
| English | A1 (1,007) | 71.0 vs 80.2 (8.9–9.6) | 77.2 vs 84.4 | 34.8 vs 53.0 | C2 (8,337) | 91.9 vs 95.4 |

The beginner gap is 18.5–22.6 points in the three East Asian languages and 9.2 points in English. Counting function words as known lowers every gap but keeps it large, at 10.6–19.8 points at the first level. Chinese all-token coverage stays lower than the others because our Chinese pipeline drops only particles and numerals, while copulas, prepositions and auxiliaries stay in as content units. Measured by lines with at most one unknown content unit, the spoken list nearly doubles what the beginner list gives in Chinese, Japanese and Korean. The gap narrows as lists grow, as it must when both lists approach the whole vocabulary, but it does not close. At the top levels it is 2.6 points in Chinese, 3.5 in English, 7.4 in Korean and 9.5 in Japanese.

The beginner gap has two sides. The spoken lists hold discourse words, hedges and fillers that the beginner lists leave for later or leave out, such as 就是, 而 and 感觉 in Chinese, まあ, 感じ, みたい and ちゃんと in Japanese, and 그냥, 근데, 진짜, 사실 and 느낌 in Korean. The beginner lists hold classroom and tourist words that speech rarely uses, such as 饺子, 出租车 and 洗手间 in Chinese, 八百屋, 灰皿 and 葉書 in Japanese, and 칠판, 우체국 and 하숙집 in Korean.

### 4.2 Robustness

**Names, fillers and non-dictionary tokens.** Removing proper nouns and interjections from both sides keeps every gap. First-level coverage becomes 44.5 vs 63.9 for Japanese, 44.6 vs 64.1 for Korean (NIKL) and 74.7 vs 83.6 for English. Our Chinese segmenter has no reliable name tagger, so Chinese has no such run.

**A second list per language.** The HSK 2026 exam syllabus shows the same pattern as GF 0025-2021 (level 1: 42.6 vs 62.5; levels 7–9: 94.1 vs 97.0). In Korean, KRDict grades (초급 60.9 vs 75.8) and TOPIK vocabulary (TOPIK I 56.9 vs 74.4) both trail their spoken lists by 15 points or more at the first level.

**Videos with many fillers.** Most test videos are scripted or edited. To check that the gap is not a property of that genre, we keep test videos where fillers (嗯, えっと, 음, uh and similar) make up at least 2% of units, with at least three in the video. The filler strings used to select videos are removed from the text on both halves before scoring, so the selection rule cannot score itself. The spoken ranking still comes from the full training half.

| Language | Test videos with many fillers | First level, list vs spoken (gap 95% CI) | Same run, all test videos |
|---|---|---|---|
| Chinese | 22 (13k tokens) | 55.1 vs 69.1 (11.2–16.9) | 46.4 vs 69.1 |
| Japanese | 134 (116k) | 49.0 vs 66.6 (17.0–18.4) | 42.9 vs 62.3 |
| Korean | 395 (401k) | 50.9 vs 69.8 (18.3–19.6) | 43.7 vs 62.1 |
| English | 50 (110k) | 75.1 vs 83.8 (7.5–9.6) | 71.0 vs 80.0 |

Both lists cover more of these videos, which use a smaller vocabulary, and the gap persists in all four languages. It stays the same in Korean and English, narrows slightly in Japanese, and narrows from 22.7 to 14.0 points in Chinese. Chinese YouTube subtitles rarely transcribe fillers, so the Chinese subset is small and its interval wide.

### 4.3 Grammar

| Language | Level | Grammar occurrences covered, list vs re-ranked | Grammar lines all known | Precision (both judges) |
|---|---|---|---|---|
| Korean | TOPIK I (76 patterns) | 91.2 vs 97.0 | 75.7 vs 90.8 | 91% |
| Japanese | N5 (102) | 74.9 vs 94.0 | 46.0 vs 81.8 | 73% |
| Japanese | ≤N4 (192) | 90.7 vs 98.1 | 73.8 vs 93.7 | |
| Japanese, 5 low-precision patterns removed | N5 (97) | 69.8 vs 92.8 | 43.8 vs 81.0 | 86% |
| Chinese, all kept items | ≤HSK 2 (76) | 84.6 vs 96.5 | 64.2 vs 90.8 | rows 87%, frames 86% |
| Chinese, frames only | ≤HSK 3 (51) | 60.1 vs 95.1 | 59.9 vs 94.7 | 86% |
| Chinese, frames only | ≤HSK 4 (87) | 84.9 vs 98.7 | 83.7 vs 98.6 | |
| Chinese, frames without 兼语句2 | ≤HSK 3 (51) | 63.4 vs 95.0 | 63.8 vs 94.6 | |

In Korean, re-ranking the same TOPIK grammar inventory by spoken use raises the share of grammar lines a beginner could parse from 75.7% to 90.8%. The Korean grammar gap is smaller than its word gap, since the short TOPIK I inventory already holds the most frequent endings. Japanese shows a large grammar gap, since the N5 grammar points cover 46.0% of grammar-bearing lines and the same number of points re-ranked by spoken use cover 81.8%. The points that spoken ranking pulls into the first level are N4 and N3 items of everyday talk, namely ～ので, ～という and ～っていう, ～と思う, ～てみる, ～ていく and ～てくる, ～こと. Removing the five patterns the audit flagged leaves the gap in place (43.8 vs 81.0% of lines).

In Chinese, word-class rows are words the vocabulary layer already counts, so the frames-only rows are the cleaner grammar result. After the audit-driven rule change, levels 1 and 2 keep only 22 matchable frames, too few for a stable test, so we read frames from level 3 up. Up to level 3 the listed frames cover 60.1% of frame occurrences, while the same number of frames re-ranked by spoken use cover 95.1%. Up to level 4 the gap is 84.9 against 98.7%. Removing the pivot construction that failed the audit leaves the level-3 gap at 63.4 against 95.0%. The frames that spoken ranking pulls forward are the causal frame （由于）……所以……, 在……上/下/中 and 把 constructions from levels 3–5, and discourse frames such as ……，也就是说…… from the advanced band. Abstract constructions with no surface anchor are dropped, and 58 of the 406 kept Chinese items never occur in the corpus.

## 5. Discussion

The first finding is about size. Every learner list in our sample covers less of held-out speech than a spoken list of the same size, at every level, and the gap is widest where lists are shortest. At the first level of the Chinese standard, about one subtitle line in seven has at most one content word outside the list, and with the same number of words taken from speech about two lines in five do. For Japanese and Korean it is about one line in four or five against two in five. These are the levels where a learner first tries to listen to the language as it is spoken, and where a list decides most of what they can hear.

The second finding is about content. The words that spoken lists add at the beginner level are discourse words and hedges, such as 就是 and 感觉, まあ and みたい, 그냥, 근데 and 진짜, and they are not rare topic words. These words carry stance and hold turns together, they are among the most frequent words a learner hears, and the lists place them at the second or third level or later. The words that beginner lists hold and speech rarely uses come from the classroom and the travel phrasebook, such as 饺子 and 出租车, 八百屋 and 葉書, 칠판 and 하숙집. A list built around survival situations will name those things, while speech on video talks about other things, and talks about them with a small set of connecting words the list leaves for later.

The grammar layer shows the same pattern at a different scale. Grammar inventories are short, and the most frequent endings sit in the first level of every list, so in Korean the gap is small. In Japanese, and among Chinese frames up to level 3, it is as large as the word gap or larger. The items spoken ranking pulls forward are again the connecting ones, with ～ので, ～という and ～と思う in Japanese and causal frames, 把 constructions and 也就是说 in Chinese. Because our grammar test only re-orders items the list already holds, these gaps are lower bounds.

English sits apart, with a beginner gap less than half that of the three East Asian languages. One account is that English learner lists have long drawn on spoken corpora, while the Chinese, Japanese and Korean lists grew out of textbooks and exams. Our data cannot test this account, since units differ across languages, and we offer it as a question for list builders.

We do not argue that learner lists should be replaced with frequency lists. Lists serve reading, exams, culture and the order in which structures can be taught, and a spoken list built from YouTube would carry its own skews (horoscope channels raise 生肖 and 运势 in our Chinese data). The narrower point is that, for listening, the beginner levels of these lists cover much less speech than lists of the same size could. A list builder who wants more of that coverage can get it without growing the list, by trading classroom nouns for the discourse words and connectives speech uses most. For the learner of Korean in the opening example, the first level of the curriculum covers 44.2% of the content words in held-out speech, and a list of the same size chosen from speech would cover 62.7%.

## 6. Limitations

- **Genre.** YouTube subtitles are not conversation, since they include vlogs, tutorials, read scripts and voice-overs. The filler-rich subset shows the gap persists in less scripted speech, but it is selected by a heuristic and is small for Chinese.
- **Channels.** YODAS has no channel IDs, so one channel can appear in both halves. Channel catchphrases and niche topics can then help the spoken list, which matters most for the small top-level gaps. A channel-disjoint split and a street-interview test set are left to future work.
- **Units.** Segmentation choices differ across languages. Function words are removed on both sides, but the sets are not identical, and several choices favour the list (Section 3.1). Comparisons across languages should be read by list size, not level name.
- **Grammar test.** The within-inventory test sees order within a list and misses spoken grammar the list leaves out, which makes it a lower bound. Matcher precision is reported from a two-family model audit, with no human annotation. Japanese precision is the lowest (73%), and Chinese frames we cannot match reliably, including the frequent progressive, are left out of the test.
- **Lists.** The Japanese levels are community lists, since the JLPT has published none since 2010. The Korean grammar result rests on TOPIK lists. The NIKL grammar list is left for future work.

## 7. Data and code

Scripts, list sources, per-level results and the model-judge verdicts are at https://github.com/chessy795/listed-for-learners, archived at https://doi.org/10.5281/zenodo.24923389. Subtitle text is not redistributed, and YODAS is available from its authors.

## Use of AI tools

AI assistants were used throughout this study. Anthropic's Claude wrote and ran the data processing and analysis code and drafted the text. Claude Haiku 5.5 and Google's Gemini served as the two judges in the grammar precision audit, and Gemini reviewed the draft. No human coders were used. The author set the research question and design rules, chose the lists and data sources, and takes full responsibility for the content.

## References

- Biber, D. & Reppen, R. 2002. What does frequency have to do with grammar teaching? Studies in Second Language Acquisition 24(2), 199–208.
- Brezina, V. & Gablasova, D. 2015. Is there a core general vocabulary? Introducing the New General Service List. Applied Linguistics 36(1), 1–22.
- Browne, C. 2014. A New General Service List: The better mousetrap we've been looking for? Vocabulary Learning and Instruction 3(2), 1–10.
- Brysbaert, M. & New, B. 2009. Moving beyond Kučera and Francis. Behavior Research Methods 41(4), 977–990.
- Cai, Q. & Brysbaert, M. 2010. SUBTLEX-CH: Chinese word and character frequencies based on film subtitles. PLoS ONE 5(6), e10729.
- Dang, T. N. Y. & Webb, S. 2025. Applications of word lists in second language learning and teaching. Language Teaching 58(3), 291–311. https://doi.org/10.1017/S0261444825000059
- Li, X., Takamichi, S., Saeki, T., Chen, W., Shiota, S. & Watanabe, S. 2023. YODAS: YouTube-Oriented Dataset for Audio and Speech. In 2023 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU).
- Matsushita, T. 2012. In what order should learners learn Japanese vocabulary? A corpus-based approach. PhD thesis, Victoria University of Wellington.
- Nation, I. S. P. 2006. How large a vocabulary is needed for reading and listening? Canadian Modern Language Review 63(1), 59–82.
- Nohejl, A. et al. 2025. Beyond film subtitles: Is YouTube the best approximation of spoken vocabulary? In Proceedings of COLING 2025, 9566–9585.
- Tono, Y. (comp.) 2020. The CEFR-J Wordlist Version 1.5. Tokyo University of Foreign Studies. http://www.cefr-j.org/download.html
- Octanove Labs. 2021. Octanove Vocabulary Profile C1/C2 1.0. CC BY-SA 4.0.
- Xiao, R., Rayson, P. & McEnery, T. 2009. A Frequency Dictionary of Mandarin Chinese: Core Vocabulary for Learners. Routledge.
- van Zeeland, H. & Schmitt, N. 2013. Lexical coverage in L1 and L2 listening comprehension: The same or different from reading comprehension? Applied Linguistics 34(4), 457–479.
- Webb, S. & Rodgers, M. P. H. 2009a. The lexical coverage of movies. Applied Linguistics 30(3), 407–427.
- Webb, S. & Rodgers, M. P. H. 2009b. Vocabulary demands of television programs. Language Learning 59(2), 335–366.
