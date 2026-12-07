"""UYAP UDF + Word (.docx) dilekçe üretici.

Kullanım:
    python3 -I tools/udf_build.py kaynak.txt cikti.udf cikti.docx

Kaynak dosyada her satır bir paragraftır ve satır başındaki etiket türünü belirler:
    #C metin        ortalı, kalın başlık (mahkeme adı)
    #R metin        sağa yaslı satır (dosya numarası)
    #E              boş satır
    #S              boş satır (künye arası)
    #L ETİKET\t\t:| metin     künye satırı; "|" öncesi kalın etiket
    #LS ...         künye satırı, altında boşluk
    #A metin        künye altındaki adres satırı (#AS: altında boşluk)
    #I metin        künyede girintili devam satırı (2- Ad SOYAD gibi)
    #P metin        numarasız, ilk satırı girintili paragraf (ceza dilekçelerinin akıcı üslubu)
    #N metin        AÇIKLAMALAR altındaki otomatik numaralı paragraf
                    (her #K başlığından sonra numaralandırma 1'den yeniden başlar)
    #D metin        madde işaretli liste (#DS: listenin son maddesi)
    #T metin        NETİCE VE TALEP altındaki numaralı talep (#TB: son talep, kalın)
    #SIG1 / #SIG    imza bloğu (ilk satır / ortalı satırlar)
    #K metin        kalın başlık (AÇIKLAMALAR, ara başlıklar, EKLER);  #KN metin  numaralı ek
Satır içi vurgu (ölçülü kullanılmalı):
    **kalın**   __altı çizili__   **__kalın ve altı çizili__**
"""
import re
import sys
import zipfile

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

SB = ' SpaceBelow="8.503938"'
NUM = ' Numbered="true" NumberType="NUMBER_TYPE_NUMBER_DOT" ListLevel="1" ListId="{}" LeftIndent="25.0" Alignment="3"'
BUL = ' Bulleted="true" BulletType="BULLET_TYPE_ELLIPSE" ListLevel="1" ListId="2" LeftIndent="25.0"'
PATTR = {
    'E': '', 'S': '', 'C': ' Alignment="1"', 'R': ' Alignment="2"' + SB,
    'L': '', 'LS': SB, 'A': '', 'AS': SB, 'I': ' LeftIndent="106.3125"',
    'P': ' Alignment="3" FirstLineIndent="35.4375" SpaceBelow="4.0"',
    'N': NUM.format(3) + SB, 'D': BUL, 'DS': BUL + SB,
    'T': NUM.format(1), 'TB': NUM.format(1),
    'SIG1': ' LeftIndent="0.0"', 'SIG': ' Alignment="1"', 'K': ' Alignment="3"',
    'KN': ' Alignment="3" NumberType="NUMBER_TYPE_NUMBER_TRE" SecListTypeLevel1="NUMBER_TYPE_NUMBER_TRE"'
          ' ListLevel="1" Numbered="true" ListId="4" LeftIndent="25.0"',
}
BOLD_KINDS = ('C', 'SIG1', 'SIG', 'K')


def inline_runs(text, bold=False):
    """'**' kalın, '__' altı çizili işaretlerini (metin, kalın, altıçizili) parçalarına böler."""
    runs, b, u = [], bold, False
    for tok in re.split(r'(\*\*|__)', text):
        if tok == '**':
            b = not b
        elif tok == '__':
            u = not u
        elif tok:
            runs.append((tok, b, u))
    return runs


def parse(lines):
    items = []
    for line in lines:
        kind, _, text = line[1:].partition(' ')
        if kind not in PATTR:
            raise SystemExit(f'Bilinmeyen etiket: {line[:20]!r}')
        if kind in ('L', 'LS'):
            label, _, rest = text.partition('|')
            runs = [(label, True, False)] + inline_runs(rest)
        else:
            runs = inline_runs(text, bold=kind in BOLD_KINDS)
        items.append((kind, runs))
    return items


def write_udf(items, path):
    body, paras, sec = '', [], 0
    for kind, runs in items:
        if kind == 'K':
            sec += 1
        pattr = NUM.format(10 + sec) + SB if kind == 'N' else PATTR[kind]
        runs = [r for r in runs if r[0]] + [('\n', False, False)]
        xml = ''
        for s, b, u in runs:
            attrs = (' bold="true"' if b else '') + (' underline="true"' if u else '')
            xml += f'<content{attrs} startOffset="{len(body)}" length="{len(s)}" />'
            body += s
        paras.append(f'<paragraph{pattr}>{xml}</paragraph>')
    assert ']]>' not in body
    doc = ('<?xml version="1.0" encoding="UTF-8" ?> \n\n<template format_id="1.8" >\n'
           f'<content><![CDATA[{body}]]></content>'
           '<properties><pageFormat mediaSizeName="1" leftMargin="42.525" rightMargin="42.525" topMargin="42.525"'
           ' bottomMargin="42.525" paperOrientation="1" headerFOffset="20.0" footerFOffset="20.0" /></properties>\n'
           '<elements resolver="hvl-default" >\n' + ''.join(paras) + '\n</elements>\n'
           '<styles><style name="default" description="Geçerli" family="Dialog" size="12" bold="false" italic="false"'
           ' foreground="-13421773" /><style name="hvl-default" family="Times New Roman" size="12"'
           ' description="Gövde" /></styles>\n</template>')
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('content.xml', doc.encode('utf-8'))
    return len(body), len(paras)


def write_docx(items, path):
    d = Document()
    st = d.styles['Normal']
    st.font.name = 'Times New Roman'
    st.font.size = Pt(12)
    st.element.rPr.rFonts.set('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}eastAsia',
                              'Times New Roman')
    for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(d.sections[0], m, Cm(1.5))
    cnt = {'N': 0, 'T': 0, 'KN': 0}
    for kind, runs in items:
        if kind == 'K':
            cnt['N'] = 0
        p = d.add_paragraph()
        pf = p.paragraph_format
        pf.space_before = Pt(0)
        pf.space_after = Pt(6) if kind in ('R', 'LS', 'AS', 'N', 'DS') else Pt(0)
        for t in (Cm(1.25), Cm(2.5), Cm(3.75)):
            pf.tab_stops.add_tab_stop(t)
        if kind in ('N', 'T', 'TB', 'KN'):
            k = 'T' if kind == 'TB' else kind
            cnt[k] += 1
            p.add_run(f'{cnt[k]}- ' if kind == 'KN' else f'{cnt[k]}. ')
            pf.left_indent, pf.first_line_indent = Cm(0.9), Cm(-0.5)
        elif kind in ('D', 'DS'):
            p.add_run('• ')
            pf.left_indent, pf.first_line_indent = Cm(0.9), Cm(-0.4)
        elif kind == 'I':
            pf.left_indent = Cm(3.75)
        elif kind == 'P':
            pf.first_line_indent = Cm(1.25)
            pf.space_after = Pt(3)
        for s, b, u in runs:
            if s:
                r = p.add_run(s)
                r.bold, r.underline = b, u
        if kind in ('C', 'SIG'):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif kind == 'R':
            p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        elif kind in ('P', 'N', 'T', 'TB', 'K', 'KN'):
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    d.save(path)


if __name__ == '__main__':
    src, udf_out, docx_out = sys.argv[1:4]
    items = parse(open(src, encoding='utf-8').read().rstrip('\n').split('\n'))
    chars, paras = write_udf(items, udf_out)
    write_docx(items, docx_out)
    print(f'{chars} karakter, {paras} paragraf')
