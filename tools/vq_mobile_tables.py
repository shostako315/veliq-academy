"""スマホ（390px前後）での表の組み方を、ビルドの時点で決める（2026-12-13）。

_net/vq_net.py の fix_tables の後に通す。何度通しても同じ結果になる。

3列以上の表について、本文の幅（約350px）に表のまま収まるかを文字数から見積もる。
  - 収まる表：data-fit。スマホでも表のまま（15px、列見出し13px）。一番長い列だけ折り返し、他の列は折り返さない（class="nw"）
  - 収まらない表：data-stack。1行を1つの段にし、行の最初のセルを見出しに、他のセルは「小さい灰色の列名（13px・1行）＋値（16px）」を上下に置く。
    値の短い列（class="s"）は2つ横に並べ、長い列は段の幅いっぱいに置く。列名が細い列で1語ずつ折れることがない
見た目は assets/vq-ui.css の末尾「vq-mobile（2026-12-13）」。
"""
import html
import re

TABLE_RE = re.compile(r'<table\b[^>]*>.*?</table>', re.S)
ROW_RE = re.compile(r'<tr\b[^>]*>.*?</tr>', re.S)
CELL_RE = re.compile(r'<(th|td)\b([^>]*)>(.*?)</\1>', re.S)

W = 340          # 390px の画面での本文の幅（350px）から見積もりの誤差を引いたもの
FS = 15          # 表のセルの字の大きさ
HFS = 13         # 列見出し
GAP = 16         # 列の間
MIN_WRAP = 130   # 折り返す列に残す最小の幅
HALF = (W - 16) / 2


def _txt(h):
    h = re.sub(r'<br\s*/?>', '\n', h)
    return html.unescape(re.sub(r'<[^>]+>', '', h)).strip()


def dw(s):
    """表示幅（em）。和字・全角＝1、半角の英数字＝0.58"""
    best = 0.0
    for line in s.split('\n'):
        w = 0.0
        for ch in line.strip():
            o = ord(ch)
            if o >= 0x2E80 or 0xFF00 <= o <= 0xFFEF or ch in '・―…〜':
                w += 1.0
            elif ch == ' ':
                w += 0.3
            elif ch in 'il.,:;|!\'':
                w += 0.3
            elif ch.isupper() or ch in 'mwMW':
                w += 0.72
            else:
                w += 0.58
        best = max(best, w)
    return best


def _cls(attrs, c):
    m = re.search(r'\sclass="([^"]*)"', attrs)
    if m:
        if c in m.group(1).split():
            return attrs
        return attrs[:m.start()] + ' class="%s %s"' % (m.group(1), c) + attrs[m.end():]
    return attrs + ' class="%s"' % c


def tune_table(tb):
    head = tb[:tb.index('>') + 1]
    if ('role="presentation"' in head or 'data-k2' in head or 'va-kv' in head or re.search(r'(col|row)span', tb)
            or re.search(r'<(input|select|textarea|button)\b', tb) or tb.count('<table') > 1):
        return tb
    rows = ROW_RE.findall(tb)
    hdr = [r for r in rows if '<td' not in r]
    body = [r for r in rows if '<td' in r]
    if not body:
        return tb
    ncol = max(len(CELL_RE.findall(r)) for r in rows)
    if ncol < 3:
        return tb
    heads = [_txt(c[2]) for c in CELL_RE.findall(hdr[-1])] if hdr else []
    vmax = [0.0] * ncol
    for r in body:
        for i, c in enumerate(CELL_RE.findall(r)):
            vmax[i] = max(vmax[i], dw(_txt(c[2])))
    hw = [dw(heads[i]) if i < len(heads) else 0 for i in range(ncol)]
    # 列見出しは2行まで折り返してよい
    nat = [max(vmax[i] * FS, hw[i] * HFS / 2, 2.5 * FS) for i in range(ncol)]
    widest = max(range(ncol), key=lambda i: nat[i])
    rest = sum(nat) - nat[widest] + GAP * (ncol - 1)
    fit = rest + min(nat[widest], MIN_WRAP) <= W
    wraps = rest + nat[widest] > W  # 一番長い列は折り返す
    # 列見出しを1行のままにしても収まるなら、見出しも折り返さない（「コード／ネーム」のような途中の折れを防ぐ）
    natf = [max(nat[i], hw[i] * HFS) for i in range(ncol)]
    restf = sum(natf) - natf[widest] + GAP * (ncol - 1)
    head_nw = fit and restf + min(natf[widest], MIN_WRAP) <= W
    if head_nw:
        wraps = restf + natf[widest] > W

    def mark(r):
        i = [-1]

        def cell(m):
            i[0] += 1
            tag, attrs, inner = m.group(1), m.group(2), m.group(3)
            k = i[0]
            attrs = re.sub(r'\sdata-label="[^"]*"', '', attrs) if fit else attrs
            for c in ('s', 'h', 'nw'):
                attrs = re.sub(r'(\sclass="[^"]*?)\s*(?<![\w-])%s(?![\w-])' % c, r'\1', attrs).replace(' class=""', '')
            if fit:
                if k != widest or not wraps:
                    attrs = _cls(attrs, 'nw')
            elif tag == 'td' or k > 0:
                if k == 0:
                    attrs = _cls(attrs, 'h')
                else:
                    if 'data-label' not in attrs and k < len(heads) and heads[k]:
                        attrs += ' data-label="%s"' % html.escape(heads[k], quote=True)
                    if vmax[k] <= 10 and hw[k] <= 12.5:
                        attrs = _cls(attrs, 's')
            return '<%s%s>%s</%s>' % (tag, attrs, inner, tag)
        return CELL_RE.sub(cell, r)

    def mark_head(r):
        def cell(m):
            tag, attrs, inner = m.group(1), m.group(2), m.group(3)
            attrs = re.sub(r'(\sclass="[^"]*?)\s*(?<![\w-])nw(?![\w-])', r'\1', attrs).replace(' class=""', '')
            if head_nw:
                attrs = _cls(attrs, 'nw')
            return '<%s%s>%s</%s>' % (tag, attrs, inner, tag)
        return CELL_RE.sub(cell, r)

    out = tb
    for r in body:
        out = out.replace(r, mark(r), 1)
    for r in hdr:
        out = out.replace(r, mark_head(r), 1)
    h2 = head
    h2 = re.sub(r'\s(data-stack|data-fit)(?=[\s>])', '', h2)
    h2 = h2.replace('<table', '<table data-fit' if fit else '<table data-stack', 1)
    return h2 + out[len(head):]


def tune_tables(t):
    if '<table' not in t:
        return t
    return TABLE_RE.sub(lambda m: tune_table(m.group(0)), t)
