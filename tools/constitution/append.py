"""Builds international/r-arcss-2018/: the Revitalised Agreement on the Resolution of the Conflict in the Republic of
South Sudan (R-ARCSS), signed at Addis Ababa on 12 September 2018, as a reference text named by the Constitution.

Article 8.2 of the Agreement provides that it shall be fully incorporated into the Transitional Constitution of the
Republic of South Sudan, 2011 (as amended), and that its terms prevail over the Constitution in a conflict.

With --part abyei it builds international/abyei-arbitration-award-2009/ instead: the operative part (Chapter V,
Dispositif, paragraphs 770 to 773) of the Award of 22 July 2009 in the Arbitration regarding the Delimitation of
the Abyei Area, which Article 1(2)(b) of the Constitution names to define the Abyei Area (see ABYEI below).

Run from the repository root with standard-library Python 3.9 or later and poppler's pdftotext on PATH:

    python tools/constitution/append.py --src DIR            # write the text into international/r-arcss-2018/
    python tools/constitution/append.py --src DIR --check    # compare the folder in HEAD with the rebuilt text
    python tools/constitution/append.py --src DIR --commit   # write, then commit the folder and this file on HEAD
    python tools/constitution/append.py --src DIR --part abyei [--check|--commit]

What it does:

1. Source. The signed text issued by IGAD (the IGAD-headed document of 12 September 2018), as published by the
   PA-X Peace Agreements Database, University of Edinburgh (PDF_URL), downloaded into DIR if absent and checked
   against PDF_SHA256. Its text layer is read with `pdftotext -layout -enc UTF-8`.
2. Text. The body from the Preamble to "Done in Addis Ababa, on this 12th day of September 2018." Page numbers are
   dropped; lines are joined into the source's paragraphs (a paragraph split by a page break is rejoined when it
   does not end in . ; or : and the next one does not open with a paragraph number); a word broken by a hyphen at a line end is
   rejoined without a space; a line opening with a
   paragraph number (N.N. ...) starts a new paragraph. Layout slips are corrected (FIXES): in Articles 1.10.2, 1.10.4 to 1.10.8, 1.19.1 and 4.6.1
   the layout text sets list numbers or a word out of line with their items; the PDF page geometry places each on
   the baseline of the item it is set against here. Words and numbers are unchanged.
3. Files: preamble.md, chapter-N.md (chapter titles), art-N-MM.md (one per article N.M, "# Article N.M - Heading"
   where the source gives a heading, then one line per paragraph or sub-article), signature.md (place and date),
   and README.md. The signature pages, Annexes A to C (charts) and Annexure D (the implementation matrix) are not
   reproduced.
4. --commit makes one commit: author the Agreement, with an address that cannot exist, dated noon East Africa
   Time (+03:00) on 12 September 2018, the day it became binding on signature (Article 8.1); committer Lexifina,
   dated now (never before HEAD's committer date); trailers In-force, Source and Kind: reference.
"""
import argparse
import hashlib
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

PDF_URL = 'https://www.peaceagreements.org/media/documents/ag2112_5be57be98faf9.pdf'
PDF_SHA256 = 'd72573841f0186f2ae14df6fd9b7f7e79d970c677b8da91ca4ac1b25ec28dbcb'
OUT = Path('international/r-arcss-2018')
AUTHOR = ('Revitalised Agreement on the Resolution of the Conflict in the Republic of South Sudan',
          'r-arcss-2018@igad.invalid')
FIXES = [
    # The layout text sets some list numbers out of line with their items. In the PDF page geometry each number
    # sits on the same baseline as the item given here (pages 20 to 22, 46 and 52 of the source).
    ('1.19.1.1. Anti-Corruption Commission (ACC);            Commission',
     '1.19.1.1. Anti-Corruption Commission (ACC);'),
    ('1.19.1.3. Fiscal, Financial Allocation and Monitoring',
     '1.19.1.3. Fiscal, Financial Allocation and Monitoring Commission'),
    ('1.10.2.5.\n1.10.2.6.   Interior;\n1.10.2.7.   Peace Building;\n1.10.2.8.   Justice and Constitutional Affairs;\n'
     '1.10.2.9.   National Security;\n1.10.2.10.  Parliamentary Affairs;\n\n1.10.2.11.  Information, Communication '
     'Technology and Postal\n1.10.2.12.  Services;\n            Federal Affairs; and\n'
     '            East African Community Affairs.\n',
     '1.10.2.5. Interior;\n1.10.2.6. Peace Building;\n1.10.2.7. Justice and Constitutional Affairs;\n'
     '1.10.2.8. National Security;\n1.10.2.9. Parliamentary Affairs;\n\n1.10.2.10. Information, Communication '
     'Technology and Postal\n Services;\n1.10.2.11. Federal Affairs; and\n'
     '1.10.2.12. East African Community Affairs.\n'),
    ('1.10.4.  Service Cluster, five (5) Ministries:\n1.10.5.\n1.10.6.  1.10.4.1. Higher Education, Science and '
     'Technology;\n1.10.7.  1.10.4.2. General Education and Instruction;\n1.10.8.  1.10.4.3. Health;',
     '1.10.4.  Service Cluster, five (5) Ministries:\n1.10.4.1. Higher Education, Science and '
     'Technology;\n1.10.4.2. General Education and Instruction;\n1.10.4.3. Health;'),
    ('         The Infrastructure Cluster, three (3) Ministries:', '1.10.5. The Infrastructure Cluster, three (3) Ministries:'),
    ('         The Gender and Youth Cluster, four (4) Ministries:', '1.10.6. The Gender and Youth Cluster, four (4) Ministries:'),
    ('         The Ministerial positions shall be allocated as follows:', '1.10.7. The Ministerial positions shall be allocated as follows:'),
    ('         The Council of Ministers shall carry out the following duties and\n',
     '1.10.8. The Council of Ministers shall carry out the following duties and\n'),
    ('1.10.9.   1.10.8.2. Prepare, initiate', '          1.10.8.2. Prepare, initiate'),
    ('          The Council of Ministers shall take decisions by consensus.',
     '1.10.9. The Council of Ministers shall take decisions by consensus.'),
    ('4.6.1.3.\n4.6.1.4.  Environmental Management Authority (EMA);\n          Research and Development Centers: '
     'Natural Disasters, Strategic\n4.6.1.5.  Studies and Scientific Research;\n4.6.1.6.  Health Care Support Fund;\n'
     '          Students Support Fund.',
     '4.6.1.3. Environmental Management Authority (EMA);\n4.6.1.4. Research and Development Centers: '
     'Natural Disasters, Strategic\n Studies and Scientific Research;\n4.6.1.5. Health Care Support Fund;\n'
     '4.6.1.6. Students Support Fund.'),
]
ROMAN = {'1': 'I', 'I': 'I', 'II': 'II', 'III': 'III', 'IV': 'IV', 'V': 'V', 'VI': 'VI', 'VII': 'VII', 'VIII': 'VIII'}
NUMBER = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8}
END = 'Done in Addis Ababa, on this 12th day of September 2018.'


def source_lines(src):
    pdf = Path(src) / 'r-arcss-2018.pdf'
    if not pdf.exists():
        req = urllib.request.Request(PDF_URL, headers={'User-Agent': 'Mozilla/5.0'})
        pdf.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    if digest != PDF_SHA256:
        sys.exit('unexpected source file: sha256 ' + digest)
    text = subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', str(pdf), '-'], capture_output=True, check=True).stdout
    text = text.decode('utf-8', 'replace').replace('\r\n', '\n').replace('\f', '\n')
    for old, new in FIXES:
        if text.count(old) != 1:
            sys.exit('fix not found exactly once: ' + old)
        text = text.replace(old, new)
    lines = text.split('\n')
    start = next(i for i, l in enumerate(lines) if l.strip() == 'PREAMBLE' and i > 100)
    end = next(i for i, l in enumerate(lines) if l.strip() == END)
    return [l for l in lines[start:end + 1] if not re.fullmatch(r'\s*\d+\s*', l)]


def paragraphs(lines):
    spaced = []
    for l in lines:
        if re.match(r'\d+(\.\d+)+\.\s', l.strip()):
            spaced.append('')
        spaced.append(l)
    lines = spaced
    paras, cur = [], []
    for l in lines + ['']:
        if l.strip():
            cur.append(l.strip())
            continue
        if cur:
            text = ''
            for part in cur:
                if not text:
                    text = part
                elif re.search(r'[A-Za-z]-$', text):
                    text += part
                else:
                    text += ' ' + part
            paras.append(re.sub(r'\s+', ' ', text))
            cur = []
    merged = []
    for p in paras:
        if merged and p in ('and', 'or'):
            merged[-1] += ' ' + p
        elif merged and not re.search(r'[.;:]$', merged[-1]) and not re.match(r'\d+(\.\d+)+\.?\s|CHAPTER|PREAMBLE', p) \
                and not merged[-1].startswith(('CHAPTER', 'PREAMBLE')) and p != END:
            merged[-1] += ' ' + p
        else:
            merged.append(p)
    return merged


ART = re.compile(r'^(\d+)\.(\d+)\.?\s+(.*)$')
CHAP = re.compile(r'^CHAPTER (1|[IVX]+)[:.]\s*(.*)$')


README = """# Revitalised Agreement on the Resolution of the Conflict in the Republic of South Sudan (R-ARCSS), 2018

Reference text named by the Constitution. Article 8.2 of the Agreement provides that it shall be fully incorporated
into the Transitional Constitution of the Republic of South Sudan, 2011 (as amended), and that its terms prevail if
the two conflict. The constitutional amendment Acts that incorporate it are not yet held in this repository.

- Signed at Addis Ababa on 12 September 2018 under the auspices of the Intergovernmental Authority on Development
  (IGAD); binding on all parties upon signature, repealing the ARCSS 2015 in its entirety (Article 8.1).
- Text as signed. Later amendments agreed by the parties and ratified by the Transitional National Legislature are
  not included.
- Source: the IGAD-issued signed text as published by the PA-X Peace Agreements Database, University of Edinburgh,
  <{url}> (sha256 `{sha}`), retrieved 2026-12-10.
- Files: `preamble.md`, `chapter-N.md` (chapter titles as printed), `art-N-MM.md` (Article N.M, with its heading
  where the source gives one, then one line per paragraph), `signature.md` (place and date). The signature pages,
  Annexes A to C (charts) and Annexure D (the implementation matrix) are not reproduced.
- In Articles 1.10, 1.19.1 and 4.6.1 some list numbers sit out of line with their items in the PDF's text layer;
  they are set against the items they share a baseline with on the page. Words and numbers are unchanged.

Rebuilt by `tools/constitution/append.py`.
"""


def build(src):
    paras = paragraphs(source_lines(src))
    files, current, chapter = {}, None, None
    for p in paras:
        mc = CHAP.match(p)
        ma = ART.match(p)
        if p == 'PREAMBLE':
            current = 'preamble.md'
            files[current] = ['# Preamble']
        elif mc:
            chapter = ROMAN[mc.group(1)]
            current = 'chapter-%d.md' % NUMBER[chapter]
            files[current] = ['# ' + p]
        elif ma and not re.match(r'^\d+\.\d+\.\d', p):
            c, a, rest = ma.groups()
            current = 'art-%s-%02d.md' % (c, int(a))
            if rest and not re.search(r'[.;:,]$', rest) and len(rest) < 160 and not re.match(r'[a-z]', rest):
                files[current] = ['# Article %s.%s - %s' % (c, a, rest)]
            else:
                files[current] = ['# Article %s.%s' % (c, a), p]
        elif p == END:
            files['signature.md'] = ['# Signature', p]
            current = None
        elif current and current.startswith('chapter-'):
            if not re.fullmatch(r'[A-Z() ,-]+', p):
                sys.exit('text after a chapter title: ' + p[:80])
            files[current][-1] += ' ' + p
        else:
            if current is None:
                sys.exit('text outside any article: ' + p[:80])
            files[current].append(p)
    files = {k: '\n'.join(v) + '\n' for k, v in files.items() if v}
    files['README.md'] = README.format(url=PDF_URL, sha=PDF_SHA256)
    return files, paras


ABYEI = """Abyei Award (--part abyei). Source: the Award as published by the United Nations in Reports of International
Arbitral Awards, vol. XXX, pp. 145-416 (ABYEI_URL), read with `pdftotext -layout -enc UTF-8`. The Dispositif runs
from "Chapter V. Dispositif" to the signatures. Line-end hyphens in it are all word breaks of the typesetting and
are closed up; running heads, page numbers and the volume's footnotes (two notes on the preceding paragraphs and
the Secretariat's note on where the map is kept) are dropped, with the footnote marks. The reference-point table
of paragraph 772 is set as a Markdown table. Files: chapter-5.md, para-770.md to para-773.md (each under its section heading, A to D),
signature.md and README.md.
"""
ABYEI_URL = 'https://legal.un.org/riaa/cases/vol_XXX/145-416.pdf'
ABYEI_SHA256 = '4db79ef7f2439ab0d1fc5c9a3956cde4ae45820168d9bbebd5ee5c5c2b3e4bd1'
ABYEI_OUT = Path('international/abyei-arbitration-award-2009')
ABYEI_AUTHOR = ('Abyei Arbitration Tribunal', 'abyei-award-2009@pca-cpa.invalid')
ABYEI_README = """# Abyei Arbitration: Final Award of 22 July 2009 (operative part)

Reference text named by the Constitution. Article 1(2)(b) of the Transitional Constitution, 2011 defines the Abyei
Area as the territory of the nine Ngok Dinka chiefdoms transferred from Bahr el Ghazal Province to Kordofan Province
in 1905 "as defined by the Abyei Arbitration Tribunal Award of July 2009".

- Final Award in the Arbitration regarding the Delimitation of the Abyei Area between the Government of Sudan and
  the Sudan People's Liberation Movement/Army, made by the Tribunal under the Permanent Court of Arbitration at
  The Hague on 22 July 2009.
- Held here: Chapter V, Dispositif (paragraphs 770 to 773: the decision on each boundary, the map, the reference
  points and costs) and the signature block. The reasoning (paragraphs 1 to 769), the dissenting opinion and the
  maps of Appendices 1 and 2 are not reproduced.
- Source: United Nations, Reports of International Arbitral Awards, vol. XXX, pp. 145-416,
  <{url}> (sha256 `{sha}`), retrieved 2026-12-10. The volume's footnotes and running heads are omitted.

Rebuilt by `tools/constitution/append.py --part abyei`.
"""


def build_abyei(src):
    pdf = Path(src) / 'riaa-xxx-145-416.pdf'
    if not pdf.exists():
        req = urllib.request.Request(ABYEI_URL, headers={'User-Agent': 'Mozilla/5.0'})
        pdf.write_bytes(urllib.request.urlopen(req, timeout=120).read())
    digest = hashlib.sha256(pdf.read_bytes()).hexdigest()
    if digest != ABYEI_SHA256:
        sys.exit('unexpected source file: sha256 ' + digest)
    text = subprocess.run(['pdftotext', '-layout', '-enc', 'UTF-8', str(pdf), '-'], capture_output=True,
                          check=True).stdout.decode('utf-8').replace('\r\n', '\n').replace('\f', '\n')
    text = re.sub(r'[\u2000-\u200a\u00a0]', ' ', text)
    lines = text.split('\n')
    start = max(i for i, l in enumerate(lines) if l.strip() == 'Chapter V. Dispositif')
    end = next(i for i in range(start, len(lines)) if lines[i].strip() == 'Acting Registrar')
    keep = []
    for l in lines[start + 1:end + 1]:
        t = l.strip()
        if not t or re.fullmatch(r'\d+', t) or re.fullmatch(r'(\d+\s+)?(government of sudan/|sudan people.s liberation '
                                                            r'movement/army|delimitation of abyei area)(\s+\d+)?', t):
            continue
        if re.match(r'^\d{4}\*? ', t) or t.startswith('of this volume.'):
            continue  # footnotes of the printed volume
        keep.append(l)
    paras, cur = {}, None
    table, sig = [], []
    i = 0
    body = []
    while i < len(keep):
        t = keep[i].strip()
        if t.startswith('Point  Latitude'):
            j = i + 1
            while not keep[j].strip().startswith('\u2020 Note'):
                j += 1
            table = keep[i:j + 2]
            body.append('@TABLE@')
            i = j + 2
            continue
        if body and any(b.startswith('Done at') for b in body):
            body.extend(x for x in re.split(r'\s{2,}', t) if x)
        else:
            body.append(t)
        i += 1
    joined = []
    for t in body:
        if joined and re.search(r'[A-Za-z]-$', joined[-1]) and not t.startswith(('(', '@')) \
                and not re.match(r'^(\d+\.|[A-Z]\. )', t):
            joined[-1] = joined[-1][:-1] + t
        elif joined and joined[-1] and not re.match(r'^(\d+\.\s|\(\w\)\s|[A-D]\. |@|Done at|Dated:|\[Signed\]|Professor|H\.E\.|Mr\.|Presiding|Acting)', t) \
                and not re.match(r'^(\([a-e]\)|[A-D]\.) ', joined[-1]):
            joined[-1] += ' ' + t
        else:
            joined.append(t)
    files = {}
    current = None
    for t in joined:
        t = re.sub(r'\s+', ' ', t).replace('.*1270', '.')
        m = re.match(r'^(77\d)\.\s+(.*)$', t)
        if m:
            current = 'para-%s.md' % m.group(1)
            files[current] = ['# Paragraph %s' % m.group(1), '## ' + files['_heads'][-1], m.group(2)]
        elif t.startswith('Done at'):
            current = 'signature.md'
            files[current] = ['# Signature', t]
        elif re.match(r'^[A-D]\. ', t):
            files.setdefault('_heads', []).append(t)
            continue
        elif t == '@TABLE@':
            rows = ['| Point | Latitude (N) | Longitude (E) | Description |', '| --- | --- | --- | --- |']
            rows += TABLE_ROWS
            files[current] += rows + [TABLE_NOTE]
        else:
            if current == 'signature.md':
                # two signatures printed side by side on one line
                t = t.replace('Al-Khasawneh Professor', 'Al-Khasawneh\nProfessor').replace('Reisman Judge', 'Reisman\nJudge')
            files[current].append(t)
    heads = files.pop('_heads', [])
    out = {k: '\n'.join(v) + '\n' for k, v in files.items()}
    out['chapter-5.md'] = '# Chapter V. Dispositif\n'
    out['README.md'] = ABYEI_README.format(url=ABYEI_URL, sha=ABYEI_SHA256)
    return out, heads, table


TABLE_ROWS = [
    '| 1 | 9\u00b047\u2019 N\u2020 | 27\u00b050\u201900\u201d E | Intersection of the Kordofan-Darfur boundary, as it was '
    'defined on 1 January 1956, with the line of longitude |',
    '| 2 | 10\u00b010\u201900\u201d N | 27\u00b050\u201900\u201d E | Intersection of the lines of latitude and longitude '
    'as determined by the Tribunal |',
    '| 3 | 10\u00b010\u201900\u201d N | 29\u00b000\u201900\u201d E | Intersection of the lines of latitude and longitude '
    'as determined by the Tribunal |',
    '| 4 | 9\u00b040\u2019 N* | 29\u00b000\u201900\u201d E | Intersection of the Kordofan-Upper Nile boundary, as it '
    'was defined on 1 January 1956, with the line of longitude |',
]
TABLE_NOTE = ('\u2020 Note: these latitude values are approximate only and have been derived graphically from maps '
              'submitted by the Parties.')


PARTS = {
    'r-arcss': dict(out=OUT, author=AUTHOR, date='2018-09-12T12:00:00+03:00', msg=(
        'Revitalised Agreement on the Resolution of the Conflict in the Republic of South Sudan (R-ARCSS), '
        'signed 2018-09-12: reference text named by the Constitution\n\n'
        'Text as signed, from the IGAD-issued document published by the PA-X Peace Agreements Database.\n\n'
        'In-force: 2018-09-12\nSource: %s\nKind: reference\n' % PDF_URL)),
    'abyei': dict(out=ABYEI_OUT, author=ABYEI_AUTHOR, date='2009-07-22T12:00:00+02:00', msg=(
        'Abyei Arbitration Final Award of 2009-07-22, operative part: reference text named by the Constitution '
        '(Article 1(2)(b))\n\n'
        'Chapter V (Dispositif), paragraphs 770 to 773, from the Reports of International Arbitral Awards, '
        'vol. XXX.\n\n'
        'In-force: 2009-07-22\nSource: %s\nKind: reference\n' % ABYEI_URL)),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True)
    ap.add_argument('--part', choices=sorted(PARTS), default='r-arcss')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--commit', action='store_true')
    args = ap.parse_args()
    part = PARTS[args.part]
    out = part['out']
    files = build(args.src)[0] if args.part == 'r-arcss' else build_abyei(args.src)[0]
    if args.check:
        ok = 0
        for name, text in files.items():
            path = out / name
            held = subprocess.run(['git', 'show', 'HEAD:' + path.as_posix()], capture_output=True).stdout.decode('utf-8')
            ok += held == text
        print('%d/%d files match HEAD' % (ok, len(files)))
        return
    out.mkdir(parents=True, exist_ok=True)
    for name, text in files.items():
        (out / name).write_bytes(text.encode('utf-8'))
    print(len(files), 'files written')
    if args.commit:
        head = int(subprocess.run(['git', 'log', '-1', '--format=%ct'], capture_output=True, text=True).stdout)
        env = dict(os.environ, GIT_AUTHOR_NAME=part['author'][0], GIT_AUTHOR_EMAIL=part['author'][1],
                   GIT_AUTHOR_DATE=part['date'], GIT_COMMITTER_DATE='@%d +0000' % max(int(time.time()), head + 1))
        subprocess.run(['git', 'add', '--sparse', '--', out.as_posix(), 'tools/constitution/append.py'], check=True)
        subprocess.run(['git', '-c', 'user.name=Lexifina', '-c', 'user.email=south-sudan-law@lexifina.com',
                        'commit', '-q', '-m', part['msg']], check=True, env=env)


if __name__ == '__main__':
    main()
