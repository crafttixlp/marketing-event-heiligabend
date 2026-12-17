import sys, os, io
from bs4 import BeautifulSoup, NavigableString
from PIL import Image
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT, PNG, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
BRAUN = RGBColor(0x2E, 0x21, 0x18); WEICH = RGBColor(0x5A, 0x46, 0x36)
HOFF = {'gold': 'C8922E', 'gruen': '2F4A2B', 'rot': 'A8322B', 'braun': '6B4428'}
soup = BeautifulSoup(open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read(), 'html.parser')
T = lambda el: ' '.join(el.get_text(' ', strip=True).split()) if el else ''

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
for s in ('left_margin', 'right_margin'): setattr(sec, s, Cm(2))
sec.top_margin, sec.bottom_margin = Cm(1.8), Cm(1.8)
CW = 17.0  # content width cm

st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10.5); st.font.color.rgb = BRAUN
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
st.paragraph_format.space_after = Pt(4)
for name, size, col in (('Title', 26, BRAUN), ('Heading 1', 18, BRAUN), ('Heading 2', 13.5, BRAUN), ('Heading 3', 11.5, WEICH)):
    h = doc.styles[name]; h.font.name = 'Cambria'; h.font.size = Pt(size); h.font.color.rgb = col; h.font.bold = True
    h.element.rPr.rFonts.set(qn('w:asciiTheme'), 'Cambria') if False else None
    rf = h.element.rPr.find(qn('w:rFonts'))
    if rf is not None:
        for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
            rf.attrib.pop(qn(a), None)
        rf.set(qn('w:ascii'), 'Cambria'); rf.set(qn('w:hAnsi'), 'Cambria')
doc.styles['Heading 1'].paragraph_format.space_before = Pt(6)
doc.styles['Heading 1'].paragraph_format.space_after = Pt(6)
doc.styles['Heading 2'].paragraph_format.space_before = Pt(10)
doc.styles['Heading 3'].paragraph_format.space_before = Pt(6)
doc.styles['Heading 3'].paragraph_format.keep_with_next = True

# Fußzeile mit Seitenzahl
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("Z'sammkommen · Veranstaltungsplanung VFW · Seite "); r.font.size = Pt(8.5); r.font.color.rgb = WEICH
r = fp.add_run()
for t, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
    if t:
        e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t); r._r.append(e)
    else:
        e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt; r._r.append(e)
r.font.size = Pt(8.5)

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr(); s = OxmlElement('w:shd')
    s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcol); tcPr.append(s)

def cant_split(row):
    trPr = row._tr.get_or_add_trPr(); e = OxmlElement('w:cantSplit'); trPr.append(e)

def repeat_header(row):
    trPr = row._tr.get_or_add_trPr(); e = OxmlElement('w:tblHeader'); trPr.append(e)

def borders(table, color='D8CBB3'):
    tblPr = table._tbl.tblPr; b = OxmlElement('w:tblBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{side}'); e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4'); e.set(qn('w:color'), color); b.append(e)
    tblPr.append(b)

def no_borders(table):
    tblPr = table._tbl.tblPr; b = OxmlElement('w:tblBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{side}'); e.set(qn('w:val'), 'nil'); b.append(e)
    tblPr.append(b)

def widths(table, cms):
    table.autofit = False
    tblPr = table._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); tblPr.append(lay)
    tw = tblPr.find(qn('w:tblW'))
    if tw is None: tw = OxmlElement('w:tblW'); tblPr.append(tw)
    tw.set(qn('w:type'), 'dxa'); tw.set(qn('w:w'), str(int(sum(cms) * 567)))
    for gc, w in zip(table._tbl.tblGrid.findall(qn('w:gridCol')), cms): gc.set(qn('w:w'), str(int(w * 567)))
    for row in table.rows:
        for c in row.cells:
            for p in c.paragraphs: p.paragraph_format.space_after = Pt(1)
    for row in table.rows:
        for c, w in zip(row.cells, cms): c.width = Cm(w)

cache = {}
def img(src):
    """Pfad -> Stream (verkleinert). SVG -> vorgerenderte PNG."""
    if src in cache: return io.BytesIO(cache[src])
    if src.endswith('.svg'):
        p = os.path.join(PNG, src.replace('/', '__') + '.png')
        if not os.path.exists(p): return None
    else:
        p = os.path.join(ROOT, src)
    if not os.path.exists(p): return None
    im = Image.open(p); im.load()
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1]); im = bg
    else:
        im = im.convert('RGB')
    im.thumbnail((1400, 1400))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=82, optimize=True); cache[src] = b.getvalue()
    return io.BytesIO(cache[src])

def pic(par_or_run_holder, src, width_cm):
    s = img(src)
    if s is None: return False
    par_or_run_holder.add_run().add_picture(s, width=Cm(width_cm)); return True

def para(text, size=None, bold=False, italic=False, color=None, align=None, after=None, style=None):
    p = doc.add_paragraph(style=style)
    if text:
        r = p.add_run(text); r.bold = bold; r.italic = italic
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = color
    if align is not None: p.alignment = align
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def links_text(el):
    return ' · '.join(T(a) for a in el.find_all('a'))

def labeled(label, text, size=9.5):
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(3)
    r = p.add_run(label + ' '); r.bold = True; r.font.size = Pt(size)
    r = p.add_run(text); r.font.size = Pt(size); r.font.color.rgb = WEICH
    return p

def gallery(items, cols=3):
    """items: [(src, caption)]"""
    w = CW / cols
    rows = (len(items) + cols - 1) // cols
    t = doc.add_table(rows=rows, cols=cols); no_borders(t); t.alignment = WD_TABLE_ALIGNMENT.CENTER
    widths(t, [w] * cols)
    for i, (src, cap) in enumerate(items):
        c = t.cell(i // cols, i % cols); p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        pic(p, src, w - 0.4)
        q = c.add_paragraph(); q.alignment = WD_ALIGN_PARAGRAPH.CENTER; q.paragraph_format.space_after = Pt(6)
        r = q.add_run(cap); r.font.size = Pt(8.5); r.font.color.rgb = WEICH
    for row in t.rows: cant_split(row)

# ---------- Kopf / Titelseite ----------
kopf = soup.select_one('header.kopf')
p = para(None, align=WD_ALIGN_PARAGRAPH.CENTER); p.paragraph_format.space_before = Pt(40)
pic(p, 'assets/brand/logo.svg', 12)
para(T(kopf.h1), style='Title', align=WD_ALIGN_PARAGRAPH.CENTER).paragraph_format.space_before = Pt(24)
para(T(kopf.select_one('.kopf__autoren')), size=12, color=WEICH, align=WD_ALIGN_PARAGRAPH.CENTER, after=14)
para(T(kopf.select_one('.vorspann')), size=12.5, align=WD_ALIGN_PARAGRAPH.CENTER, after=24)
p = para(None, align=WD_ALIGN_PARAGRAPH.CENTER)
pic(p, 'event/fotos/tafel.jpg', 14)

para('Hauptlinks der Abgabe-Website', size=11, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER).paragraph_format.space_before = Pt(18)
for a in kopf.select('nav a'):
    para(f"{T(a.span)}: {T(a.small)}", size=10, color=WEICH, align=WD_ALIGN_PARAGRAPH.CENTER, after=1)
sb = soup.select_one('.sobenutzen')
p = para(None, align=WD_ALIGN_PARAGRAPH.CENTER); p.paragraph_format.space_before = Pt(12)
r = p.add_run(T(sb.b) + ' '); r.bold = True; r.font.size = Pt(9.5)
r = p.add_run(T(sb).replace(T(sb.b), '').strip()); r.font.size = Pt(9.5); r.font.color.rgb = WEICH
doc.add_page_break()

# ---------- Inhalt ----------
para('Inhalt', style='Heading 1')
for a in soup.select('.sprungnav a'):
    para(T(a), size=11.5, after=3)

# ---------- Präsentation ----------
pb = soup.select_one('#praesentation')
para(T(pb.h2), style='Heading 1').paragraph_format.space_before = Pt(18)
for a in pb.select('.pk'):
    labeled(T(a.span) + ':', T(a.small), 10.5)
for z in pb.select('.praes-zusatz'):
    para(T(z), size=10.5, after=3)
doc.add_page_break()

def section_head(s):
    para(T(s.select_one('.dach')).upper(), size=9, bold=True, color=RGBColor(0xC8, 0x92, 0x2E), after=0)
    para(T(s.h2), style='Heading 1')
    intro = s.find('p', class_='intro', recursive=True)
    return intro

# ---------- A ----------
sA = soup.select_one('#a'); intro = section_head(sA)
if intro: para(T(intro), italic=True, color=WEICH, after=8)
rows = sA.select('tbody tr')
t = doc.add_table(rows=1, cols=3); borders(t)
for c, txt in zip(t.rows[0].cells, [T(th) for th in sA.select('thead th')]):
    c.paragraphs[0].add_run(txt).bold = True; shade(c, 'E9DFCB')
repeat_header(t.rows[0])
for tr in rows:
    th = tr.th; tds = tr.find_all('td')
    cells = t.add_row().cells
    p = cells[0].paragraphs[0]
    r = p.add_run(T(th.select_one('.nr')) + '  '); r.bold = True; r.font.color.rgb = RGBColor(0xA8, 0x32, 0x2B)
    name = ''.join(x for x in th.strings if x.parent == th).strip()
    r = p.add_run(name); r.bold = True
    q = cells[0].add_paragraph(); r = q.add_run(T(th.select_one('.pkt'))); r.font.size = Pt(9); r.font.color.rgb = WEICH
    cells[1].paragraphs[0].add_run(T(tds[0])).font.size = Pt(9.5)
    r = cells[2].paragraphs[0].add_run(links_text(tds[1])); r.font.size = Pt(8.5); r.font.color.rgb = WEICH
for row in t.rows: cant_split(row)
widths(t, [3.4, 10.2, 3.4])
doc.add_page_break()

# ---------- B ----------
sB = soup.select_one('#b'); section_head(sB)
for k in sB.select('article.karte'):
    t = doc.add_table(rows=1, cols=2); no_borders(t); widths(t, [6.0, 11.0])
    c0, c1 = t.rows[0].cells
    bild = k.select_one('.karte__bild')
    if bild.img:
        pic(c0.paragraphs[0], bild.img['src'], 5.6)
    else:
        p = c0.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(T(bild.b)); r.bold = True; r.font.size = Pt(26); r.font.name = 'Cambria'
        q = c0.add_paragraph(T(bild.span)); q.alignment = WD_ALIGN_PARAGRAPH.CENTER
        shade(c0, 'F6EFE2')
    tx = k.select_one('.karte__text')
    p = c1.paragraphs[0]; r = p.add_run(T(tx.h3)); r.bold = True; r.font.size = Pt(12.5); r.font.name = 'Cambria'
    for pp in tx.find_all('p'):
        cls = pp.get('class') or []
        if 'karte__links' in cls:
            q = c1.add_paragraph(); r = q.add_run('Material: '); r.bold = True; r.font.size = Pt(9)
            r = q.add_run(links_text(pp)); r.font.size = Pt(9); r.font.color.rgb = WEICH
        else:
            q = c1.add_paragraph(); r = q.add_run(T(pp)); r.font.size = Pt(10)
            if 'hinweis' in cls: r.italic = True; r.font.color.rgb = WEICH
    cant_split(t.rows[0])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
doc.add_page_break()

# ---------- C ----------
sC = soup.select_one('#c'); section_head(sC)
slug = {'gold': 'backhof-kornblum', 'gruen': 'kernhof-sulmtal', 'rot': 'obsthof-apfelleiten', 'braun': 'almgrund'}
for h in sC.select('article.hof'):
    farbe = [c.split('--')[1] for c in h['class'] if c.startswith('hof--')][0]
    t = doc.add_table(rows=1, cols=2); no_borders(t); widths(t, [5.5, 11.5])
    c0, c1 = t.rows[0].cells
    pic(c0.paragraphs[0], h.select_one('.hof__kopf img')['src'].replace('logo-negativ', 'logo'), 5.0)
    p = c1.paragraphs[0]
    r = p.add_run(h.select_one('.hof__kopf img')['alt'].replace('Logo ', '')); r.bold = True; r.font.size = Pt(14); r.font.name = 'Cambria'
    r.font.color.rgb = RGBColor.from_string(HOFF[farbe])
    q = c1.add_paragraph(); r = q.add_run(T(h.select_one('.hof__kopf p'))); r.font.color.rgb = WEICH
    q = c1.add_paragraph(); r = q.add_run('Material: '); r.bold = True; r.font.size = Pt(9)
    r = q.add_run(links_text(h.select_one('.hof__links'))); r.font.size = Pt(9); r.font.color.rgb = WEICH
    q = c1.add_paragraph(); r = q.add_run(T(h.select_one('.hof__text h3'))); r.bold = True
    for i, li in enumerate(h.select('.hof__text ol li'), 1):
        q = c1.add_paragraph(f'{i}. {T(li)}'); q.paragraph_format.space_after = Pt(1); q.paragraph_format.left_indent = Cm(0.4)
    shade(c0, 'FBF7EE')
    cant_split(t.rows[0])
    sp = doc.add_paragraph(); sp.paragraph_format.space_after = Pt(6)

# ---------- D ----------
sD = soup.select_one('#d'); doc.add_paragraph(); section_head(sD)
t = doc.add_table(rows=1, cols=2); borders(t)
for c, txt in zip(t.rows[0].cells, ['Werbemittel', 'Beschreibung']):
    c.paragraphs[0].add_run(txt).bold = True; shade(c, 'E9DFCB')
for k in sD.select('a.kachel'):
    cells = t.add_row().cells
    cells[0].paragraphs[0].add_run(T(k.h3)).bold = True
    cells[1].paragraphs[0].add_run(T(k.p))
widths(t, [5.5, 11.5])

# ---------- E ----------
sE = soup.select_one('#e')
doc.add_page_break(); section_head(sE)
fig = sE.select_one('.raum figure')
p = para(None, align=WD_ALIGN_PARAGRAPH.CENTER); pic(p, fig.img['src'], 16.5)
para(T(fig.figcaption), size=9.5, italic=True, color=WEICH, align=WD_ALIGN_PARAGRAPH.CENTER, after=10)
for k in sE.select('.raum__links a.kachel'):
    para(T(k.h3), style='Heading 3')
    para(T(k.p))
for gt in sE.select('h3.galtitel'):
    doc.add_page_break()
    para(T(gt), style='Heading 2')
    ul = gt.find_next_sibling('ul')
    gallery([(li.img['src'], T(li.span)) for li in ul.select('li')], cols=3)

# ---------- F ----------
sF = soup.select_one('#f')
doc.add_page_break(); section_head(sF)
para(T(sF.select_one('.intro')), italic=True, color=WEICH)
para(T(sF.select_one('.gesamt')), bold=True, after=8)

def file_rows(container, t):
    for li in container.select(':scope > ul > li'):
        a = li.a
        typ = T(a.select_one('.typ')) if a.select_one('.typ') else ('BILD' if 'fd__bild' in li.get('class', []) else '')
        name = T(a.span)
        pfad = T(li.select_one('.fd__pfad'))
        cells = t.add_row().cells
        r = cells[0].paragraphs[0].add_run(typ); r.font.size = Pt(7.5); r.bold = True; r.font.color.rgb = WEICH
        r = cells[1].paragraphs[0].add_run(name); r.font.size = Pt(8.5)
        r = cells[2].paragraphs[0].add_run(pfad); r.font.size = Pt(7.5); r.font.name = 'Consolas'; r.font.color.rgb = WEICH

def new_ftable():
    t = doc.add_table(rows=0, cols=3); borders(t, 'E9DFCB'); return t

for g in sF.select('details.fgruppe'):
    s = g.summary
    p = para(T(s.select_one('.fgruppe__t')), style='Heading 2')
    r = p.add_run('  (' + T(s.select_one('.zaehl')) + ')'); r.font.size = Pt(10); r.bold = False; r.font.color.rgb = WEICH
    if s.small: para(T(s.small), size=9, italic=True, color=WEICH, after=3)
    inh = g.select_one('.fgruppe__inh')
    t = new_ftable(); file_rows(inh, t); widths(t, [1.4, 7.0, 8.6])
    for fu in inh.select(':scope > div.funter'):
        h4 = fu.h4
        p = para(''.join(x for x in h4.strings if x.parent == h4).strip(), size=10, bold=True, after=2)
        p.paragraph_format.space_before = Pt(6); p.paragraph_format.keep_with_next = True
        r = p.add_run('  (' + T(h4.select_one('.zaehl')) + ')'); r.font.size = Pt(8.5); r.font.color.rgb = WEICH
        t = new_ftable(); file_rows(fu, t); widths(t, [1.4, 7.0, 8.6])

# ---------- Fuß ----------
para('Hinweise', style='Heading 2').paragraph_format.space_before = Pt(18)
for pp in soup.select('footer.fuss p'):
    para(T(pp), size=9.5, color=WEICH, after=2)

doc.core_properties.title = "Veranstaltungsplanung: Z'sammkommen"
doc.core_properties.author = 'Tobias Konrad und Gabriel Kainbacher'
doc.save(OUT)
print('ok', OUT)
