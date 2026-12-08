#!/usr/bin/env python3
"""Translate the text in HoMM3 .h3c campaigns and .h3m maps between languages.

  extract FILES --src zh --db strings.en.json        collect original strings (keeps existing translations)
  build   FILES --src zh --lang en [--db ..] [-o ..]  write translated copies
  check   FILES --src zh --lang en [--db ..]          prove only translated strings change; list suspicious/missing
  scan    FILES --src en [-v]                         show what extract would pick up (for testing)
  status  [--readme README.md]                        coverage table from maps/*/map.json

Adding a language = one line in LANGS.
"""
import sys, zlib, gzip, struct, re, json, os, glob, argparse

# code: (display name, game code page, letters of its script, ASCII-only punctuation in output)
LATIN = r'A-Za-zÀ-ɏ'
RU = 'А-Яа-яЁё'
UK = 'А-ЩЬЮЯа-щьюяЄєІіЇїҐґ'
BG = 'А-Яа-я'
HAN = r'　-〿一-鿿＀-￯'
LANGS = {
    'en': ('English', 'cp1252', LATIN, True),
    'de': ('Deutsch', 'cp1252', LATIN, True),
    'fr': ('Français', 'cp1252', LATIN, True),
    'es': ('Español', 'cp1252', LATIN, True),
    'it': ('Italiano', 'cp1252', LATIN, True),
    'pt': ('Português', 'cp1252', LATIN, True),
    'pl': ('Polski', 'cp1250', LATIN, True),
    'cs': ('Čeština', 'cp1250', LATIN, True),
    'hu': ('Magyar', 'cp1250', LATIN, True),
    'ru': ('Русский', 'cp1251', RU, True),
    'uk': ('Українська', 'cp1251', UK, True),
    'bg': ('Български', 'cp1251', BG, True),
    'zh': ('中文', 'gbk', HAN, False),
    'zh-TW': ('繁體中文', 'big5', HAN, False),
    'ja': ('日本語', 'cp932', r'぀-ヿ一-鿿', False),
    'ko': ('한국어', 'cp949', r'가-힯', False),
}
CJK_SOURCES = {'zh', 'zh-TW', 'ja', 'ko'}

CTRL = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]')
PUNCT = set(' \t\r\n.,!?;:\'"-()[]{}@/%+*&#=<>_~$…«»—–‘’“” ')
# game resource names (object sprites, scenario files in a .h3c header): structure, never text
EMBEDDED = re.compile(r'^[\w\-. ]+\.(def|msk|pcx|bmp|wav|mp3|smk|bik|fnt|txt|h3m|h3c|lod)$', re.I)
FALLBACK = {'—': '-', '–': '-', '…': '...', '«': '"', '»': '"', '“': '"',
            '”': '"', '‘': "'", '’': "'", ' ': ' ', '　': ' '}


def lang(code):
    if code not in LANGS:
        sys.exit(f'unknown language {code!r}; known: {", ".join(LANGS)}. Add it to LANGS in tools/h3c_tr.py')
    return LANGS[code]


def unpack(data):
    if data[:2] != b'\x1f\x8b':          # uncompressed .h3m
        return [data], False
    parts, pos = [], 0
    while pos < len(data):
        d = zlib.decompressobj(31)
        parts.append(d.decompress(data[pos:]) + d.flush())
        pos = len(data) - len(d.unused_data)
        if not d.unused_data: break
    return parts, True


def score(t):
    """Share of characters that look like ordinary text."""
    return sum(c.isalnum() or c in PUNCT for c in t) / len(t)


def make_detector(src):
    _, enc, letters, _ = lang(src)
    script = re.compile(f'[{letters}]')
    word = re.compile(f'[{letters}]{{2}}')
    if src in CJK_SOURCES:
        def ok(t):                                    # a CJK script is unmistakable
            return bool(script.search(t)) and not CTRL.search(t)
    else:
        def ok(t):                                    # alphabets: random bytes can pass for text, so be strict
            if (CTRL.search(t) or len(t) < 3 or word.search(t) is None or score(t) < 0.9
                    or (len(t) == 3 and not (t.isalpha() and (letters != LATIN or re.search('[aeiouyAEIOUY]', t))))):
                return False
            al = [c for c in t if c.isalpha()]
            if letters == LATIN:                      # mostly accented letters = Cyrillic/CJK read as cp125x
                return sum(c.isascii() for c in al) >= 0.6 * len(al)
            if any(not (c.isascii() or script.match(c)) for c in al):
                return False                          # letters outside this alphabet
            return not any(re.search('[A-Za-z]', w) and script.search(w) for w in re.split(r'\W+', t))
    def ok_bytes(raw):                                # 0xFF filler bytes read as letters in cp125x
        return src in CJK_SOURCES or b'\xff\xff' not in raw
    return enc, ok, ok_bytes


def find_strings(b, src='zh'):
    """Yield (offset, length, text) for length-prefixed strings that read as text in the source language."""
    enc, ok, ok_bytes = make_detector(src)
    i = 0
    while i + 4 <= len(b):
        n = struct.unpack_from('<I', b, i)[0]
        if 2 <= n <= 60000 and i + 4 + n <= len(b):
            try:
                raw = b[i+4:i+4+n]
                t = raw.decode(enc)
                if ok(t) and ok_bytes(raw) and not EMBEDDED.search(t):
                    yield i, n, t
                    i += 4 + n
                    continue
            except UnicodeDecodeError:
                pass
        i += 1


def load_db(path):
    return json.load(open(path, encoding='utf-8')) if os.path.exists(path) else {}


def save_db(db, path):
    tmp = path + '.tmp'
    json.dump(db, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    os.replace(tmp, path)


def encode(text, code, bad=None):
    """Encode for the target game. Characters its code page lacks get a fallback or '?' (collected in bad)."""
    _, enc, _, ascii_punct = lang(code)
    out = []
    for c in text:
        if ascii_punct and c in FALLBACK:
            c = FALLBACK[c]
        try:
            out.append(c.encode(enc))
        except UnicodeEncodeError:
            f = FALLBACK.get(c, '?')
            if f == '?' and bad is not None: bad.add(c)
            out.append(f.encode(enc))
    return b''.join(out)


def translate_part(p, src, db, target, missing, bad, spans=None):
    buf, last = bytearray(), 0
    for off, n, t in find_strings(p, src):
        if EMBEDDED.search(t): continue
        tr = db.get(t) or ''
        if not tr:
            missing.add(t); continue
        e = encode(tr, target, bad)
        buf += p[last:off]
        if spans is not None: spans.append((len(buf), len(e), p[off+4:off+4+n]))
        buf += struct.pack('<I', len(e)) + e
        last = off + 4 + n
    return bytes(buf + p[last:])


def cmd_extract(a):
    db = load_db(a.db); new = 0
    for f in a.files:
        for p in unpack(open(f, 'rb').read())[0]:
            for _, _, t in find_strings(p, a.src):
                if not EMBEDDED.search(t) and t not in db: db[t] = ''; new += 1
    save_db(db, a.db)
    print(f'{len(db)} strings in {a.db}, {new} new, {sum(1 for v in db.values() if not v)} untranslated')


def cmd_build(a):
    db = load_db(a.db); missing, bad = set(), set()
    os.makedirs(a.out, exist_ok=True)
    for f in a.files:
        parts, gz = unpack(open(f, 'rb').read())
        out = [translate_part(p, a.src, db, a.lang, missing, bad) for p in parts]
        data = b''.join(gzip.compress(x, mtime=0) for x in out) if gz else out[0]
        dst = os.path.join(a.out, os.path.basename(f))
        open(dst + '.tmp', 'wb').write(data); os.replace(dst + '.tmp', dst)
        print('wrote', dst)
    if missing: print(f'WARNING: {len(missing)} strings left untranslated (original text kept)')
    if bad: print(f'WARNING: characters missing from {lang(a.lang)[1]}, written as "?": {"".join(sorted(bad))}')


def cmd_check(a):
    """Rebuild in memory and prove that nothing but the translated strings changes."""
    db = load_db(a.db); fail = False
    for f in a.files:
        missing, bad = set(), set()
        parts, _ = unpack(open(f, 'rb').read())
        for k, p in enumerate(parts):
            spans = []
            q = translate_part(p, a.src, db, a.lang, missing, bad, spans)
            back, last = bytearray(), 0               # put the original strings back into the output
            for off, n, orig in spans:
                back += q[last:off] + struct.pack('<I', len(orig)) + orig
                last = off + 4 + n
            back += q[last:]
            if bytes(back) != p:
                print(f'FAIL {f} part {k}: bytes outside translated strings changed'); fail = True
        sus = [] if a.src in CJK_SOURCES else [
            t for p in parts for _, _, t in find_strings(p, a.src) if db.get(t) and (len(t) < 4 or score(t) < 1)]
        print(f'{os.path.basename(f)}: {len(parts)} parts ok, {len(missing)} untranslated'
              + (f', missing from code page: {"".join(sorted(bad))}' if bad else ''))
        for t in sus: print(f'  check this translated source string is real text: {t!r}')
    sys.exit(1 if fail else 0)


def cmd_scan(a):
    for f in a.files:
        parts, _ = unpack(open(f, 'rb').read())
        found = [(k, off, t) for k, p in enumerate(parts) for off, _, t in find_strings(p, a.src)]
        print(f'{len(found):5} {os.path.basename(f)}')
        if a.verbose:
            for k, off, t in found: print(f'      {k}:{off:#07x} {t[:90]!r}')


def cmd_status(a):
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    rows, langs = [], set()
    for mj in sorted(glob.glob(os.path.join(root, 'maps', '*', 'map.json'))):
        d = os.path.dirname(mj); m = json.load(open(mj, encoding='utf-8'))
        cov = {}
        for sf in glob.glob(os.path.join(d, 'strings.*.json')):
            db = load_db(sf)
            if db: cov[os.path.basename(sf)[8:-5]] = sum(1 for v in db.values() if v) / len(db)
        langs |= set(cov) | {m['source']}
        rows.append((os.path.basename(d), m, cov))
    order = [c for c in LANGS if c in langs]
    lines = ['| Map | Type | Version | Author | ' + ' | '.join(lang(c)[0] for c in order) + ' |',
             '|' + '---|' * (4 + len(order))]
    for slug, m, cov in rows:
        title = m['title'] + (f' ({m["original_title"]})' if m.get('original_title') else '')
        cells = []
        for c in order:
            if c == m['source']:
                cells.append(f'[original](maps/{slug}/{c}/)' if glob.glob(os.path.join(root, 'maps', slug, c, '*.h3[cm]'))
                             else 'original (not hosted)')
            elif cov.get(c, 0) >= 1: cells.append(f'[✔](maps/{slug}/{c}/)')
            elif c in cov: cells.append(f'{cov[c]:.0%} done')
            else: cells.append('')
        lines.append(f'| [{title}](maps/{slug}/) | {m["type"]} | {m.get("format", "")} | {m.get("author", "unknown")} | '
                     + ' | '.join(cells) + ' |')
    table = '\n'.join(lines)
    print(table)
    if a.readme:
        s = open(a.readme, encoding='utf-8').read()
        if '<!-- maps -->' not in s: sys.exit(f'{a.readme}: add <!-- maps --> and <!-- /maps --> markers first')
        s = re.sub(r'(<!-- maps -->\n).*?(<!-- /maps -->)', lambda mo: mo.group(1) + table + '\n' + mo.group(2), s, flags=re.S)
        open(a.readme + '.tmp', 'w', encoding='utf-8').write(s); os.replace(a.readme + '.tmp', a.readme)
        print('updated', a.readme)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices=['extract', 'build', 'check', 'scan', 'status'])
    ap.add_argument('files', nargs='*')
    ap.add_argument('--src', default='zh', help='language of the original map (default zh)')
    ap.add_argument('--lang', help='target language: ' + ', '.join(LANGS))
    ap.add_argument('--db', help='translation file (default strings.<lang>.json)')
    ap.add_argument('-o', '--out', help='output folder (default <lang>)')
    ap.add_argument('--readme', help='status: rewrite the table between <!-- maps --> markers')
    ap.add_argument('-v', '--verbose', action='store_true')
    a = ap.parse_args()
    lang(a.src)
    if a.lang: lang(a.lang)
    if a.cmd in ('build', 'check') and not a.lang: ap.error('--lang is required')
    if a.cmd == 'extract' and not (a.db or a.lang): ap.error('give --db or --lang')
    if a.cmd != 'status' and not a.files: ap.error('no input files')
    a.db = a.db or f'strings.{a.lang}.json'
    a.out = a.out or a.lang
    {'extract': cmd_extract, 'build': cmd_build, 'check': cmd_check, 'scan': cmd_scan, 'status': cmd_status}[a.cmd](a)
