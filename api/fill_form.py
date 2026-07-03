import io
import os
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PAGE_W, PAGE_H = 595, 842

FONT_NAME = "DejaVuSans"
FONT_PATH = os.path.join(BASE_DIR, "fonts", "DejaVuSans.ttf")
FONT_BOLD_NAME = "DejaVuSans-Bold"
FONT_BOLD_PATH = os.path.join(BASE_DIR, "fonts", "DejaVuSans-Bold.ttf")

if not os.path.exists(FONT_PATH):
    FONT_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    FONT_BOLD_PATH = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

if FONT_NAME not in pdfmetrics.getRegisteredFontNames():
    pdfmetrics.registerFont(TTFont(FONT_NAME, FONT_PATH))
if FONT_BOLD_NAME not in pdfmetrics.getRegisteredFontNames():
    pdfmetrics.registerFont(TTFont(FONT_BOLD_NAME, FONT_BOLD_PATH))


FIELDS = {
    "fio":                  (1, 308, 127, 563, 140, 11, "left"),
    "familia":               (1, 215, 248, 522, 271, 10, "comb", 23, 5),
    "imya":                  (1, 215, 276, 522, 299, 10, "comb", 23, 7),
    "otchestvo":             (1, 215, 304, 522, 327, 10, "comb", 23, 7),
    "birth_day":             (1, 360, 332, 387, 343, 9, "comb", 2),
    "birth_month":           (1, 419, 332, 446, 343, 9, "comb", 2),
    "birth_year":            (1, 468, 332, 522, 343, 9, "comb", 4),
    "pol":                   (1, 511, 350, 521, 360, 9, "comb", 1, 1),
    "grazhdanstvo":          (1, 511, 367, 521, 377, 9, "comb", 1, 1),
    "strana_grazhdanstva":   (1, 150, 384, 503, 399, 9, "comb", 28),
    "uslovie":               (1, 508, 420, 522, 436, 9, "comb", 1, 7),
    "dostizhenie_a":         (1, 513, 526, 526, 538, 9, "comb", 1),
    "dostizhenie_b":         (1, 513, 570, 526, 582, 9, "comb", 1),
    "dostizhenie_v":         (1, 513, 605, 526, 617, 9, "comb", 1),

    "spec_usloviya":         (2, 508, 52, 522, 64, 9, "comb", 1),
    "spec_usloviya_text": (2, [(148, 108, 522, 119), (148, 119, 522, 131), (148, 131, 522, 143), (148, 143, 522, 154)], 8, "comb", 28),

    "vid_dok":                (2, 508, 445, 522, 457, 9, "comb", 1),
    "pasport_seriya_nomer":   (2, 221, 497, 503, 509, 9, "comb", 22, 7),
    "pasport_day":            (2, 360, 507, 387, 518, 9, "comb", 2),
    "pasport_month":          (2, 419, 507, 446, 518, 9, "comb", 2),
    "pasport_year":           (2, 468, 507, 522, 518, 9, "comb", 4),
    "kem_vydan": (2, [(150, 546, 522, 558), (150, 558, 522, 569), (150, 569, 522, 581)], 8, "comb", 28),
    "kod_podrazd":            (2, 428, 606, 522, 618, 9, "comb", 7),
    "mesto_rozhd": (2, [(150, 641, 522, 652), (150, 652, 522, 663)], 8, "comb", 28),

    "adres_strana":           (2, 202, 758, 522, 770, 9, "comb", 24),
    "adres_subject":          (2, 148, 786, 522, 798, 9, "comb", 28),

    "tip_np":                 (3, 508, 29, 522, 41, 9, "comb", 1),
    "adres_index":             (3, 442, 65, 522, 77, 9, "comb", 6),
    "adres_ulitsa": (3, [(188, 81, 522, 93), (188, 93, 522, 105), (188, 105, 522, 116)], 8, "comb", 25),

    "fact_strana":             (3, 202, 169, 522, 181, 9, "comb", 26),
    "fact_subject":            (3, 148, 197, 522, 209, 9, "comb", 28),
    "fact_index":              (3, 442, 213, 522, 225, 9, "comb", 6),
    "fact_ulitsa": (3, [(188, 229, 522, 241), (188, 241, 522, 253), (188, 253, 522, 264)], 8, "comb", 25),

    "telefon":                 (3, 150, 310, 522, 322, 9, "comb", 28),
    "email":                   (3, 150, 322, 522, 333, 9, "comb", 28),
    "snils":                   (3, 335, 361, 522, 373, 9, "comb", 14),

    "dok_obr_vid":             (3, 511, 414, 525, 426, 9, "comb", 1),
    "dok_obr_tip":             (3, 484, 453, 525, 465, 9, "comb", 3),

    "obr_kod":                 (3, 188, 527, 233, 537, 9, "comb", 3, 1),
    "obr_seriya":              (3, 278, 527, 360, 537, 9, "comb", 6, 1),
    "obr_nomer":               (3, 188, 538, 522, 549, 9, "comb", 25),
    "obr_reg_nomer":           (3, 281, 551, 522, 563, 9, "comb", 18),
    "obr_strana":              (3, 188, 572, 522, 584, 9, "comb", 25),
    "obr_god":                 (3, 468, 588, 522, 600, 9, "comb", 4),
    "obr_day":                 (3, 360, 605, 387, 616, 9, "comb", 2),
    "obr_month":               (3, 419, 605, 446, 616, 9, "comb", 2),
    "obr_year":                (3, 468, 605, 522, 616, 9, "comb", 4),
    "obr_mesto_kod":           (3, 508, 621, 522, 633, 9, "comb", 1),
    "obr_tip_org":             (3, 495, 666, 522, 678, 9, "comb", 2),

    "obr_naim_org": (4, [(148, 41, 522, 52), (148, 52, 522, 64), (148, 64, 522, 76),
                         (148, 76, 522, 87), (148, 87, 522, 99)], 8, "comb", 28),
    "iryak":                   (4, 508, 156, 522, 168, 9, "comb", 1),
    "zoom_login":              (4, 255, 184, 522, 195, 9, "comb", 20),
    "inostrannyj_yazyk":       (4, 148, 251, 522, 262, 9, "comb", 28, 1),

    "contact1_name":           (5, 290, 44, 563, 54, 9, "left"),
    "contact1_phone":          (5, 222, 64, 563, 74, 9, "left"),
    "contact1_adres":          (5, 195, 92, 563, 102, 9, "left"),

    "contact2_name":           (5, 290, 154, 563, 164, 9, "left"),
    "contact2_phone":          (5, 222, 174, 563, 184, 9, "left"),
    "contact2_adres":          (5, 195, 202, 563, 212, 9, "left"),
}


COMB_PITCH = 13.36


def _to_pdf_rect(x0, y0_top, x1, y1_top):
    return x0, PAGE_H - y1_top, x1, PAGE_H - y0_top


def _fit_font_size(c, text, font, max_fs, min_fs, max_width):
    fs = max_fs
    while fs > min_fs and c.stringWidth(text, font, fs) > max_width:
        fs -= 0.5
    return fs



def _draw_comb(c, x0, y0_top, x1, y1_top, text, fs, font=FONT_NAME, num_cells=None, y_offset=0):
    
    _, pdf_y0, _, pdf_y1 = _to_pdf_rect(x0, y0_top, x1, y1_top)
    
  
    box_height = pdf_y1 - pdf_y0

    
    baseline = pdf_y0 + (box_height - fs) / 2 + y_offset

    c.setFont(font, fs)
    
    
    total_width = x1 - x0
    cells = num_cells if num_cells else len(text)
    cell_width = total_width / cells
    
    text_str = str(text)
    for i, char in enumerate(text_str):
        if i >= cells: break
        
       
        char_width = c.stringWidth(char, font, fs)
        x_pos = x0 + (i * cell_width) + (cell_width - char_width) / 2
        
        c.drawString(x_pos, baseline, char)

def _draw_single(c, x0, y0_top, x1, y1_top, text, fs, align, font=FONT_NAME, pad=3, num_cells=None, y_offset=0):
    if text is None or str(text) == "":
        return

    align = str(align).strip().lower()

    if align == "comb":
        _draw_comb(c, x0, y0_top, x1, y1_top, text, fs, font=font, num_cells=num_cells)
        return

    
    _, pdf_y0, _, pdf_y1 = _to_pdf_rect(x0, y0_top, x1, y1_top)
    
    
    box_height = pdf_y1 - pdf_y0
    baseline = pdf_y0 + (box_height - fs) / 2 + y_offset

    c.setFont(font, fs)
    text_str = str(text)
    
    
    if align == "center":
        tw = c.stringWidth(text_str, font, fs)
        x = x0 + (x1 - x0 - tw) / 2
    elif align == "right":
        tw = c.stringWidth(text_str, font, fs)
        x = x1 - pad - tw
    else: 
    
        x = x0 + pad
        
    c.drawString(x, baseline, text_str)


def _wrap_text(c, text, font, fs, max_width):
    words = str(text).split()
    lines = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        if c.stringWidth(trial, font, fs) <= max_width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _wrap_text_comb(text, n_cells_per_row):
    words = str(text).split(" ")
    lines = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        if len(trial) <= n_cells_per_row or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    final = []
    for line in lines:
        while len(line) > n_cells_per_row:
            final.append(line[:n_cells_per_row])
            line = line[n_cells_per_row:]
        final.append(line)
    return final


def _draw_multiline(c, rows, text, fs, align, font=FONT_NAME, pad=3):
    if not text:
        return
    text = str(text)
    x0, y0, x1, y1 = rows[0]

    if align == "comb":
        n_cells = max(1, int(round((x1 - x0) / COMB_PITCH)))
        lines = _wrap_text_comb(text, n_cells)
        if len(lines) > len(rows):
            head = lines[: len(rows) - 1]
            tail = " ".join(lines[len(rows) - 1:])
            lines = head + [tail]
        for row, line in zip(rows, lines):
            _draw_comb(c, row[0], row[1], row[2], row[3], line, fs, font=font, num_cells=n_cells)
        return

    max_w = (x1 - x0) - 2 * pad
    lines = _wrap_text(c, text, font, fs, max_w)

    while len(lines) > len(rows) and fs > 6:
        fs -= 0.5
        max_w = (x1 - x0) - 2 * pad
        lines = _wrap_text(c, text, font, fs, max_w)

    if len(lines) > len(rows):
        head = lines[: len(rows) - 1]
        tail = " ".join(lines[len(rows) - 1:])
        lines = head + [tail]

    for row, line in zip(rows, lines):
        _draw_single(c, row[0], row[1], row[2], row[3], line, fs, align, font=font, pad=pad)

def _build_overlay(data: dict, n_pages: int) -> PdfReader:
    buf = io.BytesIO()
    c = canvas.Canvas(buf, pagesize=(PAGE_W, PAGE_H))
    c.setFillColorRGB(0, 0, 0.55)

    for page_num in range(1, n_pages + 1):
        for key, spec in FIELDS.items():
            if spec[0] != page_num:
                continue
            value = data.get(key)
            if value in (None, ""):
                continue
            
            if isinstance(spec[1], list):
                _draw_multiline(c, spec[1], value, spec[2], spec[3])
            else:
                
                x0, y0, x1, y1, fs, align = spec[1], spec[2], spec[3], spec[4], spec[5], spec[6]
                
                # Достаем дополнительные параметры, если они есть (num_cells и y_offset)
                num_cells = spec[7] if len(spec) > 7 else None
                y_offset = spec[8] if len(spec) > 8 else 0
                
                if align == "comb":
                    _draw_comb(c, x0, y0, x1, y1, value, fs, num_cells=num_cells, y_offset=y_offset)
                else:
                    _draw_single(c, x0, y0, x1, y1, value, fs, align, y_offset=y_offset)
        
        c.showPage()
    c.save()
    buf.seek(0)
    return PdfReader(buf)


def fill_mgu_form(data: dict, input_pdf: str, output_pdf: str):
    reader = PdfReader(input_pdf)
    overlay_reader = _build_overlay(data, len(reader.pages))

    writer = PdfWriter()
    for i, page in enumerate(reader.pages):
        page.merge_page(overlay_reader.pages[i])
        writer.add_page(page)

    with open(output_pdf, "wb") as f:
        writer.write(f)
    return output_pdf


if __name__ == "__main__":
    import json
    import sys

    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    fill_mgu_form(data, os.path.join(BASE_DIR, "заявление.pdf"), sys.argv[2])
    print(f"Saved: {sys.argv[2]}")
