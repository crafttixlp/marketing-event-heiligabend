import sys, os, io
from PIL import Image
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT, PNG, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
BRAUN = RGBColor(0x2E, 0x21, 0x18); WEICH = RGBColor(0x5A, 0x46, 0x36); GOLD = RGBColor(0xA8, 0x32, 0x2B)

doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(1.9); sec.top_margin = Cm(1.5); sec.bottom_margin = Cm(1.4)
sec.footer_distance = Cm(0.7)
st = doc.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(10); st.font.color.rgb = BRAUN
st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Calibri')
pf = st.paragraph_format; pf.space_after = Pt(2); pf.line_spacing = 1.05

fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run("Z'sammkommen · Veranstaltungsplanung VFW · Tobias Konrad und Gabriel Kainbacher · Seite "); r.font.size = Pt(8); r.font.color.rgb = WEICH
r = fp.add_run(); r.font.size = Pt(8)
for t, txt in (('begin', None), (None, 'PAGE'), ('end', None)):
    if t: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), t)
    else: e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
    r._r.append(e)

def img(src, maxpx=1000):
    p = os.path.join(PNG, src.replace('/', '__') + '.png') if src.endswith('.svg') else os.path.join(ROOT, src)
    im = Image.open(p)
    if im.mode in ('RGBA', 'LA', 'P'):
        im = im.convert('RGBA'); bg = Image.new('RGB', im.size, 'white'); bg.paste(im, mask=im.split()[-1]); im = bg
    else: im = im.convert('RGB')
    im.thumbnail((maxpx, maxpx)); b = io.BytesIO(); im.save(b, 'JPEG', quality=82); b.seek(0); return b

def no_borders(t):
    b = OxmlElement('w:tblBorders')
    for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{s}'); e.set(qn('w:val'), 'nil'); b.append(e)
    t._tbl.tblPr.append(b)

def borders(t, color='D8CBB3'):
    b = OxmlElement('w:tblBorders')
    for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        e = OxmlElement(f'w:{s}'); e.set(qn('w:val'), 'single'); e.set(qn('w:sz'), '4'); e.set(qn('w:color'), color); b.append(e)
    t._tbl.tblPr.append(b)

def widths(t, cms):
    t.autofit = False; pr = t._tbl.tblPr
    lay = OxmlElement('w:tblLayout'); lay.set(qn('w:type'), 'fixed'); pr.append(lay)
    for gc, w in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), cms): gc.set(qn('w:w'), str(int(w * 567)))
    for row in t.rows:
        for c, w in zip(row.cells, cms):
            c.width = Cm(w)
            for p in c.paragraphs: p.paragraph_format.space_after = Pt(0)

def shade(cell, hexcol):
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcol)
    cell._tc.get_or_add_tcPr().append(s)

def runs(p, parts, size=None):
    """parts: Text, wobei **fett** markiert ist."""
    for i, seg in enumerate(parts.split('**')):
        if not seg: continue
        r = p.add_run(seg); r.bold = (i % 2 == 1)
        if size: r.font.size = Pt(size)
    return p

def heading(nr, titel, punkte, kriterium):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(7); p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.keep_with_next = True
    pPr = p._p.get_or_add_pPr(); bdr = OxmlElement('w:pBdr'); bt = OxmlElement('w:bottom')
    bt.set(qn('w:val'), 'single'); bt.set(qn('w:sz'), '6'); bt.set(qn('w:color'), 'C8922E'); bt.set(qn('w:space'), '1'); bdr.append(bt); pPr.append(bdr)
    r = p.add_run(f'{nr}  '); r.bold = True; r.font.size = Pt(12.5); r.font.color.rgb = GOLD; r.font.name = 'Cambria'
    r = p.add_run(titel); r.bold = True; r.font.size = Pt(12.5); r.font.name = 'Cambria'
    r = p.add_run(f'   ({punkte} P.) · {kriterium}'); r.font.size = Pt(8.5); r.italic = True; r.font.color.rgb = WEICH

def text(s):
    return runs(doc.add_paragraph(), s)

def bullets(items):
    for it in items:
        p = doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.45); p.paragraph_format.first_line_indent = Cm(-0.3)
        p.paragraph_format.space_after = Pt(1)
        p.add_run('• ').font.color.rgb = GOLD
        runs(p, it)

# ---------- Kopf ----------
t = doc.add_table(rows=1, cols=2); no_borders(t)
c0, c1 = t.rows[0].cells
c0.paragraphs[0].add_run().add_picture(img('assets/brand/logo.svg'), width=Cm(5.2))
p = c1.paragraphs[0]; r = p.add_run('Veranstaltungsplanung: Z’sammkommen'); r.bold = True; r.font.size = Pt(17); r.font.name = 'Cambria'
q = c1.add_paragraph(); r = q.add_run('Zusammenfassung · Partnerarbeit VFW · Tobias Konrad und Gabriel Kainbacher · LBS'); r.font.size = Pt(9); r.font.color.rgb = WEICH
q = c1.add_paragraph(); q.paragraph_format.space_before = Pt(4)
runs(q, 'Genuss-Messe von **SPAR** zu Allerheiligen · **Sa, 23. Oktober 2027, 10–17 Uhr** · **Seifenfabrik Graz** · 4 steirische Höfe, 20 Produkte, eine lange Tafel · freier Eintritt', 9.5)
widths(t, [5.8, 11.4])

# ---------- 1-12 ----------
heading(1, 'Idee', 6, 'kreativ und passend')
text('Eine Genuss-Messe zu Allerheiligen, der Zeit, in der Familien zusammenkommen. Besucher **verkosten und kaufen 20 regionale Produkte für die Allerheiligen-Jause** und lernen die Produzenten persönlich kennen. **SPAR ist Gastgeber** und holt vier Höfe an einen Tisch: Backhof Kornblum (Striezel), Kernhof Sulmtal (Kernöl), Obsthof Apfelleiten (Sturm, Most, Saft) und Almgrund (Käse, Speck, Wild). '
     'Mittelpunkt ist die lange Holztafel **„Der Tisch“**. Dazu kommen Genuss-Pass (Stempelkarte), Schau-Flechten, Kernöl-Verkostung, Jausen- und Kinderecke. Der Ton ist Herbst, Tradition und Familie, ruhig und ohne Party.')

heading(2, 'Ziele', 6, 'klar, realistisch, nachvollziehbar')
text('Messbar bis **30.10.2027** (Ende der Abholtage):')
bullets(['**400 Besucher:** In 7 Stunden sind das rund 57 pro Stunde, gut machbar in der 300-m²-Halle. Die Reichweite kommt über 2.000 Folder, 30 Plakate und Ads. Gezählt wird über die ausgegebenen Genuss-Pässe.',
         '**150 Vorbestellungen:** Bei 200 bis 250 Haushalten muss etwa jeder zweite bis dritte bestellen. Gezählt wird über die Vorbestell-Liste an der Kassa.',
         '**200 Newsletter-/App-Anmeldungen:** Ein voller Genuss-Pass braucht Name und E-Mail. Gezählt wird im Newsletter-System.'])
text('Weitere Ziele sind, die 20 Produkte bekannt zu machen, vor Allerheiligen zu verkaufen und SPAR als Partner regionaler Höfe zu stärken.')

heading(3, 'Zielgruppe', 4, 'genau definiert, Veranstaltung darauf abgestimmt')
text('**Familien und Erwachsene von 30 bis 65 aus Graz und Umgebung**, Genießer und Feinkost-Käufer, dazu Wiederverkäufer wie Gastronomie und kleine Läden.')
bullets(['**Familien:** Samstag, freier Eintritt, Kinderecke und ein Jausenpaket für den Familientisch.',
         '**Genießer:** Verkostungen mit Erklärung, die Produzenten persönlich am Stand und Messepreise.',
         '**30 bis 65:** ruhiger, traditioneller Ton und Werbung auch über Folder, Plakat und Presse, nicht nur digital.',
         '**Wiederverkäufer:** persönliche Einladung, Betreuung am Stand und Produktdatenblätter.'])

heading(4, 'Motto / Titel', 6, 'einprägsamer Titel, passendes Motto, klare Botschaft')
bullets(['**Titel „Z’sammkommen“:** Der Titel ist steirisch, kurz und hat eine doppelte Bedeutung: Die Familie kommt zu Allerheiligen zusammen, und Höfe und Kunden kommen auf der Messe zusammen.',
         '**Motto „4 Höfe. 20 Schätze. 1 Tisch.“:** Der Zahlen-Rhythmus ist leicht zu merken und sagt in sechs Wörtern, was man bekommt.',
         '**Botschaft:** „Alles für eure Allerheiligen-Jause – regional, direkt vom Hof, an einem Tisch.“'])

heading(5, 'Nutzen', 4, 'für Teilnehmer/innen und Unternehmen')
bullets(['**Für Besucher:** alles für die Jause an einem Ort, verkosten vor dem Kauf, die Produzenten persönlich kennenlernen und Messepreise, z. B. das Jausenpaket um 39 €.',
         '**Für SPAR:** Umsatz, Image als Partner der Region, neue Kunden und Kundendaten. Die Beispielrechnung ergibt ca. 1.500 € Gewinn.',
         '**Für die Höfe:** Bekanntheit, direktes Feedback und die Chance auf eine Listung bei SPAR.'])

heading(6, 'Termin', 6, 'Wochentag, Tageszeit, Begründung')
text('**Samstag, 23. Oktober 2027, 10 bis 17 Uhr.** Aufbau ist am Freitag ab 14 Uhr, die Vorbestellungen werden am 29. und 30.10. in der Filiale abgeholt.')
bullets(['**Samstag:** Der Tag ist für die Zielgruppe arbeits- und schulfrei und ein klassischer Einkaufstag.',
         '**Datum:** Der Termin liegt gut eine Woche vor Allerheiligen, wenn die Jause geplant wird. Er liegt vor dem Nationalfeiertag und den Herbstferien, und es bleibt Zeit für Vorbestellungen.',
         '**10 bis 17 Uhr:** Die Messe beginnt nach Frühstück und Einkauf, mittags gibt es die Jausenecke. Das Programm alle zwei Stunden verteilt die Besucher, und die Heimfahrt ist noch bei Tageslicht.'])

heading(7, 'Dekoration', 4, 'kreatives, thematisch passendes Konzept, Atmosphäre')
text('**Konzept:** herbstlich, warm und natürlich mit Holz, Leinen, Jute und Stroh in Creme und Holz, dazu die vier Hoffarben. Es gibt Kürbisse, Äpfel in Kisten und Ähren, Erika als Akzent und LED-Kerzen und Laternen. Die Tafel ist als **Pyramide mit 3 Ebenen** aufgebaut, mit 4 Zonen in den Hoffarben. Alle 20 Produkte stehen mindestens dreimal auf der Tafel, die Preise stehen auf Schiefertafeln.')
text('**Atmosphäre:** Am Eingang riecht es nach frischem Striezel und Kaffee. Das Licht in der alten Industriehalle ist warm und gedimmt, im Hintergrund läuft leise steirische Instrumentalmusik. Die Stimmung ist ruhig und herzlich wie bei einer Familienjause.')

heading(8, 'Catering', 4, 'Speisen und Getränke, Zielgruppe berücksichtigt')
text('Statt eines Caterers gibt es eine **Jausenecke** und Verkostungen an den Ständen. Alles stammt aus den 20 Produkten und wird auf Holz, Papier und Glas statt Plastik serviert.')
bullets(['**Familien und Kinder:** naturtrüber Apfelsaft, Mini-Striezel, kleine Portionen zu kleinen Preisen.',
         '**Vegetarisch:** Kürbiscremesuppe, Striezel und Käse. **Fleischliebhaber:** Jausenbrettl mit Speck und Hirschsalami.',
         '**Erwachsene:** Sturm und Most (erst ab 16) und Kaffee zum Striezel. Die Allergene stehen auf den Schiefertafeln.'])

heading(9, '3 Werbemaßnahmen', 6, 'geeignet und nachvollziehbar begründet')
bullets(['**Folder mit Genuss-Pass (2.000 Stück, 120 €):** Er liegt an der Kassa und bei den Höfen auf und erreicht die Stammkunden zwischen 30 und 65 direkt. Er wird mitgenommen, sodass der Termin sichtbar bleibt. Der Pass sammelt Kontakte und macht Ziel 3 messbar.',
         '**Plakate (30 Stück, 70 €):** Sie hängen im Geschäft, bei den Höfen und an Gemeindetafeln und erreichen Kunden beim Einkauf. Sie sind günstig und hängen 3 Wochen vorher.',
         '**Social Media mit Ads (150 €):** Reels und Fotos der Produkte, eine wöchentliche Hof-Vorstellung und ein Countdown. Die Anzeigen lassen sich genau auf Graz und 30 bis 65 einstellen und sind über Klicks messbar.'])
text('**Ergänzend** gibt es Event-Seite, Pressetext, Einladung an Wiederverkäufer und Werbung im Geschäft. **Nicht gewählt** wurden Radio, TV und Inserate, weil sie zu teuer und zu breit gestreut sind.')

heading(10, 'Flyer', 8, 'Layout, Übersicht, vollständige Infos, Rechtschreibung')
t = doc.add_table(rows=1, cols=2); no_borders(t)
c0, c1 = t.rows[0].cells
c0.paragraphs[0].add_run().add_picture(img('werbung/folder/folder-vorschau.png'), width=Cm(6.2))
p = c1.paragraphs[0]
runs(p, '**Folder DIN lang, 6 Seiten, Wickelfalz.** Er ist im Event-Design gestaltet (Creme, Dunkelbraun und 4 Hoffarben, 2 Schriften) und klar in Seiten gegliedert.')
for s in ['**Titel:** Name, Slogan, Bild der Tafel, Datum und Ort.',
          '**Innen:** Einladung, Programm mit Uhrzeiten und die 4 Höfe mit je 5 Produkten.',
          '**Rückseite:** Jausenpaket-Angebot, Vorbestellung und Abholung, Anfahrt und QR-Code.',
          '**Klappe = Genuss-Pass:** 4 Stempelfelder, Name, E-Mail, DSGVO-Hinweis und Newsletter-Kästchen.']:
    q = c1.add_paragraph(); q.paragraph_format.left_indent = Cm(0.3); runs(q, '• ' + s)
widths(t, [6.6, 10.6])

heading(11, 'Kostenaufstellung', 4, 'vollständig, realistisch, max. 1.000 €')
posten = [('Plakate, 30 Stück', 70), ('Folder mit Genuss-Pass, 2.000 Stück', 120), ('Social-Media-Werbung', 150), ('Event-Seite', 20),
          ('Beschilderung, große Plakate auf Staffeleien', 40), ('Regalstopper / Aufsteller', 40), ('Namensschilder', 15), ('Dekoration', 180),
          ('Willkommens-Kostprobe', 60), ('3 Jausenpakete für die Verlosung', 90), ('Material Kinderecke', 30), ('Reserve (u. a. AKM-Gebühr Musik)', 185)]
half = 6
t = doc.add_table(rows=half + 1, cols=4); borders(t)
for i, (n, b) in enumerate(posten):
    row, col = i % half, (i // half) * 2
    t.cell(row, col).paragraphs[0].add_run(n).font.size = Pt(9)
    q = t.cell(row, col + 1).paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.RIGHT; q.add_run(f'€ {b},–').font.size = Pt(9)
a = t.cell(half, 0).merge(t.cell(half, 2)); r = a.paragraphs[0].add_run('Summe (Budget von SPAR)'); r.bold = True
q = t.cell(half, 3).paragraphs[0]; q.alignment = WD_ALIGN_PARAGRAPH.RIGHT; r = q.add_run('€ 1.000,–'); r.bold = True
for c in t.rows[half].cells: shade(c, 'E9DFCB')
widths(t, [6.2, 2.4, 6.2, 2.4])
p = text('**Das Budget wird eingehalten.** Saalmiete, Standbau, Kostproben und Personal tragen die Höfe. Die Druckpreise sind nach Online-Druckereien geschätzt. **Gewinnrechnung:** Jausenpakete ca. 960 €, Vorbestellungen ca. 940 € und 10 % Umsatzbeteiligung 600 € ergeben ca. 2.500 € Einnahmen und damit ca. **1.500 € Gewinn**.')
p.paragraph_format.space_before = Pt(3)

heading(12, 'Plakat', 10, 'werbewirksam, Schrift, Farben, Layout, Lesbarkeit, Blickfang')
t = doc.add_table(rows=1, cols=2); no_borders(t)
c0, c1 = t.rows[0].cells
p = c0.paragraphs[0]
runs(p, 'Das **Hauptplakat** ist nach **AIDA** aufgebaut: Blickfang, Interesse, Wunsch und Handlung mit Datum, Ort und QR-Code. Dazu kommen Angebots- und Programmplakat sowie eine Flipchart-Vorlage für das handschriftliche Plakat.')
for s in ['**Blickfang:** großer Name und die Illustration der Tafel.',
          '**Schrift:** nur 2 Schriften, Serifenschrift für Titel und eine klare Schrift für Infos, gut lesbar auf Distanz.',
          '**Farben:** Creme und Dunkelbraun mit den 4 Hoffarben als Akzent.',
          '**Layout:** klare Leserichtung von oben nach unten, 7 bis 10 Wörter Kernbotschaft und 1/3 Freiraum.']:
    q = c0.add_paragraph(); q.paragraph_format.left_indent = Cm(0.3); runs(q, '• ' + s)
c1.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
c1.paragraphs[0].add_run().add_picture(img('werbung/plakate/tafel-illustration.svg'), width=Cm(5.0))
widths(t, [11.8, 5.4])

doc.core_properties.title = "Z'sammkommen – Zusammenfassung"
doc.core_properties.author = 'Tobias Konrad und Gabriel Kainbacher'
doc.save(OUT); print('ok')
