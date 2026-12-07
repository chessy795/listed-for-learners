# Official graded learner lists: sources

Downloaded 2026-12-07. Parsing scripts are in `_scripts/` (outside every download subfolder). Nothing downloaded was executed.

## 1. Korean: NIKL 4단계 graded vocabulary and grammar (국제 통용 한국어 표준 교육과정 / 한국어 교육 어휘 내용 개발)

Folder: `nikl_4stage_grades_via_github_mirror/`

**Status: no official NIKL copy was downloadable. The files here come from a third-party GitHub mirror.**

Official pages checked, none gave a downloadable 어휘 or 문법 file:
- https://klp.korean.go.kr/kcenter/index.do (redirect target of kcenter.korean.go.kr). Menu only.
- https://klp.korean.go.kr/kcenter/intnsnal/intnal.do (국제 통용 한국어 표준 교육과정). 10 items, each a 문서 detail page, no file names or links to files.
- https://klp.korean.go.kr/kcenter/research/korStd.do (한국어 표준 교육과정). 8 detail-page entries. The 2020 standard is one of them (see below).
- https://klp.korean.go.kr/kcenter/research/course.do (교육과정 자료). Empty result list.
- https://klp.korean.go.kr/kcenter/licensePolicy.do. States the 공공누리 types. Does not assign any type to the 어휘 or 문법 lists.
- Search-result pages on korean.go.kr, data.go.kr and the 2018 새국어생활 articles. They give the 10,635 and 336 figures but no file.

Not tried: the 2017 report PDF on korean.go.kr 연구 보고서 (not located). The 한국어교수학습샘터 search pages, which are JavaScript-driven.

Mirror used:
- https://github.com/Blogofy/upkorean (folder vocab/nikl/). Repo pushed 2026-09-30. Repo has no LICENSE file. Its README says the NIKL data is KOGL Type 1 and credits NIKL's 4th-stage project.
- https://raw.githubusercontent.com/Blogofy/upkorean/main/vocab/nikl/grades.xlsx (701,945 bytes; sha256 2cde28ab90e04728513e65ef5df4baaa400a4055fe2abd1856889cb983c4c3ac)
- https://raw.githubusercontent.com/Blogofy/upkorean/main/vocab/nikl/info.xlsx (2,691,414 bytes; sha256 113612526aa5d1e789fd3d0d393372bd55e2477cc2cbc2fa86bae2af0e093c65)
- File metadata in `grades.xlsx` docProps/core.xml: creator 홍혜란, created 2018-01-04, modified 2021-01-19. The 문법 sheet has a column `메모(20201030 수정)`, so the file was revised in October 2020. It is not the 2017 release as published, and the version was not checked against the 2017 report.

Licence: **unconfirmed.** The mirror README says KOGL Type 1. The klp licence policy page does not assign a type to these lists. The 2020 zip on the same site (section 1a) is marked KOGL Type 1. The 한국어교수학습샘터 vocabulary dataset on data.go.kr (15152177) is KOGL Type 4 (non-commercial, no derivatives). That is a different dataset, and it does not settle this one. Check before any commercial or redistributed use.

Contents:
- `grades.xlsx`, sheet 어휘: 10,635 rows. Columns: 전체 번호, 등급별 번호, 등급 (1급 to 6급), 어휘, 품사, 길잡이말, 어휘교육내용개발(1-4단계), 등급.
- `grades.xlsx`, sheet 문법: 336 rows. Columns: 전체 번호, 등급별 번호, 등급, 분류, 대표형, 관련형, 의미, 국제통용 (2단계), 문법.표현 교육내용개발(1-4단계), 메모.
- `info.xlsx`, sheet 한국어교육어휘내용개발(4단계): 등급, 어휘, 품사, 길잡이말, 빈도 정보, 구 구성 정보, 관련어. Not parsed.

Parsed:
- `vocab_levels.csv`: columns item, level (1 to 6). Items as in the source, including the NIKL index suffixes (e.g. 가격02).
- `grammar_levels.csv`: columns item (= 대표형), level (1 to 6).

Counts vs expected:

| Level | Vocab (per level) | Vocab cumulative | Expected cumulative | Grammar (per level) | Grammar cumulative | Expected cumulative |
|---|---|---|---|---|---|---|
| 1 | 735 | 735 | 735 | 45 | 45 | 45 |
| 2 | 1,100 | 1,835 | 1,835 | 45 | 90 | 90 |
| 3 | 1,655 | 3,490 | 3,490 | 67 | 157 | 157 |
| 4 | 2,200 | 5,690 | 5,690 | 67 | 224 | 224 |
| 5 | 2,365 | 8,055 | 8,055 | 56 | 280 | 280 |
| 6 | 2,580 | 10,635 | 10,635 | 56 | 336 | 336 |

Duplicates:
- Vocabulary: none.
- Grammar: 3 대표형 repeats, each the same form at two levels with a different meaning: `-고4` (1급 덧붙여 서술 / 4급 덧붙여 질문), `-다니1` (4급 / 5급), `-는다고1` (3급 / 6급). Kept as separate rows, since each level's entry is distinct.

### 1a. Not downloaded: 2020 standard zip (needs your OK)

- Title: 한국어 표준 교육과정 (문화체육관광부고시 제2020-54호, 2020.11.27.). Detail page: https://klp.korean.go.kr/kcenter/research/korStd/view.do?organizationSeq=4362
- Attachment: `한국어 표준 교육과정(문화체육관광부고시 제2020-54호(2020.11.27.)).zip`, download path `/kcenter/attach/download.do?attachSeq=63242`. Size not shown. The detail page shows KOGL Type 1 and 4,695 downloads.
- A plain HTTP HEAD request returned 403 Forbidden, so it likely needs a browser session.
- It is a different document from the approved lists, and it is not confirmed to contain the 10,635 / 336 lists. Not downloaded.

## 2. Korean: NIKL 2003 학습용 어휘 목록 (5,965 words)

Folder: `nikl_2003_learning_vocab/`

- Source page: https://www.korean.go.kr/front_eng/down/down_02V.do?etc_seq=70 (한국어 학습용 어휘 목록, 한국어진흥과)
- Download: https://www.korean.go.kr/common/download.do?file_path=etcData&c_file_name=b73a8438-4713-4436-8481-ec26fd0dce2a_0.txt&o_file_name=한국어 학습용 어휘 목록.txt
- Size: 132,254 bytes, CP949 text, CRLF line endings. Header: 순위, 단어, 품사, 풀이, 등급.
- Licence: KOGL Type 1 (공공누리 제1유형), as shown on the source page.
- Contents: 5,965 words, graded A/B/C (levels 1 to 3). Frequency rank from NIKL's 2002 report 『현대 국어 사용 빈도 조사』.
- Parsed: `nikl2003_learning_vocab_levels.csv` (columns item, level).
- Counts: A 982 (expected 982), B 2,111 (expected 2,111), C 2,872 (expected 2,872). Total 5,965. Cumulative: A 982, A+B 3,093, all 5,965.
- Duplicates: 104 words appear twice (211 rows). In every case the two rows have different 품사, for example 가다01 동 / 가다01 보. No exact (word, POS) repeats. Kept as separate rows.
- Date: the source page says May 2003. The 위키낱말사전 entry gives December 2004 for the same list. The source page is used.

## 3. Chinese: 新版HSK考试大纲（词汇、汉字、语法）2026 (November 2025 syllabus)

Folder: `hsk_2026_syllabus/`

- Source: https://github.com/mouse33333/NewHSK3.0 (third-party repo, no licence on the repo). File: `Official Documents/新版HSK考试大纲（词汇、汉字、语法）-2026.pdf`
- Download: https://raw.githubusercontent.com/mouse33333/NewHSK3.0/main/Official%20Documents/%E6%96%B0%E7%89%88HSK%E8%80%83%E8%AF%95%E5%A4%A7%E7%BA%B2%EF%BC%88%E8%AF%8D%E6%B1%87%E3%80%81%E6%B1%89%E5%AD%97%E3%80%81%E8%AF%AD%E6%B3%95%EF%BC%89-2026.pdf
- Saved as `hsk2026_syllabus.pdf`. 3,696,686 bytes. 330 pages. sha256 a4544ceb385349a0ea078cccecb9319c7338a0cbd8308fa08d47d6d4d3bba023.
- Publisher: 中外语言交流合作中心 (CLEC). Published 2025-11, in force 2026-07.
- Licence: none stated in the PDF or the repo. Treat as all rights reserved by the publisher. Use for research with citation. Not re-licensed here.
- Text: `hsk2026_syllabus.txt` (`pdftotext -layout -enc UTF-8`). Headings are garbled by a decorative font. Body words, pinyin and POS are readable in the vocabulary section and in the grammar section (about 800 lines with Chinese text).
- PDF page ranges:
  - 词汇大纲 (word list): PDF pp. 4 to 278 (序号 1 on p. 4, 序号 11000 on p. 278).
  - 汉字大纲 (characters): PDF pp. 279 to 308. Not parsed.
  - 语法大纲 (grammar): PDF pp. 309 to 330. Readable text, not parsed into a CSV.
- Per-level PDF page spans (min to max page of the entries at each level): L1 4-11, L2 11-16, L3 16-28, L4 29-53, L5 54-93, L6 94-138, L7-9 139-278. Adjacent levels share a page where a table breaks.
- Parsed: `hsk2026_vocab_levels.csv` (columns item, level). 11,000 rows. Extracted by word coordinates (PyMuPDF) from the columns 序号, 等级, 词语, 拼音, 词性. Items keep the homograph index as printed (82 items, e.g. 会1). Level is the first digit of the 等级 cell. Words tagged with extra levels, such as 1（3）, count under their first level. Level 7-9 is written as `7-9`, as in the syllabus.
- Counts vs expected:

| Level | Per level | Cumulative | Expected cumulative |
|---|---|---|---|
| 1 | 300 | 300 | 300 |
| 2 | 200 | 500 | 500 |
| 3 | 500 | 1,000 | 1,000 |
| 4 | 1,000 | 2,000 | 2,000 |
| 5 | 1,600 | 3,600 | 3,600 |
| 6 | 1,800 | 5,400 | 5,400 |
| 7-9 | 5,600 | 11,000 | 11,000 |

- Checks: the 序号 column runs 1 to 11,000 with no gaps or duplicates. One row (像, 序号 895) has its level in a cell that starts left of the usual column; its level 3 was confirmed from the neighbouring rows.
- Cross-check: matches the community CSVs in the next folder on all 11,000 (word, level) pairs.

## 4. Community check (not official): uranbekanarbaev/hsk-3.0-vocabulary-dataset

Folder: `hsk_community_check_uranbekanarbaev/`

- Source: https://github.com/uranbekanarbaev/hsk-3.0-vocabulary-dataset (data/by-level/*.csv, LICENSE.md). Repo pushed 2026-09-28.
- Licence: GitHub reports NOASSERTION. Its LICENSE.md says the original HSK materials are credited to CLEC / Chinese Testing International, and that inclusion does not transfer copyright or grant a licence. The repo's own text is CC BY 4.0.
- Contents: hsk-1 to hsk-6 and hsk-7-9 CSVs, per-level counts 300 / 200 / 500 / 1,000 / 1,600 / 1,800 / 5,600.
- Used only to cross-check `hsk2026_vocab_levels.csv`. Not an official source.

## Skipped or not attempted

- HSK grammar (语法大纲, PDF pp. 309 to 330) was not parsed into a CSV. Its text is readable.
- HSK characters (汉字大纲, PDF pp. 279 to 308) were not parsed.
- `elkmovie/hsk30` and `ivankra/hsk30` (MIT) were seen in search and not downloaded. Their syllabus version was not checked.
- `files-scs.pstatic.net/.../한국어교육과정개정(안).pdf` was seen in search and not downloaded. It is a draft revision, not the 4단계 list.
- The 2017 4단계 report PDF was not located.

## Scripts

`_scripts/` holds the parsing scripts: `ko_parse.py` (Korean xlsx to CSV), `nikl2003_csv.py` (2003 list), `hsk_fitz.py` (HSK extraction; needs environment variable S set to a writable folder for its intermediate JSON), `hsk_csv.py` (HSK CSV), `hsk_crosscheck.py` (comparison with the community CSVs).
