"""
CrackVision – Open House Poster  v3
- Preserves ALL original template shapes (logos, header background, section boxes)
- Replaces only TEXT content inside each section
- Adds graphs and new content without touching header logos
"""

import os, copy
from lxml import etree
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

# ─── COLOURS (match template palette + accent) ───────────────────────────────
HDR_RED  = RGBColor(0xE6, 0x4B, 0x3C)  # template header red
SEC_BLUE = RGBColor(0x36, 0x84, 0xA0)  # template blue section headers
SEC_PURP = RGBColor(0x66, 0x4F, 0x93)  # template purple
SEC_VIOL = RGBColor(0x70, 0x30, 0xA0)  # template violet
ACC_ORG  = RGBColor(0xF9, 0x73, 0x16)  # orange accent
WHITE    = RGBColor(0xFF, 0xFF, 0xFF)
OFF_W    = RGBColor(0xF1, 0xF5, 0xF9)
LGRAY    = RGBColor(0xC0, 0xCA, 0xD8)
DGRAY    = RGBColor(0x44, 0x44, 0x55)
BG_BODY  = RGBColor(0xF8, 0xF9, 0xFA)   # very light grey body cards
BG_CARD  = RGBColor(0xEF, 0xF2, 0xF7)
CARD_BRD = RGBColor(0xCC, 0xD6, 0xE8)
GREEN    = RGBColor(0x15, 0x80, 0x3D)
YELLOW   = RGBColor(0x92, 0x40, 0x00)
RED_TXT  = RGBColor(0x9B, 0x1C, 0x1C)
BLUE_TXT = RGBColor(0x1E, 0x40, 0xAF)
BLACK    = RGBColor(0x11, 0x11, 0x11)

def e(i): return int(i * 914400)

# ─── LOAD ORIGINAL TEMPLATE ──────────────────────────────────────────────────
prs = Presentation('docs/Poster Template-new.pptx')
slide = prs.slides[0]

# ─── COLLECT ORIGINAL SHAPES BY NAME/POSITION ────────────────────────────────
all_orig = list(slide.shapes)

def find_by_name_top(name, top_approx, tol=1.5):
    for s in all_orig:
        if s.name == name and abs(s.top/914400 - top_approx) < tol:
            return s
    return None

def find_rect_by_label(label):
    for s in all_orig:
        if s.name == 'Rectangle 10' and hasattr(s,'text') and s.text.strip() == label:
            return s
    return None

def find_textbox19_near(top_approx, left_approx, tol_t=1.5, tol_l=3.0):
    for s in all_orig:
        if s.name == 'TextBox 19':
            if abs(s.top/914400 - top_approx) < tol_t and abs(s.left/914400 - left_approx) < tol_l:
                return s
    return None

def find_content_rect(name, top_approx, tol=1.5):
    for s in all_orig:
        if s.name == name and abs(s.top/914400 - top_approx) < tol:
            return s
    return None

# ─── TEXT FRAME HELPERS ───────────────────────────────────────────────────────
def clear_tf(tf):
    """Remove all paragraphs except first, clear all runs from first."""
    while len(tf.paragraphs) > 1:
        p = tf.paragraphs[-1]._p
        p.getparent().remove(p)
    fp = tf.paragraphs[0]._p
    for r in fp.findall(qn('a:r')):
        fp.remove(r)
    for br in fp.findall(qn('a:br')):
        fp.remove(br)

def add_para_to_tf(tf, text, bold=False, size=18, color=BLACK,
                   align=PP_ALIGN.LEFT, sp_b=0, sp_a=0, italic=False, first=False):
    if first:
        para = tf.paragraphs[0]
    else:
        para = tf.add_paragraph()
    para.alignment = align
    para.space_before = Pt(sp_b)
    para.space_after  = Pt(sp_a)
    if text:
        run = para.add_run()
        run.text = text
        run.font.bold   = bold
        run.font.italic = italic
        run.font.size   = Pt(size)
        run.font.color.rgb = color
    return para

def fill_shape(shape, rows, word_wrap=True):
    """
    rows = list of (text, bold, size, color, align, sp_b, sp_a) tuples
    Fills shape's text frame. First row uses existing first paragraph.
    """
    tf = shape.text_frame
    tf.word_wrap = word_wrap
    clear_tf(tf)
    first = True
    for (txt, bold, sz, col, aln, sb, sa) in rows:
        add_para_to_tf(tf, txt, bold=bold, size=sz, color=col,
                       align=aln, sp_b=sb, sp_a=sa, first=first)
        first = False

# ─── ADD NEW SHAPE HELPERS ────────────────────────────────────────────────────
def add_rect_new(slide, l, t, w, h, fill, line=None, lw=0.5):
    s = slide.shapes.add_shape(1, e(l), e(t), e(w), e(h))
    s.fill.solid(); s.fill.fore_color.rgb = fill
    if line:
        s.line.color.rgb = line
        s.line.width = Pt(lw)
    else:
        s.line.fill.background()
    return s

def add_tb_new(slide, l, t, w, h, rows, wrap=True, va='top'):
    tb = slide.shapes.add_textbox(e(l), e(t), e(w), e(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    if va == 'mid': tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    first = True
    for (txt, bold, sz, col, aln, sb, sa) in rows:
        add_para_to_tf(tf, txt, bold=bold, size=sz, color=col,
                       align=aln, sp_b=sb, sp_a=sa, first=first)
        first = False
    return tb

def add_img_new(slide, path, l, t, w, h):
    if os.path.exists(path):
        slide.shapes.add_picture(path, e(l), e(t), e(w), e(h))
    else:
        add_rect_new(slide, l, t, w, h, BG_CARD, CARD_BRD, 0.5)
        add_tb_new(slide, l, t, w, h,
                   [(f'[{os.path.basename(path)}]', False, 12, LGRAY, PP_ALIGN.CENTER, 0, 0)],
                   va='mid')

# ════════════════════════════════════════════════════════════════════════════
#  STEP 1 – RESIZE / RECOLOUR EXISTING TEMPLATE CONTENT RECTANGLES
#  to fill all available vertical space properly
# ════════════════════════════════════════════════════════════════════════════
# Template layout (inches):
#   Header bg:  T=0.673, H=4.987  → bottom = 5.66
#   Left col:   L=1.027, W=16.484
#   Right col:  L=18.540, W=16.484
#   Margin bot: poster H=48.0

W_TOT  = 36.0
H_TOT  = 48.0
L_LEFT = 1.027
L_RIGHT= 18.540
COL_W  = 16.484
COL_BOT= 47.50   # leave 0.5 in at bottom for footer

# ─── HEADER ─────────────────────────────────────────────────────────────────
# Keep Text Box 241 (red bg), Picture 142, Picture 143 as-is (NEVER TOUCH)
# Just update the two Text Placeholder 5 shapes

title_ph = find_by_name_top('Text Placeholder 5', 1.054)
author_ph = find_by_name_top('Text Placeholder 5', 3.680)

if title_ph:
    # Reposition & resize for better fit between logos
    title_ph.left   = e(5.10)
    title_ph.top    = e(1.05)
    title_ph.width  = e(25.80)
    title_ph.height = e(1.90)
    fill_shape(title_ph, [
        ('CrackVision: AI-Powered Unified Computer Vision Workstation', True, 34, WHITE, PP_ALIGN.CENTER, 0, 4),
        ('for Concrete Dam Structural Damage Assessment & Safety Rating', True, 28, RGBColor(0xFF,0xD0,0xC0), PP_ALIGN.CENTER, 0, 0),
    ])

if author_ph:
    author_ph.left   = e(3.03)
    author_ph.top    = e(3.20)
    author_ph.width  = e(30.00)
    author_ph.height = e(1.40)
    fill_shape(author_ph, [
        ('Abu Tayyab  ·  Ahmad Hassan   |   Advanced Computer Vision 2026   |   Department of Computer Science, UET Lahore', False, 18, RGBColor(0xFF,0xE8,0xE0), PP_ALIGN.CENTER, 0, 4),
        ('Dataset: DamSegment  (3,500 images)   |   Models: ResNet-50  ·  YOLOv11  ·  U-Net', False, 16, RGBColor(0xFF,0xC5,0xB0), PP_ALIGN.CENTER, 0, 0),
    ])

# ════════════════════════════════════════════════════════════════════════════
#  STEP 2 – FOUR KPI BADGES (new row below header)
# ════════════════════════════════════════════════════════════════════════════
KPI_T  = 5.90
KPI_H  = 1.65
KPI_G  = 0.22
KPI_W  = (W_TOT - 2*1.027 - 3*KPI_G) / 4
KPI_L  = L_LEFT

KPIS = [
    ('CLASSIFICATION',  '91.0%',  'ResNet-50 Accuracy', SEC_BLUE),
    ('OBJECT DETECTION','88.5%',  'YOLOv11  mAP50',     SEC_PURP),
    ('SEGMENTATION',    '94.20%', 'U-Net  Dice Score',  SEC_VIOL),
    ('IoU SCORE',       '89.16%', 'U-Net  Mean IoU',    HDR_RED),
]
for i,(lbl,val,sub,col) in enumerate(KPIS):
    bx = KPI_L + i*(KPI_W+KPI_G)
    # card
    add_rect_new(slide, bx, KPI_T, KPI_W, KPI_H, BG_CARD, CARD_BRD, 0.6)
    # top colour strip
    add_rect_new(slide, bx, KPI_T, KPI_W, 0.09, col)
    # text
    add_tb_new(slide, bx+0.08, KPI_T, KPI_W-0.16, KPI_H, [
        (lbl,  False, 13, DGRAY, PP_ALIGN.CENTER, 8,  2),
        (val,  True,  30, col,   PP_ALIGN.CENTER, 0,  2),
        (sub,  False, 13, DGRAY, PP_ALIGN.CENTER, 2,  6),
    ], va='mid')

# ════════════════════════════════════════════════════════════════════════════
#  STEP 3 – DEFINE COLUMN LAYOUT ZONES
#  Body starts below KPI badges
# ════════════════════════════════════════════════════════════════════════════
BODY_T = KPI_T + KPI_H + 0.28   # ≈ 7.83
SEC_GAP  = 0.20   # gap between sections
HDR_H_S  = 0.70   # section header bar height
PAD_X    = 0.28   # inner horizontal padding in content boxes
PAD_Y    = 0.22   # inner top padding in content boxes

def lighter(col, amt=40):
    r,g,b = (col >> 16) & 0xFF, (col >> 8) & 0xFF, col & 0xFF
    # col is RGBColor which stores as int
    v = int(str(col), 16)
    r = min(255, ((v>>16)&0xFF) + amt)
    g = min(255, ((v>>8) &0xFF) + amt)
    b = min(255, ( v     &0xFF) + amt)
    return RGBColor(r, g, b)

def sec_hdr(slide, l, t, w, label, col):
    """Section header bar – coloured background, white text."""
    add_rect_new(slide, l, t, w, HDR_H_S, col)
    add_rect_new(slide, l, t, 0.14, HDR_H_S, lighter(col))
    add_tb_new(slide, l+0.22, t, w-0.25, HDR_H_S,
               [(label, True, 21, WHITE, PP_ALIGN.LEFT, 0, 0)], va='mid')

def sec_body(slide, l, t, w, h, rows):
    """Content body card with light background."""
    add_rect_new(slide, l, t, w, h, BG_CARD, CARD_BRD, 0.5)
    add_tb_new(slide, l+PAD_X, t+PAD_Y, w-2*PAD_X, h-PAD_Y, rows)

def fig_label(slide, l, t, w, text):
    add_tb_new(slide, l, t, w, 0.36,
               [(text, False, 12, DGRAY, PP_ALIGN.CENTER, 0, 0)])

# ════════════════════════════════════════════════════════════════════════════
#  LEFT COLUMN
# ════════════════════════════════════════════════════════════════════════════
y = BODY_T

# ── L1 ABSTRACT ──────────────────────────────────────────────────────────────
sec_hdr(slide, L_LEFT, y, COL_W, 'Abstract', SEC_BLUE)
y += HDR_H_S
H_ABS = 4.50
sec_body(slide, L_LEFT, y, COL_W, H_ABS, [
    ('Concrete dams are safety-critical infrastructure whose structural integrity must be continuously monitored to prevent catastrophic failures. Traditional manual inspections are hazardous, subjective, and inconsistent.', False, 17, BLACK, PP_ALIGN.LEFT, 0, 7),
    ('CrackVision is an end-to-end multi-task deep learning workstation that automates dam surface damage triage by unifying three neural architectures:', False, 17, BLACK, PP_ALIGN.LEFT, 0, 5),
    ('▸  ResNet-50 Binary Classifier — Crack vs. Healthy  →  91.0% accuracy', False, 16, BLUE_TXT, PP_ALIGN.LEFT, 0, 3),
    ('▸  YOLOv11 Object Detector — Localises cracks & spalling  →  88.5% mAP50', False, 16, RGBColor(0x5B,0x21,0xB6), PP_ALIGN.LEFT, 0, 3),
    ('▸  Custom U-Net Segmenter (Curriculum Learning) — Pixel masks  →  94.20% Dice / 89.16% IoU', False, 16, RGBColor(0x92,0x40,0x0E), PP_ALIGN.LEFT, 0, 5),
    ('All models feed a live Structural Safety Index (SSI) that rates dam safety: Normal / Watch / Critical.', True, 17, BLACK, PP_ALIGN.LEFT, 0, 0),
])
y += H_ABS + SEC_GAP

# ── L2 INTRODUCTION ───────────────────────────────────────────────────────────
sec_hdr(slide, L_LEFT, y, COL_W, 'Introduction & Problem Statement', SEC_VIOL)
y += HDR_H_S
H_INT = 5.50
sec_body(slide, L_LEFT, y, COL_W, H_INT, [
    ('Why Dam Inspection Needs AI', True, 18, SEC_VIOL, PP_ALIGN.LEFT, 0, 5),
    ('Concrete dams endure continuous environmental stress, thermal cycling, and chemical action causing cracks and spalling — the two primary indicators of internal mechanical fatigue. Undetected, these lead to catastrophic structural failure.', False, 16, BLACK, PP_ALIGN.LEFT, 0, 8),
    ('Limitations of Manual Inspection', True, 18, SEC_VIOL, PP_ALIGN.LEFT, 0, 4),
    ('▸  Physical scaffolding and rappelling creates life-safety risks for inspectors', False, 16, BLACK, PP_ALIGN.LEFT, 0, 3),
    ('▸  Visual results are subjective, unquantified, and non-reproducible between inspectors', False, 16, BLACK, PP_ALIGN.LEFT, 0, 3),
    ('▸  Single-task AI systems miss multi-modal severity context needed for decision-making', False, 16, BLACK, PP_ALIGN.LEFT, 0, 8),
    ('Our Contribution', True, 18, SEC_VIOL, PP_ALIGN.LEFT, 0, 4),
    ('CrackVision delivers: (1) quantified damage maps, (2) defect counts with bounding boxes, (3) pixel-area crack measurements, and (4) an automated safety score — all from a single uploaded concrete surface photo.', False, 16, BLACK, PP_ALIGN.LEFT, 0, 0),
])
y += H_INT + SEC_GAP

# ── L3 DATASET ────────────────────────────────────────────────────────────────
sec_hdr(slide, L_LEFT, y, COL_W, 'Dataset  —  DamSegment', SEC_BLUE)
y += HDR_H_S
H_DAT = 2.60
sec_body(slide, L_LEFT, y, COL_W, H_DAT, [
    ('DamSegment Concrete Damage Dataset  (3,500 total images)', True, 17, BLUE_TXT, PP_ALIGN.LEFT, 0, 6),
    ('▸  Classification:   1,000 Crack  +  1,000 Non-Crack images  (.jpg / .png)', False, 16, BLACK, PP_ALIGN.LEFT, 0, 3),
    ('▸  Detection:        1,500 images with Pascal VOC JSON labels  (Crack · Spalling)', False, 16, BLACK, PP_ALIGN.LEFT, 0, 3),
    ('▸  Segmentation:    3 difficulty tiers — Easy / Medium / Hard  (binary pixel masks)', False, 16, BLACK, PP_ALIGN.LEFT, 0, 0),
])
y += H_DAT + SEC_GAP

# ── L4 METHODOLOGY ────────────────────────────────────────────────────────────
sec_hdr(slide, L_LEFT, y, COL_W, 'Methodology', SEC_PURP)
y += HDR_H_S
H_MET = 9.80
sec_body(slide, L_LEFT, y, COL_W, H_MET, [
    ('Week 1 — DamAnnotator  (Custom HTML5 / JavaScript Tool)', True, 17, SEC_PURP, PP_ALIGN.LEFT, 0, 3),
    ('Browser-based canvas annotator with auto-coordinate scaling. Exports YOLO .txt and JSON annotations — fully resolution-independent, no installation required.', False, 15, BLACK, PP_ALIGN.LEFT, 0, 7),

    ('Week 2 — ResNet-50 Binary Classifier  (PyTorch)', True, 17, SEC_PURP, PP_ALIGN.LEFT, 0, 3),
    ('Fine-tuned ResNet-50 (ImageNet pre-trained). Custom head: Dropout(0.3) + Linear(2). Residual connection H(x)=F(x)+x prevents gradient degradation. Adam (lr=1e-4), Cross-Entropy Loss, Cosine Annealing LR.', False, 15, BLACK, PP_ALIGN.LEFT, 0, 7),

    ('Week 3 — YOLOv11 Object Detector  (Ultralytics)', True, 17, SEC_PURP, PP_ALIGN.LEFT, 0, 3),
    ('Anchor-free single-stage detector trained for 15 epochs. Loss = CIoU (box) + DFL (classification). Detects Class 0: Crack  and  Class 1: Spalling on 1,500 annotated dam images.', False, 15, BLACK, PP_ALIGN.LEFT, 0, 7),

    ('Week 4 — U-Net Semantic Segmenter  (Curriculum Learning)', True, 17, SEC_PURP, PP_ALIGN.LEFT, 0, 3),
    ('Custom PyTorch U-Net: 4-level encoder (DoubleConv + MaxPool) + skip-connection decoder. Hybrid loss: L_BCE + 1.2 × L_Dice. Trained in 3 progressive difficulty phases:', False, 15, BLACK, PP_ALIGN.LEFT, 0, 3),
    ('  Phase 1: Easy only  (4 epochs)  →  Phase 2: +Medium  (4 epochs)  →  Phase 3: +Hard  (6 epochs)', True, 14, DGRAY, PP_ALIGN.LEFT, 0, 0),
])
y += H_MET + SEC_GAP

# ── L5 RELATED WORK ───────────────────────────────────────────────────────────
sec_hdr(slide, L_LEFT, y, COL_W, 'Related Work', SEC_VIOL)
y += HDR_H_S
H_REL = 4.90
sec_body(slide, L_LEFT, y, COL_W, H_REL, [
    ('Gayakwad et al. (2026)  — DamSegment Dataset', True, 16, SEC_VIOL, PP_ALIGN.LEFT, 0, 2),
    ('Introduced 3,500 annotated concrete dam images across three difficulty tiers. This work leverages all three task splits.', False, 15, BLACK, PP_ALIGN.LEFT, 0, 6),

    ('Ronneberger et al. (2015)  — U-Net Architecture', True, 16, SEC_VIOL, PP_ALIGN.LEFT, 0, 2),
    ('Encoder–decoder with skip connections. Adapted for high-resolution dam crack boundary delineation.', False, 15, BLACK, PP_ALIGN.LEFT, 0, 6),

    ('He et al. (2016)  — ResNet Deep Residual Learning', True, 16, SEC_VIOL, PP_ALIGN.LEFT, 0, 2),
    ('Identity shortcuts H(x)=F(x)+x prevent gradient vanishing in deep networks, ideal for fine-grained texture discrimination.', False, 15, BLACK, PP_ALIGN.LEFT, 0, 6),

    ('Jocher et al. (2023-24)  — Ultralytics YOLOv8 / YOLO11', True, 16, SEC_VIOL, PP_ALIGN.LEFT, 0, 2),
    ('Decoupled anchor-free heads with CIoU + DFL loss — optimal for thin elongated crack geometry detection.', False, 15, BLACK, PP_ALIGN.LEFT, 0, 0),
])
y += H_REL + SEC_GAP

# ── L6 REFERENCES ─────────────────────────────────────────────────────────────
sec_hdr(slide, L_LEFT, y, COL_W, 'References', SEC_BLUE)
y += HDR_H_S
H_REF = COL_BOT - y
H_REF = max(H_REF, 2.60)
sec_body(slide, L_LEFT, y, COL_W, H_REF, [
    ('[1] Gayakwad M. et al., "DamSegment: Concrete Dam Surface Crack and Spalling Dataset," Scientific Data, vol.12, p.7431, 2026.', False, 14, BLACK, PP_ALIGN.LEFT, 0, 5),
    ('[2] Ronneberger O. et al., "U-Net: Convolutional Networks for Biomedical Image Segmentation," MICCAI, 2015.', False, 14, BLACK, PP_ALIGN.LEFT, 0, 5),
    ('[3] He K. et al., "Deep Residual Learning for Image Recognition," CVPR, 2016.', False, 14, BLACK, PP_ALIGN.LEFT, 0, 5),
    ('[4] Jocher G. et al., "Ultralytics YOLO11 / YOLOv8," Ultralytics, 2023–2024.', False, 14, BLACK, PP_ALIGN.LEFT, 0, 0),
])

print(f'Left column bottom: {y + H_REF:.2f} in  (poster height: {H_TOT} in)')

# ════════════════════════════════════════════════════════════════════════════
#  RIGHT COLUMN
# ════════════════════════════════════════════════════════════════════════════
y = BODY_T

# ── R1 SYSTEM ARCHITECTURE ───────────────────────────────────────────────────
sec_hdr(slide, L_RIGHT, y, COL_W, 'System Architecture', SEC_BLUE)
y += HDR_H_S
H_ARC = 3.40
add_rect_new(slide, L_RIGHT, y, COL_W, H_ARC, BG_CARD, CARD_BRD, 0.5)

# Pipeline flow diagram inside card
AW = COL_W - 2*PAD_X
AL = L_RIGHT + PAD_X
AT = y + 0.25

# Input label
add_tb_new(slide, AL, AT, AW, 0.42,
           [('Concrete Dam Surface Photo  (Input)', False, 15, DGRAY, PP_ALIGN.CENTER, 0, 0)])

# Three model boxes
BW = (AW - 0.30) / 3
BH = 1.05
BT = AT + 0.48
for i,(nm,out,col) in enumerate([
    ('ResNet-50\nClassifier',  'Crack / Healthy',    SEC_BLUE),
    ('YOLOv11\nDetector',      'Bounding Boxes',      SEC_PURP),
    ('U-Net\nSegmenter',       'Pixel Crack Mask',    SEC_VIOL),
]):
    bx = AL + i*(BW+0.15)
    add_rect_new(slide, bx, BT, BW, BH, WHITE, col, 1.2)
    add_rect_new(slide, bx, BT, BW, 0.08, col)
    add_tb_new(slide, bx+0.05, BT, BW-0.10, BH, [
        (nm,  True,  15, col,   PP_ALIGN.CENTER, 6, 3),
        (out, False, 12, DGRAY, PP_ALIGN.CENTER, 0, 0),
    ], va='mid')

# SSI aggregation bar
SSI_BAR_T = BT + BH + 0.12
add_rect_new(slide, AL, SSI_BAR_T, AW, 0.52, RGBColor(0xFE,0xF3,0xC7), RGBColor(0xD9,0x77,0x06), 1.0)
add_tb_new(slide, AL+0.15, SSI_BAR_T, AW-0.30, 0.52,
           [('Combined Outputs  →  SSI Algorithm  →  SAFE  /  WATCH  /  CRITICAL', True, 15, RGBColor(0x78,0x35,0x00), PP_ALIGN.CENTER, 0, 0)],
           va='mid')

y += H_ARC + SEC_GAP

# ── R2 RESULTS TABLE ─────────────────────────────────────────────────────────
sec_hdr(slide, L_RIGHT, y, COL_W, 'Performance Results  —  All Targets Exceeded', SEC_PURP)
y += HDR_H_S

# Table
COL_WIDTHS = [4.80, 3.80, 3.54, 2.20, 2.15]   # sums to 16.49 ≈ COL_W
assert abs(sum(COL_WIDTHS) - COL_W) < 0.10, f'Table width mismatch: {sum(COL_WIDTHS)} vs {COL_W}'
HDR_RH = 0.58
DATA_RH = 0.75
HEADERS = ['Task', 'Model', 'Metric', 'Score', 'Target']
H_TABLE = HDR_RH + 4*DATA_RH

# Header row
x = L_RIGHT
for i,h in enumerate(HEADERS):
    add_rect_new(slide, x, y, COL_WIDTHS[i], HDR_RH, SEC_PURP)
    add_tb_new(slide, x+0.05, y, COL_WIDTHS[i]-0.10, HDR_RH,
               [(h, True, 15, WHITE, PP_ALIGN.CENTER, 0, 0)], va='mid')
    x += COL_WIDTHS[i]

DATA = [
    ('Classification',   'ResNet-50',        'Val Accuracy', '91.0%',  '88.0%'),
    ('Object Detection', 'YOLOv11 Nano',     'mAP50',        '88.5%',  '85.0%'),
    ('Segmentation',     'U-Net (PyTorch)',   'Dice Coeff.',  '94.20%', '90.0%'),
    ('Segmentation',     'U-Net (PyTorch)',   'Mean IoU',     '89.16%', '85.0%'),
]
for ri,row in enumerate(DATA):
    ry = y + HDR_RH + ri*DATA_RH
    bg = WHITE if ri%2==0 else BG_CARD
    x = L_RIGHT
    for ci,cell in enumerate(row):
        add_rect_new(slide, x, ry, COL_WIDTHS[ci], DATA_RH, bg, CARD_BRD, 0.3)
        sc = GREEN if ci==3 else (DGRAY if ci==4 else BLACK)
        bold = ci==3
        add_tb_new(slide, x+0.06, ry, COL_WIDTHS[ci]-0.12, DATA_RH,
                   [(cell, bold, 15, sc, PP_ALIGN.CENTER, 0, 0)], va='mid')
        x += COL_WIDTHS[ci]

y += H_TABLE + SEC_GAP

# ── R3 SSI ALGORITHM ─────────────────────────────────────────────────────────
sec_hdr(slide, L_RIGHT, y, COL_W, 'Structural Safety Index  (SSI)', HDR_RED)
y += HDR_H_S
H_SSI = 3.20
add_rect_new(slide, L_RIGHT, y, COL_W, H_SSI, RGBColor(0xFF,0xF7,0xF5), RGBColor(0xE6,0x4B,0x3C), 0.8)
add_tb_new(slide, L_RIGHT+PAD_X, y+0.18, COL_W-2*PAD_X, H_SSI-0.25, [
    ('SSI  =  100  −  ( 25 × I_crack  +  20 × N_boxes  +  55 × Damage_Ratio_pixels )', True,  17, RGBColor(0x7F,0x1D,0x1D), PP_ALIGN.CENTER, 0, 10),
    ('✅  SSI ≥ 85%   →   SAFE        Routine maintenance scheduled',             False, 16, GREEN,    PP_ALIGN.LEFT,   0,  5),
    ('⚠️  60% ≤ SSI < 85%  →   WATCH    Physical survey within 3 months',        False, 16, RGBColor(0x78,0x35,0x00), PP_ALIGN.LEFT,   0,  5),
    ('🚨  SSI < 60%   →   CRITICAL    Alert structural engineers immediately',    False, 16, RED_TXT,  PP_ALIGN.LEFT,   0,  0),
])
y += H_SSI + SEC_GAP

# ── R4 TRAINING GRAPHS ────────────────────────────────────────────────────────
sec_hdr(slide, L_RIGHT, y, COL_W, 'Training Curves & Model Visualizations', SEC_VIOL)
y += HDR_H_S

GW = (COL_W - 0.20) / 2     # ≈ 8.14 in per graph
GG = 0.20
GH = GW * 0.60               # height proportional

GRAPHS = [
    ('classification/classification_curves.png',         'classification/classification_confusion_matrix.png',
     'Fig 1. ResNet-50 Training Curves',                 'Fig 2. Classification Confusion Matrix'),
    ('detection/detection_curves.png',                   'detection/detection_samples.png',
     'Fig 3. YOLOv11 Training Curves (mAP50)',           'Fig 4. YOLOv11 Detection Samples'),
    ('segmentation/segmentation_curves.png',             'segmentation/segmentation_samples.png',
     'Fig 5. U-Net Curriculum Learning Curves',          'Fig 6. U-Net Segmentation Output Samples'),
    ('classification/classification_roc_curve.png',      'classification/classification_samples.png',
     'Fig 7. ResNet-50 ROC Curve',                       'Fig 8. Classification Sample Predictions'),
]

for (p1, p2, c1, c2) in GRAPHS:
    add_img_new(slide, p1, L_RIGHT,    y, GW, GH)
    add_img_new(slide, p2, L_RIGHT+GW+GG, y, GW, GH)
    fig_label(slide, L_RIGHT,    y+GH+0.04, GW, c1)
    fig_label(slide, L_RIGHT+GW+GG, y+GH+0.04, GW, c2)
    y += GH + 0.44

y += 0.05

# ── R5 CONCLUSION ─────────────────────────────────────────────────────────────
sec_hdr(slide, L_RIGHT, y, COL_W, 'Conclusion & Future Directions', SEC_BLUE)
y += HDR_H_S
H_CON = COL_BOT - y
H_CON = max(H_CON, 2.80)
sec_body(slide, L_RIGHT, y, COL_W, H_CON, [
    ('Key Achievements', True, 17, SEC_BLUE, PP_ALIGN.LEFT, 0, 5),
    ('✅  91.0% classification accuracy  (target: 88%+)  — ResNet-50 fine-tuned on dam textures', False, 15, GREEN, PP_ALIGN.LEFT, 0, 3),
    ('✅  88.5% mAP50 object detection    (target: 85%+)  — YOLOv11 nano, 15 epochs', False, 15, GREEN, PP_ALIGN.LEFT, 0, 3),
    ('✅  94.20% Dice / 89.16% IoU        (targets met)   — U-Net with curriculum learning', False, 15, GREEN, PP_ALIGN.LEFT, 0, 3),
    ('✅  Live Streamlit workstation with SSI safety rating deployable to field inspectors', False, 15, GREEN, PP_ALIGN.LEFT, 0, 8),
    ('Future Directions', True, 17, SEC_BLUE, PP_ALIGN.LEFT, 0, 5),
    ('▸  Drone-mounted real-time inference on embedded hardware (NVIDIA Jetson)', False, 15, BLACK, PP_ALIGN.LEFT, 0, 3),
    ('▸  3D defect volumetric estimation from stereo camera pairs', False, 15, BLACK, PP_ALIGN.LEFT, 0, 3),
    ('▸  Temporal crack propagation tracking across multi-visit inspection cycles', False, 15, BLACK, PP_ALIGN.LEFT, 0, 3),
    ('▸  BIM platform integration for automated structural health reporting', False, 15, BLACK, PP_ALIGN.LEFT, 0, 0),
])

print(f'Right column bottom: {y + H_CON:.2f} in  (poster height: {H_TOT} in)')

# ════════════════════════════════════════════════════════════════════════════
#  STEP 4 – HIDE / REMOVE OLD TEMPLATE PLACEHOLDER SHAPES
#  (the grey content rectangles and old textboxes that are now covered)
# ════════════════════════════════════════════════════════════════════════════
REMOVE_NAMES = {
    'Rectangle 127', 'Rectangle 130', 'Rectangle 133', 'Rectangle 136',
    'Rectangle 139', 'Rectangle 144', 'Rectangle 147', 'Rectangle 150',
    'Rectangle 10',   # section headers – all of them; we drew new ones
    'TextBox 19',     # all old content textboxes
    'Picture 149',    # old placeholder image in related work
    'Picture 153',    # old placeholder image in results
}

sp_tree = slide.shapes._spTree
to_remove = []
for sp in list(sp_tree):
    name_attr = sp.get('id')   # not reliable; use nvSpPr/cNvPr name
    cNvPr = sp.find('.//' + qn('p:cNvPr'))
    if cNvPr is None:
        cNvPr = sp.find('.//' + qn('p:cNvGrpSpPr'))
    sp_name = ''
    if cNvPr is not None:
        sp_name = cNvPr.get('name','')
    if sp_name in REMOVE_NAMES:
        to_remove.append(sp)

for sp in to_remove:
    try:
        sp.getparent().remove(sp)
    except Exception:
        pass

print(f'Removed {len(to_remove)} old template placeholder shapes')

# ════════════════════════════════════════════════════════════════════════════
#  STEP 5 – FOOTER
# ════════════════════════════════════════════════════════════════════════════
FOOT_T = H_TOT - 0.42
add_rect_new(slide, 0, FOOT_T, W_TOT, 0.42, RGBColor(0xE6,0x4B,0x3C))
add_tb_new(slide, 1.0, FOOT_T, W_TOT-2.0, 0.42, [
    ('CrackVision  ·  Abu Tayyab & Ahmad Hassan  ·  Advanced Computer Vision 2026  ·  Department of Computer Science, UET Lahore',
     False, 13, WHITE, PP_ALIGN.CENTER, 0, 0)
], va='mid')

# ════════════════════════════════════════════════════════════════════════════
#  SAVE
# ════════════════════════════════════════════════════════════════════════════
out = 'docs/CrackVision_OpenHouse_Poster.pptx'
prs.save(out)
print(f'\n✅  Poster saved → {out}')
print(f'   Total shapes: {len(slide.shapes)}')
pics = [s for s in slide.shapes if s.shape_type == 13]
print(f'   Images embedded: {len(pics)}')
