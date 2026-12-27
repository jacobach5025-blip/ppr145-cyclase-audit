#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST
"""06_build_ko_pdf.py — Claude Conjecture #145 (PPR-like × class III cyclase) 독립 감사논문
국문 PDF 빌더 (ReportLab). 결과는 publish/ppr145-cyclase-audit/MANUSCRIPT_KO.pdf.

입력: figures/fig1–fig4 (*.png), results/*.json (수치는 본 스크립트에 고정 기재; 재계산은
scripts/01–05로 검증). 폰트: reports/assets/fonts/Noto*KR*.ttf.
"""
import os
import shutil

from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
                                CondPageBreak, Table, TableStyle, Image, KeepTogether, Flowable,
                                NextPageTemplate)

UPDATE_TS = os.environ.get("PPR145_UPDATE_TS") or "2026-12-27 16:45 KST"
VERSION = "v1.0.0"
DATADATE = "2026-12-27"

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(PKG))  # workspace root
FONT_DIR = os.path.join(ROOT, "reports", "assets", "fonts")
CHART_DIR = os.path.join(PKG, "figures")
PKG_PDF = os.path.join(PKG, "MANUSCRIPT_KO.pdf")
OUT_PDF = os.path.join(ROOT, "reports", "2026-145-PPR-cyclase-AF3-10모델-감사논문.pdf")

for name, fn in [
    ("NotoSansKR", "NotoSansKR-Regular.ttf"),
    ("NotoSansKR-Medium", "NotoSansKR-Medium.ttf"),
    ("NotoSansKR-Bold", "NotoSansKR-Bold.ttf"),
    ("NotoSerifKR-Regular", "NotoSerifKR-Regular.ttf"),
    ("NotoSerifKR-SemiBold", "NotoSerifKR-SemiBold.ttf"),
    ("NotoSerifKR-Bold", "NotoSerifKR-Bold.ttf"),
    ("NotoSerifKR-Black", "NotoSerifKR-Black.ttf"),
]:
    pdfmetrics.registerFont(TTFont(name, os.path.join(FONT_DIR, fn)))
addMapping("NotoSansKR", 0, 0, "NotoSansKR")
addMapping("NotoSansKR", 1, 0, "NotoSansKR-Bold")
addMapping("NotoSansKR", 0, 1, "NotoSansKR")
addMapping("NotoSansKR", 1, 1, "NotoSansKR-Bold")
addMapping("NotoSerifKR", 0, 0, "NotoSerifKR-Regular")
addMapping("NotoSerifKR", 1, 0, "NotoSerifKR-Bold")

NAVY = HexColor("#1B2A41")
NAVY_SOFT = HexColor("#2C4360")
SLATE = HexColor("#54657A")
INK = HexColor("#1F2937")
MUTED = HexColor("#6B7A8C")
LIGHT = HexColor("#8A97A8")
RULE = HexColor("#CBD3DD")
RULE_LIGHT = HexColor("#E1E6EC")
PANEL = HexColor("#F4F7FA")
PANEL_WARM = HexColor("#FAF8F3")
GOLD = HexColor("#C8A45C")
GOLD_DARK = HexColor("#8A6A2C")
GREEN = HexColor("#2B6654")
RED_DARK = HexColor("#8E4139")
TERRA = HexColor("#B05A3C")
TERRA_DARK = HexColor("#8D452C")

W, H = A4
LM = 46
RM = 46
CONTENT_W = W - LM - RM


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


S = {}
S["body"] = ParagraphStyle("body", fontName="NotoSansKR", fontSize=8.35, leading=13.05,
                           textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["abstract"] = ParagraphStyle("abstract", fontName="NotoSansKR", fontSize=8.15, leading=12.7,
                               textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK", spaceAfter=3.4)
S["kw"] = ParagraphStyle("kw", fontName="NotoSansKR", fontSize=7.55, leading=11.3,
                         textColor=NAVY_SOFT, alignment=TA_LEFT, wordWrap="CJK")
S["ref"] = ParagraphStyle("ref", fontName="NotoSansKR", fontSize=6.2, leading=8.4,
                          textColor=INK, alignment=TA_LEFT, wordWrap="CJK", leftIndent=15,
                          firstLineIndent=-15, spaceAfter=1.3)
S["small"] = ParagraphStyle("small", fontName="NotoSansKR", fontSize=7.2, leading=10.7,
                            textColor=SLATE, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=3)
S["caption"] = ParagraphStyle("caption", fontName="NotoSansKR", fontSize=7.2, leading=10.0,
                              textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=4)
S["note"] = ParagraphStyle("note", fontName="NotoSansKR", fontSize=6.4, leading=8.9,
                           textColor=MUTED, wordWrap="CJK", alignment=TA_LEFT, spaceAfter=6, spaceBefore=2.5)
S["figcap"] = ParagraphStyle("figcap", fontName="NotoSansKR", fontSize=7.15, leading=10.0,
                             textColor=INK, wordWrap="CJK", alignment=TA_LEFT, spaceBefore=2.5, spaceAfter=5)
S["h1"] = ParagraphStyle("H1", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h1plain"] = ParagraphStyle("H1plain", fontName="NotoSerifKR-Bold", fontSize=16.0, leading=21.0,
                              textColor=NAVY, wordWrap="CJK", spaceBefore=0, spaceAfter=2, alignment=TA_LEFT)
S["h2"] = ParagraphStyle("H2", fontName="NotoSerifKR-Bold", fontSize=11.6, leading=15.8,
                         textColor=NAVY, wordWrap="CJK", spaceBefore=5.5, spaceAfter=2.1, alignment=TA_LEFT,
                         keepWithNext=1)
S["h3"] = ParagraphStyle("h3", fontName="NotoSansKR-Bold", fontSize=9.45, leading=12.8,
                         textColor=NAVY_SOFT, wordWrap="CJK", spaceBefore=4.0, spaceAfter=1.6, alignment=TA_LEFT,
                         keepWithNext=1)
S["cell"] = ParagraphStyle("cell", fontName="NotoSansKR", fontSize=6.9, leading=9.55,
                           textColor=INK, wordWrap="CJK", alignment=TA_LEFT)
S["cellc"] = ParagraphStyle("cellc", parent=S["cell"], alignment=TA_LEFT)
S["cellr"] = ParagraphStyle("cellr", parent=S["cell"], alignment=TA_RIGHT)
S["cellh"] = ParagraphStyle("cellh", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=white, wordWrap="CJK", alignment=TA_LEFT)
S["cellf"] = ParagraphStyle("cellf", fontName="NotoSansKR-Bold", fontSize=6.9, leading=9.55,
                            textColor=NAVY, wordWrap="CJK", alignment=TA_LEFT)
S["kpi_l"] = ParagraphStyle("kpi_l", fontName="NotoSansKR", fontSize=6.5, leading=9.0,
                            textColor=MUTED, alignment=TA_LEFT)
S["kpi_v"] = ParagraphStyle("kpi_v", fontName="NotoSansKR-Bold", fontSize=9.6, leading=12.6,
                            textColor=NAVY, alignment=TA_LEFT)
S["callout_t"] = ParagraphStyle("callout_t", fontName="NotoSansKR-Bold", fontSize=7.9, leading=10.8,
                                textColor=NAVY, alignment=TA_LEFT, spaceAfter=1.5)
S["callout_b"] = ParagraphStyle("callout_b", fontName="NotoSansKR", fontSize=7.35, leading=11.1,
                                textColor=INK, alignment=TA_JUSTIFY, wordWrap="CJK")


class Rule(Flowable):
    def __init__(self, width, thickness=1.0, color=GOLD, space_before=4, space_after=6, align="left"):
        Flowable.__init__(self)
        self.width = width
        self.thickness = thickness
        self.color = color
        self.sb = space_before
        self.sa = space_after
        self.align = align
        self.height = thickness + space_before + space_after

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(self.color)
        y = self.sa
        if self.align == "left":
            x = 0
        elif self.align == "center":
            x = (CONTENT_W - self.width) / 2.0
        else:
            x = CONTENT_W - self.width
        c.rect(x, y, self.width, self.thickness, fill=1, stroke=0)
        c.restoreState()


def P(text, style="body"):
    return Paragraph(text, S[style])


def h1(num, title, need=330):
    return [CondPageBreak(need),
            Paragraph(f'<font name="NotoSansKR-Bold" size="8" color="#C8A45C">{num}</font>',
                      ParagraphStyle("h1num", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                     textColor=GOLD, spaceAfter=1)),
            Paragraph(title, S["h1"]),
            Rule(64, 2.2, NAVY, 2, 10, "left")]


def h2(text):
    return [CondPageBreak(260), Paragraph(f'<font color="#C8A45C">▍</font> {text}', S["h2"])]


def h3(text):
    return Paragraph(text, S["h3"])


def make_table(data, widths, header=True, first_bold=True, font_size=7.4, leading=10.5,
               aligns=None, zebra=True, header_bg=NAVY, top_pad=1.8, bottom_pad=1.8, pad_lr=3.6):
    rows = []
    for i, row in enumerate(data):
        rr = []
        for j, val in enumerate(row):
            if isinstance(val, Paragraph):
                rr.append(val)
                continue
            if header and i == 0:
                st = S["cellh"]
            elif j == 0 and first_bold:
                st = S["cellf"]
            else:
                st = S["cell"]
            st = ParagraphStyle(st.name + "_x", parent=st, fontSize=font_size, leading=leading)
            rr.append(Paragraph(str(val), st))
        rows.append(rr)
    t = Table(rows, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    cmds = [
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), pad_lr),
        ("RIGHTPADDING", (0, 0), (-1, -1), pad_lr),
        ("TOPPADDING", (0, 0), (-1, -1), top_pad),
        ("BOTTOMPADDING", (0, 0), (-1, -1), bottom_pad),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, HexColor("#DCE2E9")),
        ("LINEABOVE", (0, 0), (-1, 0), 0.9, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.9, NAVY),
        ("BACKGROUND", (0, 0), (-1, 0), header_bg),
        ("TEXTCOLOR", (0, 0), (-1, 0), white),
    ]
    if zebra and len(rows) > 2:
        for r in range(1, len(rows)):
            if r % 2 == 0:
                cmds.append(("BACKGROUND", (0, r), (-1, r), HexColor("#F5F7FA")))
    if header:
        cmds.append(("LINEBELOW", (0, 0), (-1, 0), 0.9, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def table_block(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 8))
    return KeepTogether(items)


def table_split(num, title, table, note=None):
    items = [Spacer(1, 2),
             Paragraph(f'<font color="#1B2A41"><b>표 {num}.</b></font>  {title}', S["caption"]),
             table]
    items.append(Paragraph(note, S["note"]) if note else Spacer(1, 6))
    return items


def figure_block(num, fname, caption, width=None):
    width = width or CONTENT_W
    path = os.path.join(CHART_DIR, fname)
    img = Image(path)
    ratio = img.imageHeight / img.imageWidth
    img.drawWidth = width
    img.drawHeight = width * ratio
    img.hAlign = "CENTER"
    return KeepTogether([
        Spacer(1, 4), img,
        Paragraph(f'<font color="#1B2A41"><b>그림 {num}.</b></font>  {caption} · 파일: <code>figures/{fname}</code>', S["figcap"]),
    ])


def callout(title, text, accent=GOLD, bg=HexColor("#F4F7FA")):
    inner = [[Paragraph(esc(title), S["callout_t"])], [Paragraph(text, S["callout_b"])]]
    t = Table(inner, colWidths=[CONTENT_W - 14], hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("LINEBEFORE", (0, 0), (0, -1), 3.0, accent),
        ("LEFTPADDING", (0, 0), (-1, -1), 11),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, 0), 7),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 8),
    ]))
    return KeepTogether([Spacer(1, 2), t, Spacer(1, 7)])


def kpi_strip(items):
    cells = []
    for label, value in items:
        cells.append([Paragraph(esc(label), S["kpi_l"]), Paragraph(value, S["kpi_v"])])
    inner = [[c[0] for c in cells], [c[1] for c in cells]]
    n = len(items)
    t = Table(inner, colWidths=[CONTENT_W / n] * n, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PANEL),
        ("LINEABOVE", (0, 0), (-1, 0), 1.4, NAVY),
        ("LINEBELOW", (0, -1), (-1, -1), 0.4, RULE),
        ("LINEAFTER", (0, 0), (-2, -1), 0.4, RULE_LIGHT),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 0),
        ("TOPPADDING", (0, 1), (-1, 1), 1),
        ("BOTTOMPADDING", (0, 1), (-1, 1), 7),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    return KeepTogether([t, Spacer(1, 8)])


TITLE_KO = "Claude Conjecture #145 독립 감사 — PPR-like × class III cyclase 융합 단백질"
SUBTITLE_KO = "2W01 Cya2 fold 유사성(템플릿 순환 없음) · PPR 코드 쌍 · AF3 2작업 10모델 자기반증 (설계 RNA11 vs 셔플 RNA11 × ATP × 2 Mg2+)"


def draw_cover(c, doc):
    c.saveState()
    c.setFillColor(HexColor("#FBFAF7"))
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(NAVY)
    c.rect(0, H - 10, W, 12, fill=1, stroke=0)
    c.rect(0, 0, 7, H, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 9)
    c.drawString(LM + 4, H - 70, "RESEARCH PAPER · PREPRINT", charSpace=2.2)
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 7.8)
    c.drawRightString(W - LM, H - 70, f"데이터 기준일 {DATADATE} (KST)  |  버전 {VERSION}")
    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, H - 84, W - LM, H - 84)

    c.setFillColor(NAVY)
    c.roundRect(LM + 4, H - 126, 500, 22, 2, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("NotoSansKR-Bold", 6.9)
    c.drawCentredString(LM + 4 + 250, H - 119.5,
                        "CLAUDE CONJECTURE #145  ·  PPR-LIKE × CYCLASE FUSION  ·  AF3 2 JOBS / 10 MODELS  ·  RNA11 DESIGNED vs SHUFFLE")

    c.setFillColor(NAVY)
    c.setFont("NotoSerifKR-Black", 22.8)
    c.drawString(LM + 2, H - 190, "Claude Conjecture #145")
    c.setFont("NotoSerifKR-Black", 20.4)
    c.drawString(LM + 2, H - 228, "독립 컴퓨테이션 감사 — PPR-like 반복 ×")
    c.drawString(LM + 2, H - 262, "class III cyclase 융합 단백질의 RNA 코드")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, H - 286,
                 "A0A7G9Z1B8(752 aa, 11 repeat) × RNA11 5′-UCUUAAAAAUC-3′ vs 셔플 5′-AAUAUCUAACU-3′ × ATP × 2 Mg2+ · seed 145002 / 145003")
    c.setFillColor(TERRA_DARK)
    c.setFont("NotoSansKR-Medium", 7.2)
    c.drawString(LM + 4, H - 303,
                 "— “설계 RNA 인터페이스는 5/5 모델에서 우세(ipTM 0.90–0.92 vs 0.82–0.87) — 그러나 셔플도 같은 홈에 붙고, 설계 RNA는 코드 레지스터에서 한 repeat 어긋난다”")
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM + 4, H - 320,
                 "AF3 체인: A=단백질 · B=ATP · C=Mg1 · D=Mg2 · E=RNA (mmCIF·토큰 수 검증) · useStructureTemplate=true · PPR 코드 22/22 · 2W01 TM 0.759/0.776")
    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 338, 54, 2.4, fill=1, stroke=0)

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 360, "핵심 수치 — Phase 1 fold + Phase 2 AF3 10모델", charSpace=0.6)

    px, py, pw, ph = LM + 4, H - 508, W - 2 * LM - 8, 118
    c.setFillColor(white)
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.7)
    c.roundRect(px, py, pw, ph, 3, fill=1, stroke=1)
    stats = [
        ("2W01 TM 0.759 / 0.776", "템플릿 순환 없음", "A0A7W1BZL2 10–215 · 184열 · RMSD 2.64 Å\nAFDB 템플릿 전부 PPR · PF00211 무신호", GREEN),
        ("A–RNA ipTM 0.90–0.92", "5/5 모델 우세", "셔플 0.82–0.87 · PAE 1.05–1.12 vs 1.75–2.91 Å\nRNA pLDDT 79.2–82.4 vs 71.2–77.2", GOLD_DARK),
        ("레지스터 k = +1", "3.39–4.33 Å", "설계 레지스터 k=0은 5.97–7.79 Å\n코드 잔기 염기 H-bond 2–6개/모델", TERRA),
        ("ATP–Mg 1.57–3.43 Å", "D28·D74 배위", "RNA–ATP 30.8–34.4 Å · 전체 ipTM 최고 셔플 0.79\nRNA–단백질 sub-2 Å 접촉 · has_clash 0.0", NAVY),
    ]
    colw = pw / 4.0
    for i, (nm, val, sub, col) in enumerate(stats):
        cx = px + colw * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, py + 12, cx, py + ph - 12)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 6.5)
        c.drawString(cx + 7, py + ph - 20, nm)
        c.setFillColor(NAVY)
        c.setFont("NotoSerifKR-Bold", 15.0 if len(val) < 12 else 11.6)
        c.drawString(cx + 6, py + ph - 50, val)
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR", 5.2)
        for k, line in enumerate(sub.split("\n")):
            c.drawString(cx + 7, py + ph - 68 - k * 9, line)
        c.setFillColor(col)
        c.rect(cx + 7, py + 14, 28, 1.8, fill=1, stroke=0)

    c.setFillColor(GOLD)
    c.rect(LM + 4, H - 578, 2.2, 42, fill=1, stroke=0)
    c.setFillColor(HexColor("#33465C"))
    c.setFont("NotoSerifKR-Regular", 7.7)
    c.drawString(LM + 18, H - 550,
                 "“설계 RNA는 셔플보다 RNA 인터페이스 신뢰도가 5/5 모델에서 일관되게 높지만(pair ipTM +0.03~+0.10),")
    c.drawString(LM + 18, H - 565, "셔플도 같은 PPR 볼록면에 0.82–0.87로 붙고, 염기–코드 H-bond는 적고, 레지스터는 k=+1이다.”  — Ⅲ장")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR", 6.6)
    c.drawString(LM + 18, H - 580, "본 논문 Ⅲ장 결과 요지")

    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Bold", 8.0)
    c.drawString(LM + 4, H - 604, "가설 판정 한눈에", charSpace=0.6)
    vx, vy, vw, vh = LM + 4, H - 668, W - 2 * LM - 8, 54
    c.setFillColor(PANEL)
    c.setStrokeColor(RULE_LIGHT)
    c.roundRect(vx, vy, vw, vh, 2, fill=1, stroke=1)
    verdicts = [
        ("cyclase fold", "TM 0.759 / 0.776", "템플릿 순환 없음 · PF00211 무신호", GREEN),
        ("PPR 코드", "22/22 N/D/S/T", "설계 RNA 5′-UCUUAAAAAUC-3′", GOLD_DARK),
        ("RNA 인터페이스", "5/5 우세, 작은 폭", "셔플 0.82–0.87 · k=+1 · 미입증", TERRA),
        ("in vitro 결합·활성", "미검증", "AF3 ≠ 결합·촉매 증명 · 5모델=1 seed", RED_DARK),
    ]
    vw4 = vw / 4.0
    for i, (h, deg, verdict, col) in enumerate(verdicts):
        cx = vx + vw4 * i
        if i > 0:
            c.setStrokeColor(RULE_LIGHT)
            c.line(cx, vy + 8, cx, vy + vh - 8)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 7.2)
        c.drawString(cx + 8, vy + vh - 14, h)
        c.setFillColor(NAVY)
        c.setFont("NotoSansKR-Medium", 6.6)
        c.drawString(cx + 8, vy + vh - 27, deg)
        c.setFillColor(col)
        c.setFont("NotoSansKR-Bold", 5.8)
        c.drawString(cx + 8, vy + 9, verdict)

    c.setStrokeColor(RULE)
    c.setLineWidth(0.7)
    c.line(LM + 4, 172, W - LM, 172)
    meta = [
        ("데이터 기준일", "2026-12-27 (KST)", LM + 4),
        ("작성일", "2026-12-27", LM + 118),
        ("업데이트", UPDATE_TS, LM + 192),
        ("버전", VERSION, LM + 380),
        ("작성", "길보다 (@gilboda1), Ph.D.", LM + 426),
    ]
    for lab, val, x in meta:
        c.setFillColor(MUTED)
        c.setFont("NotoSansKR-Bold", 6.4)
        c.drawString(x, 152, lab)
        c.setFillColor(GOLD_DARK if lab == "업데이트" else NAVY)
        c.setFont("NotoSansKR-Bold" if lab == "업데이트" else "NotoSansKR-Medium", 7.0 if lab != "작성" else 6.4)
        c.drawString(x, 135, val)
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR-Bold", 6.6)
    c.drawString(LM + 4, 106, "문서 성격 · 자원 유형")
    c.setFillColor(NAVY)
    c.setFont("NotoSansKR-Medium", 7.3)
    c.drawString(LM + 4, 89, "로컬 프리프린트 패키지(Preprint, 미투고 · DOI pending) — 컴퓨테이션 · 동료심사 전 · 습식 실험 없음 · 작성: 길보다(@gilboda1), Ph.D.")
    c.setFillColor(GOLD_DARK)
    c.setFont("NotoSansKR-Bold", 6.1)
    c.drawString(LM + 4, 72,
                 f"업데이트: {UPDATE_TS}  ·  버전 {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  선행 감사 0팀(검색된 공개 인덱스 범위) · local build pending release")
    c.setStrokeColor(RULE_LIGHT)
    c.line(LM + 4, 56, W - LM, 56)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM + 4, 40,
                 "모든 수치는 scripts/01_analyze_af3_10models.py로 원시 AF3 출력에서 재계산 · AF3 출력은 Output Terms 적용 (좌표 재배포 없음)")
    c.drawRightString(W - LM, 40, "2026 © 길보다")
    c.restoreState()


def _header_footer(c, doc):
    if doc.page == 1:
        return
    c.saveState()
    c.setFillColor(MUTED)
    c.setFont("NotoSansKR", 6.7)
    c.drawString(LM, H - 46, "Claude Conjecture #145 독립 감사 — PPR-like × class III cyclase 융합 · AF3 2작업 10모델 · RNA11 설계 vs 셔플")
    c.drawRightString(W - RM, H - 46, f"PREPRINT · 업데이트 {UPDATE_TS}")
    c.setStrokeColor(RULE_LIGHT)
    c.setLineWidth(0.6)
    c.line(LM, H - 54, W - RM, H - 54)
    c.line(LM, 46, W - RM, 46)
    c.setFillColor(LIGHT)
    c.setFont("NotoSansKR", 6.0)
    c.drawString(LM, 33,
                 f"업데이트: {UPDATE_TS}  ·  {VERSION}  ·  ORCID 0009-0007-7658-6561  ·  로컬 패키지(미투고 · DOI pending)  ·  AF3 Terms 적용  ·  의료 조언 아님")
    c.setFillColor(SLATE)
    c.setFont("NotoSansKR-Bold", 7.7)
    c.drawRightString(W - RM, 32.5, f"{doc.page:02d}")
    c.restoreState()


class PaperDoc(BaseDocTemplate):
    def __init__(self, filename, **kw):
        BaseDocTemplate.__init__(self, filename, pagesize=A4,
                                 leftMargin=LM, rightMargin=RM, topMargin=68, bottomMargin=62,
                                 title=TITLE_KO,
                                 author="길보다 (@gilboda1), Ph.D.",
                                 subject="Claude Conjecture #145 독립 감사 — PPR-like × class III cyclase 융합, 2W01 Cya2 fold, PPR 코드, AF3 2작업 10모델",
                                 keywords="Claude Conjecture 145; PPR-like repeats; class III cyclase; 2W01 Cya2; PPR code; AlphaFold 3; AlphaFold Server; RNA recognition; TM-align",
                                 creator="길보다 (@gilboda1), Ph.D.")
        frame_cover = Frame(LM, 56, CONTENT_W, H - 112, id="cover", leftPadding=0, rightPadding=0,
                            topPadding=0, bottomPadding=0)
        frame_body = Frame(LM, 56, CONTENT_W, H - 56 - 56, id="body", leftPadding=0, rightPadding=0,
                           topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[frame_cover], onPage=draw_cover),
            PageTemplate(id="body", frames=[frame_body], onPage=_header_footer),
        ])


# ------------------------------------------------------------------ content
def build_story():
    st = []
    st.append(NextPageTemplate("body"))
    st.append(Spacer(1, 1))
    st.append(PageBreak())

    # ================= abstract + doc info =================
    st.append(Paragraph('<font name="NotoSansKR-Bold" size="8" color="#8C6A2C">ABSTRACT · 초록</font>',
                        ParagraphStyle("ab_label", fontName="NotoSansKR-Bold", fontSize=8.5, leading=11,
                                       textColor=GOLD_DARK, spaceAfter=2)))
    st.append(Paragraph("초록", S["h1plain"]))
    st.append(Rule(64, 2.2, NAVY, 2, 9, "left"))
    st.append(P(
        "<b>배경.</b> Claude Conjecture #145(버전 3, 2026-12-17; <code>conjectures.claude.com/genome-gazing/145</code>; "
        "<code>content_sha256 188f4d70…76ad9</code>; status conjecture/Open)는 «펜타트리코펩타이드 유사 반복(PPR-like repeat)이 일부 세균·고세균에서 RNA 인식을 cyclic nucleotide 신호에 연결할 수 있다»고 묻는다[1]. "
        "원문은 1.94×10<super>9</super> 메타게놈 단백질 클러스터에서 N-말단 cyclase-like 도메인 가족 105 대표(72/105가 PPR-like repeat와 융합), class III cyclase fold(2W01 Cya2에 TM 0.76), 전이상태 안정화 Asn 자리의 Arg 치환(102/105), "
        "PPR 코드 잔기 N/D/S/T, 27-repeat 메타게놈 배열을 보고한다. 이 감사는 공개 기록과 AlphaFold 3(AF3, AlphaFold Server)로 검증 가능한 부분만 다룬다.", "abstract"))
    st.append(P(
        "<b>방법.</b> <i>Phase 1(공개 기록 재검증):</i> UniProt/UniParc 상태, Pfam HMM(PF13041·PF13812·PF12854·PF01535·PF00211·PF18967), AFDB pLDDT·템플릿 기록, TM-align, 2W01 Cya2 구조 정렬 기반 촉매 6자리 매핑, "
        "4M59(PPR10–RNA) 접촉으로 보정한 PF13041 코드 열 기반 PPR 코드 판독, Cryosericum 유전자좌. "
        "<i>Phase 2(AF3):</i> <b>2작업 × 5모델 = 10모델</b>(seed 145002, 145003; <code>useStructureTemplate: true</code>): 융합 단백질 A0A7G9Z1B8(752 aa)에 "
        "<b>코드 예측 11-nt RNA</b> <code>5′-UCUUAAAAAUC-3′</code>(설계) 또는 <b>조성 동일 셔플</b> <code>5′-AAUAUCUAACU-3′</code>(음성 대조), 각각 ATP + 2 Mg<super>2+</super>와 함께. "
        "모든 지표는 원시 AF3 출력에서 Python으로 재계산했다. <b>체인 귀속은 출력 mmCIF <code>label_asym_id</code>와 토큰 수로 확인: A=단백질, B=ATP, C=Mg1, D=Mg2, E=RNA</b> — 입력 JSON 순서(단백질→RNA→ATP→Mg×2)와 다르다.", "abstract"))
    st.append(P(
        "<b>결과.</b> (1) <b>Phase 1은 원문의 구조 핵심을 재현하고 네 가지 새 관찰을 더한다.</b> "
        "원문이 인용한 UniProt 5개 중 3개(A0A7W1BZL2·A0A7G9Z1B8·A0A8B3S473)가 <b>UniProtKB에서 DELETED</b>(UniParc UPI0017A2F2CB·UPI0000441622·UPI0010B5412D로 복구). "
        "cyclase-like N-말단 도메인은 class III cyclase fold — A0A7W1BZL2 10–215(평균 pLDDT <b>86.14</b>) vs 2W01 Cya2 <b>TM 0.759/0.776</b>(184 정렬열, RMSD 2.64 Å), 1WC1 0.724, 1CUL C1/C2 0.718/0.704, 7R65 0.667, 3IGN GGDEF 0.489, 6KBD Cas10 0.499 — 이며, "
        "<b>AFDB 템플릿은 전부 PPR</b>(4M59·4M57·6ZM6·6XYW·6SGA·6VFK)이라 cyclase 템플릿은 없다 → 2W01 일치는 템플릿 순환이 아니다. "
        "Pfam <b>PF00211(Guanylate_cyc)은 5개 모두 무신호</b>(최고 2.33 bits, E 0.036 vs 2W01 88.9 bits) → fold 수준 유사성. "
        "촉매 6자리 대응 4개 중 3개가 D/D·K…D·<b>Asn569 자리의 Arg</b>·R573·K608을 갖고, Cryosericum A0A398DD84는 I140·H70·Y134·E185다. "
        "PPR 코드 쌍은 N/D/S/T <b>22/22</b>(A0A7G9Z1B8)·<b>22/22</b>(UPI001F2585DF)·<b>8/8</b>(A0A7W1BZL2)·<b>6/6</b>(A0A8B3S473)·<b>15/18</b>(Cryosericum, 비정규 2쌍). "
        "Cryosericum 융합은 PycTM(PF18967, 171 aa)과 11 nt 간격이고, RefSeq은 723 aa·GenBank/UniProt은 818 aa로 주석이 다르다. "
        "(2) <b>AF3 10모델.</b> <b>설계 RNA는 RNA 인터페이스에서 5/5 모델 일관되게 우세</b>하다: A–RNA chain-pair ipTM <b>0.90–0.92 vs 0.82–0.87</b>(셔플), "
        "RNA→A PAE 최소 <b>1.05–1.12 vs 1.75–2.91 Å</b>, RNA 체인 pLDDT <b>79.2–82.4 vs 71.2–77.2</b>. "
        "<b>그러나 전체 ipTM은 분리되지 않는다</b>(설계 0.75–0.78; 셔플 0.71–0.79 — 셔플 m0 <b>0.79</b>가 10모델 중 최고), <b>둘 다 같은 PPR 볼록면</b>(잔기 ~259–615, repeat 1–11)에 붙고, "
        "염기 접촉은 pos1′+2 소수성 잔기(F/V) 스태킹이 지배하며(두 작업 모두 11개 중 10–11개), 코드 잔기와의 염기 H-bond는 적고(설계 2–6개/모델, 셔플 2–9개), "
        "설계 RNA는 <b>설계된 코드 레지스터가 아니다</b>: 가장 가까운 코드 쌍이 repeat i+1 것(오프셋 k=+1, 평균 최소거리 <b>3.39–4.33 Å</b>), 설계 레지스터 k=0은 <b>5.97–7.79 Å</b>. "
        "ATP/Mg 자리는 10모델 모두에서 cyclase 촉매 자리에 온전하다(ATP–Mg1 <b>1.91–3.43 Å</b>, ATP–Mg2 <b>1.57–2.42 Å</b>, Mg1–Mg2 1.80–3.38 Å; D28·D74가 두 Mg 배위 1.50–2.50 Å) 그리고 RNA 자리와 <b>30.8–34.4 Å</b> 떨어져 있다. "
        "RNA–단백질 계면에는 sub-2 Å 원자 접촉이 있다(설계 최소 0.56–2.07 Å; 셔플 0.47–1.64 Å, 셔플 m0에 39쌍) — AF3는 10모델 모두 <code>has_clash = 0.0</code>.", "abstract"))
    st.append(P(
        "<b>결론.</b> AF3 단독으로는 이 융합 단백질의 <b>PPR 코드 서열 특이성</b>을 지지하지 못한다: 셔플도 같은 홈에 높은 신뢰도(pair ipTM 0.82–0.87)로 붙고, 설계 RNA는 설계 코드 레지스터에서 한 repeat 어긋나며, 코드 잔기 염기 접촉은 적고 레지스터를 따르지 않는다. "
        "다만 설계 RNA는 작지만 반복 가능한 인터페이스 신뢰도 이득(5/5: pair ipTM +0.03~+0.10, PAE −0.6~−1.9 Å, pLDDT +5~+11)을 받는다 — 코드 양립 인식과 부합하나 증명하지는 않는 약한 신호다. "
        "<b>템플릿 순환 없는 2W01 Cya2 fold 유사성(TM 0.76)과 온전한 ATP/Mg 촉매 자리는 이 난제의 견고한 구조 관찰로 남는다.</b> "
        "in vitro RNA 결합과 cyclase 활성은 미검증; 작업당 5모델은 한 seed로 독립 반복이 아니다; 11-nt U/A-rich ssRNA 1종과 셔플 1종만 시험했다.", "abstract"))
    st.append(Spacer(1, 2))
    st.append(P("<b>키워드:</b> Claude Conjecture #145 · PPR-like repeat · class III cyclase · 2W01 Cya2 · PPR 코드 · AlphaFold 3 · AlphaFold Server · RNA 인식 · 템플릿 순환 · TM-align · 구조 감사", "kw"))
    st.append(Spacer(1, 8))

    docinfo = [
        ["항목", "값"],
        ["제목", "Claude Conjecture #145 독립 컴퓨테이션 감사 — PPR-like × class III cyclase 융합 단백질: 템플릿 순환 없는 2W01 Cya2 fold 유사성, PPR 코드 쌍, AF3 2작업 10모델 자기반증"],
        ["저자 · ORCID", "길보다 (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561"],
        ["버전 · 자원 유형", f"{VERSION} · <b>프리프린트(Preprint)</b> — 컴퓨테이션 기반, 동료심사 전, 습식 실험 없음"],
        ["상태", "로컬 preprint 패키지 — local build pending release / DOI pending · 공개 GitHub push·Zenodo·브라우저·메일 없음"],
        ["<b>업데이트</b>", f"<b>업데이트: {UPDATE_TS}</b>"],
        ["데이터 기준일", "2026-12-27 (KST): 공개 API 스냅샷(UniProt/UniParc, InterPro, Pfam HMM, AFDB v6, RCSB PDB, NCBI) + AF3 2작업(10모델)"],
        ["AF3 입력", "실행 2건: A0A7G9Z1B8(752 aa)+RNA <code>UCUUAAAAAUC</code>+ATP+2 Mg<super>2+</super> (seed 145002) · A0A7G9Z1B8+RNA <code>AAUAUCUAACU</code>+ATP+2 Mg<super>2+</super> (seed 145003) — 각 5모델·<code>useStructureTemplate: true</code> · 단량체 입력은 준비만 하고 미제출"],
        ["AF3 체인 귀속", "<b>A = 단백질(752 aa) · B = ATP(31 heavy atoms = 31 tokens) · C = Mg1 · D = Mg2 · E = RNA(11 nt = 11 tokens)</b> — 출력 mmCIF <code>label_asym_id</code>와 full-data 토큰 수로 검증"],
        ["라이선스", "코드 MIT · 문서·표·그림 CC BY 4.0 · AF3 파생 데이터는 AlphaFold Server Output Terms of Use"],
        ["정직성 고지", "검색된 공개 인덱스(Zenodo·GitHub·Europe PMC·PostPrint·캐시 웹, 2026-12-27)에서 #145 선행 감사 0팀 — 우선권 주장 아님(X 미검색). 메타게놈 통계(105 대표·96 %·P=0.0007·dN/dS·27-repeat 배열) [미확인]. in vitro 결합·cyclase 활성 미검증. <b>체인 라벨 오류 정정 후 ‘셔플 역전’ 서술 삭제.</b>"],
    ]
    st.append(table_block(1, "문서 정보", make_table(docinfo, [82, 421], font_size=6.8, leading=9.0)))

    verhist = [
        ["버전", "작성일 · 업데이트", "내용"],
        ["<b>v1.0.0</b>", f"2026-12-27<br/><b>업데이트: {UPDATE_TS}</b>",
         "초판(로컬 전용 패키지, <code>publish/ppr145-cyclase-audit/</code>; 미투고 · DOI pending). "
         "Phase 1 재검증(2W01 TM 0.759/0.776, 템플릿 전부 PPR, PF00211 무신호, PPR 코드 22/22·22/22·8/8·6/6·15/18, UniProt 3/5 DELETED, Cryosericum 유전자좌), "
         "AF3 2작업·10모델 원시 출력 전수 재계산 — <b>체인 귀속을 mmCIF에서 재확인(A=단백질, B=ATP, C=Mg1, D=Mg2, E=RNA)</b>하고 초기 파싱의 체인 라벨 혼동을 정정: ‘셔플이 RNA pair ipTM에서 역전’ 서술은 삭제, "
         "실제 결론(설계 RNA 인터페이스 5/5 우세·작은 폭; 셔플도 같은 홈; 레지스터 k=+1; 코드 H-bond 적음)으로 수정. 그림 1–4(300 dpi PNG+PDF), 10모델 전체 표(표 A1), 주장별 판정(표 B1)."],
        ["—", f"<b>{UPDATE_TS}</b>",
         "문서 최종 업데이트 시각 — 표지·문서정보표(표 1)·모든 페이지 머리글/꼬리글·본 버전 이력에 동일 기재. ORCID 0009-0007-7658-6561; AF3 2작업(10모델) 실행 명시."],
    ]
    st.append(table_block(2, "버전 이력", make_table(verhist, [40, 102, 361], font_size=6.8, leading=9.0)))

    # ================= Ⅰ. 서론 =================
    st.extend(h1("Ⅰ", "서론"))
    st.extend(h2("1.1 난제 #145가 주장하는 것"))
    st.append(P(
        "Claude Conjecture #145(Anthropic, 버전 3, 2026-12-17; <code>conjectures.claude.com/genome-gazing/145</code>; status conjecture/Open; <code>content_sha256 188f4d70…76ad9</code>)의 제목은 "
        "«펜타트리코펩타이드 유사 반복이 일부 세균·고세균에서 RNA 인식을 cyclic nucleotide 신호에 연결할 수 있다»이다[1]. 원문은 다음을 주장한다.", "body"))
    t_claims = [
        ["#", "난제 #145 주장", "원문이 댄 근거"],
        ["C1", "1.94×10<super>9</super> 메타게놈 단백질 클러스터에서 N-말단 cyclase-like 도메인 가족 <b>105 대표</b>; <b>72/105</b>가 PPR-like repeat와 융합(다른 방법 67).", "메타게놈 클러스터 · Pfam-A 38.2 프로파일"],
        ["C2", "PPR 코드: repeat당 염기 1개, 코드 잔기(position 6·1′)는 Asn/Asp/Ser/Thr.", "Barkan 2012"],
        ["C3", "배열의 가변 코드 위치 28개 중 <b>27(96 %)</b>이 N/D/S/T(TPR 대조 ~46 %); 융합만 20/22(P=0.0007); 선택 분석.", "근접 repeat 비교"],
        ["C4", "cyclase-like 도메인은 <b>class III cyclase fold</b>: A0A7W1BZL2 모델(10–215, 평균 pLDDT 86)이 2W01 Cya2와 <b>TM 0.76</b>(모델 정규화)·0.78(참조 정규화); class III cyclase 14 chain 0.67–0.76 vs GGDEF·Cas10 0.52.", "TM-score · DALI · AlphaFold DB · PDB 2W01"],
        ["C5", "<b>Arg이 전이상태 안정화 Asn을 대체</b> — 102/105 대표(정상 cyclase 256개 중 1개); 6개 촉매 자리 동일 조합 81/105.", "구조 정렬 판독"],
        ["C6", "자동 주석(InterPro·Gene3D)이 <b>고세균 2종</b>에서 cyclase 도메인 + PPR을 인식.", "InterPro · Gene3D"],
        ["C7", "메타게놈 최장 배열(27 repeat)의 예측 표적이 phage 50,697·RNA phage 2,042 게놈에서 chance 수준(최선 4 mismatch).", "INPHARED 등"],
        ["C8", "유전자 이웃: Cryosericum 등에서 융합 옆에 <b>PycTM(PF18967)</b>; 융합 61 loci 중 12(20 %)가 5 kb 내 방어 유전자(무작위 8 %/12 %).", "게놈 contig 스캔"],
        ["한계", "원문 스스로: RNA 결합 미검증, 코드 제한이 구조 제약/공통조상 탓일 수 있음, Aquicultorales 6종은 금속결합 Asp 결손.", "원문 스스로"],
    ]
    st.append(table_block(3, "난제 #145의 핵심 주장(원문 요약)", make_table(t_claims, [26, 300, 177], font_size=6.5, leading=8.8)))

    st.extend(h2("1.2 이 감사의 범위와 선행 감사 원장(Novelty ledger)"))
    st.append(P(
        "이 패키지는 공개 기록과 AlphaFold Server로 계산 가능한 질문만 다룬다: (i) 원문의 공개 수치(2W01 fold, 템플릿 순환, 촉매 자리, PPR 코드, 유전자좌)가 재현되는가? "
        "(ii) 코드 예측 11-nt RNA가 repeat 배열에 <b>코드 양립 레지스터</b>로 결합하고 ATP/Mg이 cyclase 촉매 자리에 앉는가 — 조성 일치 셔플 RNA 음성 대조에 비추어? "
        "메타게놈 통계(105 대표·96 %·dN/dS·27-repeat 배열)는 재현하지 않으며, in vitro 결합·cyclase 활성은 시험하지 않는다.", "body"))
    st.append(P(
        "<b>선행 감사 원장(2026-12-27 15:00 KST, 열거한 공개 인덱스 범위).</b> Zenodo «Claude Conjectures» 36건 라이브 전수(‘145’ 문자열은 무관한 DeHoLTZ 수학 계산서에만), GitHub repo 검색 5종 0, "
        "Europe PMC «Claude Conjectures» 1건(리뷰 논문, 감사 아님)·주제어 검색 0, PostPrint 0, 허브 캐시 0. 일반 웹은 LessWrong(12-22) 글의 표에 #145가 «RNA를 repeat 코드로 읽는 단백질» 예시로 한 번 언급될 뿐 감사가 아니다. "
        "X/Bluesky는 미검색이다. <b>결론: 검색된 공개 인덱스 범위에서 선행 감사 0팀 — 우선권 주장이 아니다.</b>", "body"))
    t_prior = [
        ["소스", "검색(2026-12-27)", "#145 관련 발견", "판정"],
        ["<b>Zenodo</b>", "«Claude Conjectures» 36건 라이브 전수 + 주제어", "“145”는 무관 기록 DeHoLTZ(v22.3 수학)에만 등장; #145 감사 0", "<b>0팀</b>"],
        ["<b>GitHub</b>", "claude conjecture 145 · conjecture-145 · claude-conjectures ppr · ppr cyclase conjecture · conjecture 145 cyclase", "conjecture-145 4건은 전부 Lean4Human 수학; 관련 repo 0", "<b>0팀</b>"],
        ["<b>Europe PMC</b>", "«Claude Conjectures» 1(리뷰: 270 Conjectures → 암 유전학 8문), 주제어 5종(PPR+cyclase 등)", "PPR–cyclase 융합 논문·감사 0", "<b>0팀</b>"],
        ["<b>PostPrint</b>", "«Claude Conjecture» 145 OR «PPR-like» cyclase", "Liu claim–evidence 감사(18일, 메타)·Sohail triage(23일, 감사 아님)·#292 ERFAD 감사·Pei&Grishin 2001 GGDEF만", "0팀"],
        ["<b>허브 캐시</b>", "EvoMeter 124·Pinho 100·Hubbs 46 외 12개 repo/Zenodo", "0", "0팀"],
        ["<b>일반 웹</b>", "«AI agents come for biology?» (djbinder, 12-22)", "표의 \"Proteins that read RNA with a repeat code: … 145\"에 #145를 예시로만 언급", "감사 아님"],
        ["<b>X/Bluesky</b>", "미검색", "—", "<b>[미확인]</b>"],
    ]
    st.append(table_block(4, "선행 감사 원장 — 검색된 공개 인덱스 범위에서 0팀(우선권 주장 아님)", make_table(t_prior, [54, 132, 240, 77], font_size=6.3, leading=8.5)))

    # ================= Ⅱ. 방법 =================
    st.extend(h1("Ⅱ", "방법"))
    st.extend(h2("2.1 Phase 1 — 공개 기록 재검증"))
    st.append(P(
        "모든 입력은 2026-12-27(KST) 공개 API 스냅샷이다(Phase 1 감사 문서 <code>research/ppr-cyclase-145/phase1-audit-2026-12-27.md</code>): UniProt/UniParc JSON, InterPro 사전계산, Pfam HMM(PF13041 PPR_2 30.0; PF13812 25.0; PF12854 23.8; PF01535 25.0; PF00211 Guanylate_cyc 21.9; PF18967 PycTM 27.2), "
        "AlphaFold DB mmCIF v6(AF-A0A7W1BZL2, A0A7G9Z1B8, A0A8B3S473, A0A398DD84), PDB 2W01 및 대조 구조(1WC1, 1CUL, 7R65, 3IGN, 6KBD, 9ARD, 4M59), NCBI GenBank(<code>QXIW01000036.1</code>/<code>NZ_QXIW01000036.1</code>, <code>MT631560.1</code>). "
        "도구: <code>pyhmmer</code>(HMM), <code>tmtools</code>(TM-align, Cα), <code>Biopython</code>. 스크립트는 <code>scripts/phase1/</code>.", "body"))
    st.append(P(
        "<b>정의.</b> pLDDT = AFDB mmCIF v6 CA B-factor. TM-score는 후보 길이 정규화·참조 길이 정규화를 함께 보고(2W01 참조 정규화 0.776). "
        "촉매 자리는 2W01 Cya2 활성 자리(Childers & Garcin 2018: D448, R450, E488, D492, G562, N569, R573, K608)를 TM-align 구조 정렬로 후보에 1:1 매핑. "
        "<b>PPR 코드 쌍</b>은 4M59(PPR10–psaJ RNA)에서 염기 원자와 4.0 Å 이내 접촉 잔기에 대응하는 PF13041 HMM 두 열(state 7, state 37)로 position 6·1′을 정의해 판독(state37 열 −27 잔기; 4M59는 indel로 30). "
        "표준 판독: ND→U, NN→C/U, SN→A, TN→A. <b>AFDB 템플릿 검사</b>는 각 mmCIF의 <code>_ma_template_ref_db_details</code> 루프(모델당 4개)를 읽었다.", "body"))

    st.extend(h2("2.2 Phase 2 — AlphaFold Server 작업 2종(각 5모델)과 체인 귀속 검증"))
    st.append(P(
        "모든 작업은 <code>alphafoldserver</code> dialect v3, <code>useStructureTemplate: true</code>, seed 1개, <b>작업당 모델 5개</b>로 실행했다. "
        "제출된 <code>*_job_request.json</code>과 <code>inputs/af3_*.json</code>의 이름·seed·사슬 서열·길이·리간드·이온 수가 2/2 일치함을 스크립트가 확인했다(<code>results/verified_numbers.json → input_checks</code>). "
        "Phase 1에서 준비한 3번째 입력(<code>af3_145_A0A7G9Z1B8_monomer.json</code>, 752 aa 단독)은 <b>제출하지 않았다</b> — 이 감사는 복합체 2작업만 실행했다.", "body"))
    t_runs = [
        ["키", "AF3 작업 이름", "사슬 구성(토큰 796)", "seed", "역할"],
        ["<b>pred</b>", "<code>AF3_145_A0A7G9Z1B8_<br/>RNA11_predATP2MG</code>", "A0A7G9Z1B8 752 aa + <b>RNA 5′-UCUUAAAAAUC-3′</b>(코드 예측, 11 nt) + ATP(CCD_ATP) 1 + Mg<super>2+</super> 2", "145002", "<b>본실험</b>"],
        ["<b>shuf</b>", "<code>AF3_145_A0A7G9Z1B8_<br/>RNA11_shufATP2MG</code>", "A0A7G9Z1B8 752 aa + <b>셔플 RNA 5′-AAUAUCUAACU-3′</b>(조성 동일 A5·C2·U4, 11 nt) + ATP 1 + Mg<super>2+</super> 2", "145003", "<b>조성 일치 음성 대조</b>"],
    ]
    st.append(table_block(5, "AF3 작업 2종(각 5모델, 총 10모델) — 단량체 작업은 제출하지 않음", make_table(t_runs, [32, 112, 246, 34, 79], font_size=6.4, leading=8.6)))
    st.append(P(
        "<b>체인 귀속 — 가정하지 않고 검증.</b> AF3 출력의 체인 라벨은 입력 JSON 순서(단백질 → RNA → 리간드 → 이온)와 다르게 "
        "<b>A = 단백질, B = ATP, C = Mg1, D = Mg2, E = RNA</b>로 배정됐다. 출력 mmCIF <code>label_asym_id</code>에서 B는 31개 ATP 중원자, C·D는 MG 1개, E는 제출된 서열과 같은 11개 RNA 잔기(231 원자)이고, "
        "full-data 토큰 수(A 752, B 31[res 1], C 1, D 1, E 11[res 1–11])가 이를 뒷받침한다. "
        "<b>이 보고서의 모든 <code>chain_pair_iptm</code>·<code>chain_pair_pae_min</code> 값은 검증된 이 체인 ID로 표기했다.</b> AF3 요약 신뢰도 행렬은 [A,B,C,D,E] 순서로 색인되며, B는 RNA가 아니라 31-원자 ATP 리간드다 — 입력 순서를 따라 B를 RNA로 읽으면 결론이 뒤집힌다(Ⅳ장).", "body"))

    st.extend(h2("2.3 재계산 지표 정의 (<code>scripts/01_analyze_af3_10models.py</code>)"))
    st.append(P(
        "<b>신뢰도.</b> <code>iptm</code> · <code>ptm</code> · <code>ranking_score</code> · <code>has_clash</code> · <code>fraction_disordered</code> · <code>chain_pair_iptm</code> · <code>chain_pair_pae_min</code>은 <code>summary_confidences_*.json</code>에서 그대로 읽음. "
        "<code>chain_pair_pae_min[i][j]</code>는 «행 i → 열 j»로 표기(예: RNA→A = 행 E, 열 A). "
        "<b>pLDDT</b> = 원자 수준 <code>atom_plddts</code>(full-data JSON; mmCIF B-factor와 0.1 이내 일치)를 체인별(A, ATP, Mg1, Mg2, RNA), RNA 뉴클레오타이드별, 단백질 도메인별(cyclase 1–262, repeat 배열 263–620, C-말단 621–752) 평균. "
        "<b>거리</b>(mmCIF 좌표, 중원자 최소): ATP–Mg1, ATP–Mg2, Mg1–Mg2, Mg–단백질, ATP–단백질, RNA–단백질, RNA–ATP; RNA–단백질 원자 쌍 수(<1.5, <2.0, <4.0 Å). "
        "<b>접촉</b>: ATP·Mg1/Mg2·RNA(뉴클레오타이드별)의 4.0 Å 이내 단백질 잔기. 염기 접촉은 인산·리보스 제외; H-bond 유사 = 염기 N/O–단백질 N/O ≤3.5 Å; 코드 H-bond = 그중 pos6/pos1′ 잔기. "
        "<b>레지스터 스캔</b>: 오프셋 k ∈ {−1, 0, +1, +2}마다 뉴클레오타이드 i의 원자와 repeat i+k의 pos6+pos1′ 원자 집합의 최소거리를 평균(존재하는 repeat에 매핑되는 뉴클레오타이드만); 코드 일치 = 그 코드 쌍이 허용하는 문자 비율(ND→U, NN→C/U, TN/SN→A). k=0이 설계 레지스터. "
        "<b>촉매 기하</b>: A0A7G9Z1B8의 phase-1 매핑 잔기(D448→D28, R450→I30, E488→K70, D492→D74, G562→D139, N569→R146, R573→R150, K608→K189)에서 ATP 또는 Mg 원자까지의 최근접 거리.", "body"))
    st.append(P(
        "<b>통계 메모.</b> 작업당 5모델은 한 seed를 공유하므로 독립 생물학적 반복이 아니다; «5/5» 계수는 기술적 서술이다. 5 대 5 완전 분리의 정확 순열확률(단측)은 1/C(10,5) = 0.0040이며 추론적 p값이 아닌 서술적 척도로만 병기한다.", "note"))

    # ================= Ⅲ. 결과 =================
    st.extend(h1("Ⅲ", "결과"))
    st.extend(h2("3.1 Phase 1 — 재현되는 것, 안 되는 것, 새로운 관찰 (그림 1)"))
    st.append(P(
        "• <b>2W01 fold — 정확히 재현.</b> A0A7W1BZL2 10–215(206 aa) 평균 pLDDT <b>86.14</b>(중앙값 90.38, ≥70 89.8 %, ≥90 51.9 %) — 원문 «residues 10–215, mean pLDDT 86». "
        "2W01 Cya2 chain A와 <b>TM 0.759(모델 정규화)/0.776(참조 정규화)</b>, 184 정렬열, RMSD 2.64 Å — 원문 0.76/0.78과 소수점까지 일치. "
        "대조: 1WC1 CyaC 0.724, 1CUL C1/C2 0.718/0.704, 7R65 cUMP 합성효소 0.667, 3IGN GGDEF 0.489, 6KBD Cas10 0.499, 9ARD PycC 조각 0.268. "
        "다른 후보: A0A398DD84(1–261) 0.609/0.768, A0A7G9Z1B8(1–262) 0.629/0.795, A0A8B3S473(1–264) 0.604/0.769. <b>4/4 후보가 class III cyclase fold</b>다.", "body"))
    st.append(P(
        "• <b>템플릿 순환 없음.</b> AFDB mmCIF 템플릿 기록: A0A7W1BZL2 → 6XYW·6SGA·6SGA·6ZM6(식물/Trypanosoma/인간 미토리보솜 PPR); A0A398DD84 → 4M59·4M57·4M57·4M59(PPR10±RNA); A0A7G9Z1B8 → 4M59·4M57·6ZM6·4M57; A0A8B3S473 → 6VFK·6SGA·6XYW·6XYW(6VFK는 디자인 나노입자). "
        "<b>어떤 모델의 템플릿에도 2W01·다른 cyclase가 없다</b> — 템플릿은 repeat 영역만 덮고 cyclase N-말단 도메인은 템플릿 없이 접혔으므로 TM 0.76은 독립 fold 신호다(그림 1A–B).", "body"))
    st.append(P(
        "• <b>PF00211 무신호 → fold 수준.</b> Pfam Guanylate_cyc HMM(PF00211, GA 21.9)은 5개 단백질 모두 유의한 히트가 없다(최고 loose 점수 2.33 bits·E 0.036, A0A7G9Z1B8; 2W01 Cya2 88.9 bits). "
        "«cyclase» 주장은 서열 동족성이 아니라 fold 수준 유사성에만 근거한다. PF18967(PycTM)은 A0A398DHC5에서 72.9 bits(4–171)로 검출된다.", "body"))
    st.append(P(
        "• <b>촉매 6자리 — 3/4 후보에서 «Arg for Asn».</b> A0A7G9Z1B8: D28·K70·D74·D139·<b>R146(N569 자리)</b>·<b>R150(R573)</b>·K189(K608)·I30(R450 자리); "
        "A0A7W1BZL2: D27·K69·D73·D137·R144·R148·I29·K193; A0A8B3S473: D25·K67·D71·D135·R142·R146·I27·K185; "
        "<b>Cryosericum A0A398DD84</b>는 D28·H70·D74·Y134·<b>I140</b>·R144·I30·E185으로 비정규(원문의 «예외»와 정합). 4개 후보의 기질특이 자리(E488·G562 자리)가 K·D(adenylyl cyclase형)라 ATP 입력을 택했다.", "body"))
    st.append(P(
        "• <b>PPR 코드 — 4/5 배열에서 N/D/S/T 제한.</b> A0A7G9Z1B8 11 repeat <b>22/22</b>(ND·NN·ND·ND·TN·SN·TN·SN·TN·ND·NN → 코드 예측 표적 5′-UCUUAAAAAUC-3′), "
        "UPI001F2585DF 11 repeat <b>22/22</b>, A0A7W1BZL2 4 repeat <b>8/8</b>, A0A8B3S473 3 repeat <b>6/6</b>, Cryosericum 9쌍 <b>15/18</b>(비정규 GT356/383·AP388/415, NT484/511은 Yan 2019 확장 코드). "
        "배열 내 N/D/S/T 배경 26.1 % 대비 22/22 우연 확률 ~1×10<super>-13</super>(그림 1C).", "body"))
    st.append(P(
        "• <b>신규 관찰 4건.</b> ① 원문이 인용한 UniProt 5개 중 <b>3개(A0A7W1BZL2·A0A7G9Z1B8·A0A8B3S473)가 2026-12-27 현재 DELETED</b>(Inactive, «Not part of a reference proteome») — 서열은 UniParc UPI0017A2F2CB·UPI0000441622·UPI0010B5412D와 AFDB v6로 접근. "
        "② Cryosericum 융합 CDS는 RefSeq 723 aa(49,090–51,261, 대체 ATG, 상류 RBS 없음)·GenBank/UniProt(RIE11589.1/A0A398DD84) 818 aa(48,805–51,261, 상류 GGGGGGG). "
        "③ Cryosericum은 촉매 자리 N569→Ile(I140)로도 비정규. ④ 4개 후보 모두 cyclase 도메인 pLDDT(75–86)가 repeat 배열(86–94)보다 낮다(그림 1D).", "body"))
    st.append(P(
        "• <b>유전자좌.</b> <code>NZ_QXIW01000036.1</code>(60,670 bp): PycTM <code>RIE11588.1</code>(48,278–48,793, +, 171 aa, PF18967 4–171) → 융합 <code>RIE11589.1</code>(48,805–51,261, +, 818 aa), <b>간격 11 nt</b>. "
        "<code>MT631560.1</code>(25,292 bp; ANME-1 ERB6): <code>QNO54052.1</code>(CDS 2,355–4,613) = 752 aa = A0A7G9Z1B8 100 % 일치. 원문이 든 SRA SRR32938007은 심해 열수 메타게놈(200,956,443 reads·60.7 Gb).", "body"))

    t_p1 = [
        ["#", "원문 주장", "이 감사의 실측(2026-12-27)", "판정"],
        ["1", "1.94×10<super>9</super> 클러스터 → 105 대표, 72/105 융합", "대표 5종 공개 서열·주석 확인; 105 목록 비공개 → 재현 불가", "부분 / <b>[미확인]</b>"],
        ["2", "PPR 코드 N/D/S/T", "22/22 · 22/22 · 8/8 · 6/6 · 15/18", "✓ <b>[계산]</b>"],
        ["3", "27/28 N/D/S/T, 20/22(P=0.0007), 선택 통계", "재현 불가(데이터 비공개)", "<b>[미확인]</b>"],
        ["4", "class III fold, TM 0.76/0.78, pLDDT 86", "pLDDT 86.14, TM 0.759/0.776, 184열, RMSD 2.64 Å; GGDEF 0.489·Cas10 0.499; 템플릿 전부 PPR", "✓ <b>[계산]</b>"],
        ["5", "Arg for Asn 102/105, 6자리 81/105", "3/4에서 D/D·K…D·R(N569 자리)·R573·K608; Cryosericum I140; 전수 계수 [미확인]", "✓ 부분"],
        ["6", "고세균 2종 InterPro·Gene3D cyclase 인식", "삭제 entry 3개 InterPro 204; PF00211 무신호", "<b>[미확인]</b> + 신규"],
        ["7", "27-repeat 배열 표적 chance 수준", "배열 서열 비공개", "<b>[미확인]</b>"],
        ["8", "Cryosericum 융합 옆 PycTM; 61 loci 통계", "Cryosericum 확인: PycTM→융합 11 nt 간격; 2번째 계통·61 loci 비공개", "✓ 부분"],
        ["9", "원문 한계(RNA 결합 미검증 등)", "그대로 인용", "—"],
    ]
    st.append(table_block(6, "Phase 1 주장별 재검증 요약", make_table(t_p1, [16, 120, 280, 87], font_size=6.4, leading=8.5)))
    st.append(figure_block(1, "fig2_phase1_fold_and_code.png",
                           "Phase 1 — fold 유사성·템플릿·PPR 코드·AFDB pLDDT. (A) A0A7W1BZL2 10–215의 TM-align(후보 길이 정규화; 2W01 참조 정규화 0.776 ◆): class III cyclase 0.67–0.76, GGDEF·Cas10 ~0.49–0.50. "
                           "(B) AFDB 템플릿 4개/모델 — 전부 PPR, cyclase 템플릿 없음. (C) A0A7G9Z1B8(22/22)·UPI001F2585DF(22/22)·A0A7W1BZL2(8/8)·A0A8B3S473(6/6)·A0A398DD84(15/18)의 repeat별 코드 쌍(pos6–pos1′). "
                           "(D) AFDB pLDDT: cyclase N-말단 < repeat 배열. 출처: results/phase1_headline.json, ppr_code_context.json, verify_summary.json.", width=CONTENT_W))

    st.extend(h2("3.2 AF3 작업 검증과 템플릿"))
    st.append(P(
        "제출된 <code>job_request.json</code> 2건은 패키지 <code>inputs/</code>와 2/2 일치한다(이름, seed 145002/145003, 단백질 752 aa, RNA 서열·개수, <code>CCD_ATP</code> 1, <code>MG</code> 2, <code>useStructureTemplate: true</code>, dialect <code>alphafoldserver</code> v3). "
        "AF3 template-hit 기록(두 작업 동일)은 <b>5ORM·5ORQ</b>(cPPR-Telo1)와 <b>5I9F</b>(dPPR-U10)뿐이며 질의 인덱스가 <b>단백질 286–532(반복 영역)</b>에만 걸린다 — cyclase 도메인(1–262) 템플릿 없음, RNA 템플릿 없음.", "body"))
    t_chain = [
        ["체인", "mmCIF <code>label_asym_id</code> 내용", "full-data 토큰 수", "결론"],
        ["<b>A</b>", "단백질 A0A7G9Z1B8, 752 잔기(6,080 원자)", "752 tokens", "단백질"],
        ["<b>B</b>", "ATP, 31 중원자(1,6081–6111)", "31 tokens (label_seq_id 1)", "<b>ATP</b> — RNA 아님"],
        ["<b>C</b>", "MG 1 원자(6112)", "1 token", "Mg1"],
        ["<b>D</b>", "MG 1 원자(6113)", "1 token", "Mg2"],
        ["<b>E</b>", "RNA 11 잔기(231 원자) — 서열 <code>UCUUAAAAAUC</code>/<code>AAUAUCUAACU</code>와 일치", "11 tokens (res 1–11)", "<b>RNA</b>"],
    ]
    st.append(table_block(7, "체인 귀속 검증 — 출력 mmCIF와 토큰 수로 확인(모델 m0 기준; 전 모델 동일)", make_table(t_chain, [22, 220, 92, 169], font_size=6.6, leading=8.9)))

    st.extend(h2("3.3 AF3 10모델 — 전체 신뢰도와 인터페이스 신뢰도 (그림 2; 표 8·9)"))
    t_af3 = [
        ["지표", "설계 RNA11 (seed 145002)", "셔플 RNA11 (seed 145003)", "분리 여부"],
        ["ipTM (전체)", "0.75–0.78 (평균 0.764)", "0.71–0.79 (평균 0.736; <b>m0 0.79</b>)", "겹침 (설계 우세 4/5)"],
        ["pTM", "0.75–0.78 (0.762)", "0.68–0.75 (0.708)", "설계 우세 5/5, 완전분리 아님"],
        ["<code>has_clash</code>", "0.0 (5/5)", "0.0 (5/5)", "—"],
        ["chain-pair ipTM <b>A–E (RNA)</b>", "<b>0.90–0.92</b>", "<b>0.82–0.87</b>", "<b>완전분리 5/5 · Δ평균 +0.062</b>"],
        ["chain-pair ipTM A–B (ATP)", "0.83–0.86", "0.82–0.89 (m0 0.89)", "겹침"],
        ["chain-pair ipTM A–C (Mg1)", "0.90–0.94", "0.85–0.94", "겹침"],
        ["chain-pair ipTM A–D (Mg2)", "0.82–0.90", "0.80–0.90", "겹침"],
        ["PAE min <b>RNA→A</b> (행 E, 열 A)", "<b>1.05–1.12 Å</b>", "<b>1.75–2.91 Å</b>", "<b>완전분리 5/5 · Δ평균 −0.98 Å</b>"],
        ["PAE min A→RNA (행 A, 열 E)", "1.04–1.06 Å", "2.50–3.27 Å", "완전분리 5/5"],
        ["PAE min ATP→A (행 B, 열 A)", "4.79–5.60 Å", "3.30–5.96 Å", "겹침"],
        ["PAE min A→ATP (행 A, 열 B)", "1.95–2.69 Å", "1.58–2.71 Å", "겹침"],
        ["pLDDT 단백질 A", "88.65–89.33", "87.87–88.33", "겹침 (설계 우세 5/5)"],
        ["pLDDT ATP (B)", "59.24–62.16", "56.05–69.40 (m0 69.40)", "겹침"],
        ["pLDDT Mg1 (C)", "68.00–85.22", "59.66–86.21", "겹침"],
        ["pLDDT Mg2 (D)", "67.21–78.67", "59.66–80.87", "겹침"],
        ["pLDDT <b>RNA (E)</b>", "<b>79.21–82.38</b>", "<b>71.16–77.20</b>", "<b>완전분리 5/5 · Δ평균 +6.9</b>"],
        ["ATP–Mg1 거리", "1.91–3.43 Å", "1.95–3.01 Å", "—"],
        ["ATP–Mg2 거리", "1.57–2.42 Å", "1.05–2.47 Å", "—"],
        ["Mg1–Mg2 거리", "1.80–3.38 Å", "1.63–3.69 Å", "—"],
        ["RNA–ATP 최소 거리", "30.83–33.87 Å", "31.59–34.35 Å", "—"],
        ["RNA–단백질 최소 거리", "0.56–2.07 Å", "0.47–1.64 Å", "—"],
        ["RNA–단백질 <2 Å 원자 쌍", "0–9 (m0 6)", "4–39 (m0 39)", "—"],
        ["RNA 접촉 잔기(≤4 Å)", "39–44 (266–615)", "36–41 (259–615)", "—"],
        ["코드 잔기 염기 H-bond", "2–6", "2–9", "겹침"],
        ["pos1′+2 스태킹 뉴클레오타이드", "10–11 / 11", "10–11 / 11", "—"],
    ]
    st.append(table_block(8, "AF3 10모델 요약(작업당 5모델 범위; 체인 A=단백질, B=ATP, C=Mg1, D=Mg2, E=RNA)", make_table(t_af3, [108, 120, 125, 150], font_size=6.5, leading=8.8)))
    st.append(P(
        "<b>전체 신뢰도는 구분하지 못한다.</b> ipTM 범위는 겹친다(설계 0.75–0.78; 셔플 0.71–0.79). 10모델 중 최고 전체 ipTM은 <b>셔플 m0 = 0.79</b>이며(ATP 자리 기여: A–B 0.89, A–C 0.94), pTM은 설계가 약간 높지만(5/5, 평균 0.762 vs 0.708) 완전 분리는 아니다. "
        "<b>RNA 인터페이스는 5/5 모델에서 작은 폭으로 설계가 우세하다.</b> A–RNA chain-pair ipTM 0.90–0.92 vs 0.82–0.87 — 셔플의 최고(0.87, m0)가 설계의 최저(0.90)에 미치지 못한다. "
        "RNA→A PAE 최소 1.05–1.12 vs 1.75–2.91 Å, RNA 체인 pLDDT 79.2–82.4 vs 71.2–77.2 (세 지표 모두 완전분리 5/5). "
        "모델별 Δ(pair ipTM) +0.03~+0.10, Δ(PAE) −0.6~−1.9 Å, Δ(pLDDT) +5~+11. 세 지표는 같은 계면을 재는 강상관 지표이지 세 개의 독립 증거가 아니다. "
        "5 대 5 완전 분리의 정확 순열확률은 1/C(10,5) = 0.0040(단측, 서술적 — 작업당 5모델은 한 seed).", "body"))
    st.append(P(
        "<b>ATP/Mg 자리는 RNA 서열과 무관하다</b>(예상대로): A–ATP chain-pair ipTM 0.83–0.86 vs 0.82–0.89(셔플 m0 0.89 최고); PAE ATP→A 4.79–5.60 vs 3.30–5.96 Å; ATP pLDDT 59.2–62.2 vs 56.1–69.4.", "body"))
    st.append(figure_block(2, "fig1_af3_10model_benchmark.png",
                           "AF3 #145 10모델 벤치마크(설계 RNA11 vs 조성 일치 셔플 RNA11; 작업당 5모델, 점=모델 1개, 막대=평균). "
                           "(A) 전체 ipTM(●)과 pTM(◇) — 겹침, 셔플 m0 ipTM 0.79가 최고. (B) RNA 인터페이스 chain-pair ipTM A–E(●; 설계 0.90–0.92 vs 셔플 0.82–0.87)과 A–B ATP(◇). "
                           "(C) RNA→A PAE 최소(●; 1.05–1.12 vs 1.75–2.91 Å)와 ATP→A(◇; 3.3–6.0 Å). (D) 체인 pLDDT: RNA(●), ATP(□), 단백질 A(△).", width=CONTENT_W))

    st.extend(h2("3.4 RNA 결합 자리 — 같은 PPR 볼록면, 같은 방향, 그러나 설계 코드 레지스터 아님 (그림 3)"))
    st.append(P(
        "10모델 모두에서 RNA는 PPR-like repeat 배열의 오목한 면에 결합한다: 접촉 잔기(≤4 Å)는 <b>잔기 259–615</b>에 걸쳐 repeat 1–11을 덮고(모델당 10–11 repeat), 5′→3′ 방향으로 repeat 1–2에서 repeat 11로 간다. "
        "설계 RNA와 셔플 RNA는 같은 면·같은 방향을 차지한다(그림 3A–B). 접촉 잔기 수는 비슷하다: 설계 39–44, 셔플 36–41.", "body"))
    st.append(P(
        "<b>염기 접촉은 스태킹이 지배한다.</b> 모든 모델에서 11개 뉴클레오타이드 중 10–11개가 <b>pos1′+2 잔기</b>(F/V: 291·323·355·387·419·451·483·515·547·579·611)에 스태킹한다. "
        "H-bond 유사 접촉(염기 N/O–단백질 N/O ≤3.5 Å)은 적다: 설계 3–6개/모델, 그중 코드 잔기(pos6/pos1′) 관여 2–6개(주로 Asn550, Asn582, Asp577, Asn609, Asn481, Asn545); 셔플 2–9개/모델(m4에서는 9개: Asn294·Asn326·Asp353·Thr518·Asn545·Asn550·Asp577). "
        "두 작업 모두 레지스터를 따르는 일관된 염기–코드 접촉 패턴은 없다.", "body"))
    st.append(P(
        "<b>레지스터 스캔(그림 3C).</b> 설계 RNA에서 가장 가까운 코드 쌍은 <b>다음 repeat</b>의 것이다: 오프셋 k=+1(뉴클레오타이드 i ↔ repeat i+1 코드 쌍)의 평균 최소거리 <b>3.39–4.33 Å</b>, 설계 레지스터 k=0은 <b>5.97–7.79 Å</b>, k=−1 9.55–11.26 Å, k=+2 5.65–8.42 Å. "
        "k=+1에서 문자 일치는 7/10(k=0은 구성상 11/11). 즉 설계 RNA는 그것을 위해 만든 PPR 코드 레지스터에서 <b>한 repeat 어긋나</b> 결합한다. 셔플은 일관된 레지스터가 없다(k=0 3.62–5.79 Å; k=−1 5.02–9.24 Å; k=+1 3.26–10.11 Å).", "body"))
    st.append(P(
        "<b>뉴클레오타이드별 pLDDT(그림 3D).</b> 설계 69.2–86.4(모델 평균 79.2–82.4; 3′ 말단 C11이 m0에서 70.5로 최저), 셔플 56.7–84.2(71.2–77.2). 설계는 공유된 3′ 말단을 제외한 모든 위치에서 셔플 이상이다. "
        "<b>입체 품질.</b> RNA–단백질 계면은 촘촘해 10모델 중 9모델에 sub-2 Å 중원자 접촉이 있다(설계 0–9쌍 <2 Å, 최소 0.56–2.07 Å; 셔플 4–39쌍, 최소 0.47–1.64 Å — 최악은 최고 ipTM 0.79인 셔플 m0의 39쌍). AF3는 10모델 모두 <code>has_clash = 0.0</code>으로 보고한다. 이 불일치는 관찰로만 기록하며 외부 도구로 재계산하지 않았다.", "body"))
    st.append(figure_block(3, "fig3_rna_interface_register.png",
                           "AF3 #145 — RNA 인터페이스와 레지스터. (A) 설계 RNA11 m0·(B) 셔플 RNA11 m0의 접촉 도트맵(x = A0A7G9Z1B8 잔기, y = 뉴클레오타이드 5′→3′; 점 = 잔기 ≤4 Å; ▼ pos6, ● pos1′). "
                           "(C) 레지스터 스캔: 뉴클레오타이드 i와 repeat i+k 코드 쌍의 평균 최소거리 — 설계(녹)는 k=+1(3.39–4.33 Å)이 최소, 설계 레지스터 k=0은 5.97–7.79 Å. (D) 뉴클레오타이드별 pLDDT.", width=CONTENT_W))

    st.extend(h2("3.5 ATP/Mg 자리는 cyclase 촉매 자리에 온전하다 (그림 4)"))
    st.append(P(
        "10모델 모두에서 ATP와 두 Mg은 N-말단 cyclase-like 도메인 위의 한 자리를 이룬다. "
        "<b>ATP–Mg 거리:</b> ATP–Mg1 <b>1.91–3.43 Å</b>(셔플 1.95–3.01), ATP–Mg2 <b>1.57–2.42 Å</b>(셔플 1.05–2.47), Mg1–Mg2 1.80–3.38 Å(셔플 1.63–3.69). Mg–단백질 1.50–2.41 Å, ATP–단백질 1.65–2.65 Å. 셔플 m4에는 ATP–Mg2 1.05 Å의 비물리적 접촉이 하나 있다. "
        "<b>배위:</b> 두 Mg 모두 2W01 촉매 매핑의 금속결합 Asp인 <b>D28</b>(2W01 D448)과 <b>D74</b>(2W01 D492)에 배위된다 — D28→ATP/Mg 최근접 1.50–2.50 Å, D74 1.78–2.32 Å(셔플 2.10–2.60, 1.73–2.64 Å). "
        "설계 5모델 공통 ATP 접촉 잔기는 <b>28·31·72·74</b>(부분적으로 29·30·32·33·73·120·149), Mg 접촉 잔기는 28·29·74(일부 32·120).", "body"))
    st.append(P(
        "<b>나머지 촉매 자리:</b> I30(R450 자리) 2.86–4.63 Å; R150(R573) 4.19–8.87 Å; R146(N569) 6.99–9.53 Å; K189(K608) 6.10–10.82 Å; K70(E488) 8.05–9.32 Å; D139(G562) 9.66–13.52 Å. "
        "ATP/Mg 자리는 매핑된 활성 자리의 금속결합 절반(D28·D74)에 앉고, «Arg for Asn» 잔기(R146·R150)는 4–11 Å 떨어져 ATP/Mg와 직접 접촉하지 않는다. "
        "<b>자리 분리:</b> RNA와 ATP/Mg 자리는 단백질의 반대쪽 끝이다 — RNA–ATP 최소 거리 <b>30.83–33.87 Å</b>(셔플 31.59–34.35 Å), RNA–Mg1 31.93–35.65 Å, RNA–Mg2 31.39–35.40 Å(설계). RNA–ATP 직접 접촉은 어느 모델에도 없다. "
        "<b>AF3 도메인 pLDDT:</b> cyclase(1–262) 81.8–84.1(셔플 81.5–83.0); repeat 배열(263–620) 92.9–93.4(91.5–92.5); C-말단(621–752) 91.8–92.3.", "body"))
    st.append(figure_block(4, "fig4_cyclase_site_geometry.png",
                           "AF3 #145 — ATP/Mg 자리 기하. (A) ATP–Mg1·ATP–Mg2·Mg1–Mg2 거리(설계 녹 vs 셔플 보라). (B) 2W01 번호 → A0A7G9Z1B8 잔기별 ATP/Mg 최근접 거리 — D28·D74가 두 Mg를 배위(1.5–2.6 Å), K70 7.7–9.6 Å, D139 9.7–13.5 Å. "
                           "(C) RNA–ATP 최소 거리 30.8–34.4 Å(서로 반대쪽 끝). (D) RNA–단백질 최소 중원자 거리와 <2 Å 원자 쌍 수(AF3 has_clash = 0.0 in all 10).", width=CONTENT_W))

    st.extend(h2("3.6 설계 vs 셔플 — 무엇이 갈리고 무엇이 안 갈리나"))
    t_cmp = [
        ["지표", "설계 평균", "셔플 평균", "설계 우세 모델", "완전분리"],
        ["ipTM (전체)", "0.764", "0.736", "4/5", "아니오 (셔플 m0 0.79 최고)"],
        ["pTM", "0.762", "0.708", "5/5", "아니오"],
        ["<b>A–RNA pair ipTM</b>", "<b>0.910</b>", "<b>0.848</b>", "<b>5/5</b>", "<b>예</b>"],
        ["A–ATP pair ipTM", "0.846", "0.838", "4/5", "아니오 (셔플 m0 0.89)"],
        ["<b>RNA→A PAE 최소 (Å)</b>", "<b>1.092</b>", "<b>2.076</b>", "<b>5/5</b>", "<b>예</b>"],
        ["A→RNA PAE 최소 (Å)", "1.046", "2.740", "5/5", "예"],
        ["ATP→A PAE 최소 (Å)", "5.158", "5.236", "4/5", "아니오"],
        ["<b>RNA pLDDT</b>", "<b>81.34</b>", "<b>74.42</b>", "<b>5/5</b>", "<b>예</b>"],
        ["ATP pLDDT", "60.95", "59.76", "4/5", "아니오"],
        ["코드 잔기 염기 H-bond 수", "4.2", "3.6", "3/5", "아니오"],
    ]
    st.append(table_block(9, "설계 − 셔플 비교(모델 5 vs 5; 한 seed/job 안의 n/5는 독립 반복 아님)", make_table(t_cmp, [118, 62, 62, 62, 199], font_size=6.6, leading=8.9)))
    st.append(P(
        "갈리는 것은 RNA 인터페이스 신뢰도 세 지표(pair ipTM·PAE·RNA pLDDT)뿐이고, 그 폭은 작다(Δ pair ipTM +0.03~+0.10). "
        "안 갈리는 것은 <b>전체 ipTM</b>(셔플 m0가 10모델 중 최고 0.79), <b>ATP 자리</b>, 그리고 <b>결합 위치</b>다 — 셔플도 같은 PPR 볼록면에 같은 방향으로 붙는다. "
        "설계 RNA에는 코드 양립 레지스터도, 일관된 코드 H-bond 네트워크도 없다.", "body"))

    # ================= Ⅳ. 고찰 =================
    st.extend(h1("Ⅳ", "고찰"))
    st.extend(h2("4.1 이 계산이 지지하는 것"))
    st.append(P(
        "1. <b>원문의 구조 핵심은 견고하다.</b> N-말단 도메인은 class III cyclase fold이며(A0A7W1BZL2 10–215 vs 2W01 TM 0.759/0.776), AFDB 템플릿은 전부 PPR이라 템플릿 순환이 아니고, PF00211 HMM은 무신호(fold 수준). "
        "네 후보 중 셋은 «Arg for Asn» 치환과 D/D·K…D·R573·K608 촉매 자리를 갖는다. PPR 코드 쌍은 N/D/S/T 제한을 보인다(22/22·22/22·8/8·6/6). "
        "2. <b>AF3는 ATP/Mg 자리의 구조 적합성을 지지한다.</b> D28·D74가 두 Mg를 배위하고(1.50–2.50 Å), ATP–Mg1 1.91–3.43 Å, ATP–Mg2 1.57–2.42 Å — metal-binding 절반의 촉매 자리에 기질이 앉는다. RNA와는 30.8–34.4 Å 떨어져 직접 접촉하지 않는다. "
        "3. <b>AF3는 RNA 인터페이스에 작은 서열·조성 의존 신호를 준다.</b> 설계 RNA가 5/5 모델에서 pair ipTM·PAE·pLDDT 모두 우세(완전분리). 다만 폭이 작고, 셔플도 같은 홈에 고신뢰로 붙는다.", "body"))
    st.extend(h2("4.2 증거로서 실패하는 것 — 자기반증"))
    st.append(P(
        "• <b>셔플도 같은 홈에 붙는다.</b> 조성 일치 셔플 11-mer가 같은 PPR 볼록면에 같은 방향으로, chain-pair ipTM 0.82–0.87, PAE 최소 1.75–2.91 Å, RNA pLDDT 71–77로 결합한다. 그 최고 모델은 10모델 중 전체 ipTM 최고(0.79)다. "
        "<b>따라서 AF3 신뢰도만으로는 서열 특이성을 세울 수 없다.</b> 설계/셔플 차이(5/5, Δ ipTM +0.03~+0.10, Δ pLDDT +5~+11)는 양전하 PPR 홈의 «흡입 착시»에 대한 약한 반응일 뿐, 코드 인식의 증거가 아니다. "
        "• <b>설계 RNA는 코드 레지스터가 아니다.</b> 뉴클레오타이드 i에 가장 가까운 코드 쌍은 repeat i+1 것(k=+1, 3.39–4.33 Å)이고, 설계가 겨냥한 repeat i(k=0)는 5.97–7.79 Å으로 멀다. k=+1 문자 일치도 7/10에 그친다. "
        "• <b>염기 접촉은 스태킹이다.</b> pos1′+2 소수성 잔기(F/V) 스태킹이 지배(11개 중 10–11개)이며, 코드 잔기 H-bond는 2–6개/모델로 적고 레지스터를 따르지 않는다. "
        "• <b>입체적으로 촘촘하다.</b> 10모델 중 9모델에 sub-2 Å RNA–단백질 접촉(셔플 m0 39쌍), AF3는 has_clash 0.0 — 신뢰도 수치를 그대로 믿기 어렵다.", "body"))
    st.extend(h2("4.3 체인 라벨 혼동 정정 — 기록"))
    st.append(P(
        "입력 JSON 순서(단백질 → RNA → 리간드 → 이온)를 따라 파싱한 첫 시도는 체인 B를 RNA로 오인했다. 출력 mmCIF <code>label_asym_id</code>와 full-data 토큰 수를 읽으니 AF3는 31-원자 ATP 리간드를 <b>B</b>, 11-토큰 RNA를 <b>E</b>로 라벨했다. "
        "이 오인 상태에서는 «셔플 B–A pair ipTM 0.89가 설계 0.86을 역전»해 보였으나, 그것은 RNA가 아니라 <b>ATP 인터페이스</b>였다(셔플 m0 A–ATP 0.89 vs 설계 최고 0.86 — 같은 값, 다른 체인). "
        "검증된 체인 ID로 RNA 인터페이스 A–E를 비교하면 설계 0.90–0.92 vs 셔플 0.82–0.87로 <b>역전은 없고 5/5 설계 우세</b>다. 이 문서의 모든 수치는 검증된 매핑(A 단백질, B ATP, C Mg1, D Mg2, E RNA)을 쓴다.", "body"))
    st.extend(h2("4.4 무엇이 판정을 닫을까"))
    st.append(P(
        "직접 시험은 in vitro다: ① 설계·셔플·비표적 RNA(예: C/G-rich·더 긴 RNA)로 정제 융합 단백질의 결합 측정(EMSA; 11-nt는 감도 한계이므로 더 긴 repeat-matched RNA 또는 형광 표지 필요). "
        "② cyclase 활성(ATP→cAMP/cGMP) ± RNA — 난제의 실제 기능 주장이며 이 감사에서 측정하지 않았다. "
        "③ 융합–RNA 복합체 구조(cryo-EM)로 레지스터 직접 확인. ④ 27-repeat 메타게놈 배열(비공개)로 레지스터 스캔. "
        "AF3 재실행을 한다면 셔플을 여러 종(다른 길이·조성)으로 늘리고, 레지스터를 강제한 RNA(길이·상보성 변화)로 k=+1 선호가 AF3의 PPR-코드 학습 부족인지 실제 결합 모드인지 가려야 한다.", "body"))

    # ================= Ⅴ. 한계 =================
    st.extend(h1("Ⅴ", "한계와 자기반증"))
    t_lim = [
        ["#", "한계 · 자기반증"],
        ["1", "<b>in vitro RNA 결합과 cyclase 활성을 시험하지 않았다.</b> AF3는 정적 구조 적합성 예측이며 ΔΔG·결합 친화도를 보고하지 않는다."],
        ["2", "<b>작업당 5모델은 한 seed(145002; 145003)를 공유</b>해 독립 생물학적 반복이 아니다. «5/5»는 seed 내 기술적 반복; 완전분리의 순열확률 0.0040은 서술적이다."],
        ["3", "<b>11-nt U/A-rich ssRNA 1종과 셔플 1종만</b> 시험. C/G-rich RNA·더 긴 RNA·다른 비표적 RNA·27-repeat 배열 미실행. 두 작업 모두 <code>useStructureTemplate: true</code>: AF3 템플릿 5ORM·5ORQ·5I9F(cPPR-Telo1·dPPR-U10)는 단백질 286–532(반복 영역)만 덮고 cyclase 도메인 템플릿은 없으며 RNA 템플릿도 없다."],
        ["4", "<b>코드 위치는 HMM-구조 보정</b>(PF13041 state7/state37 열을 4M59 PPR10–RNA 접촉에 매핑; 이 가족은 30→27 잔기 오프셋). ±1–2 잔기 오차가 레지스터 거리를 옮길 수 있으나, 관찰된 k=+1(3.4–4.3 Å) vs k=0(6.0–7.8 Å) 차이는 그보다 크다."],
        ["5", "<b>AF3 has_clash = 0.0과 sub-2 Å RNA–단백질 접촉의 불일치</b>를 모두 보고하되 독립 clash 재계산은 하지 않았다."],
        ["6", "<b>Phase 1 미재현</b>: 105 대표·72 융합·96 % vs 46 %·P=0.0007·102/105·81/105·27-repeat 배열·선택 통계·61 loci — 데이터 비공개 [미확인]. 삭제 UniProt 3건은 InterPro 조회 불가(API 204)."],
        ["7", "<b>선행 감사 검색은 열거한 공개 인덱스(Zenodo·GitHub·Europe PMC·PostPrint·캐시 웹)에 한정</b>; X 미검색. 우선권 주장 아님."],
        ["8", "<b>Phase 1에서 준비한 단량체 AF3 입력은 미제출</b>; 단량체 fold는 AFDB 모델에 의존한다."],
        ["9", "<b>원문의 «고세균 2종 자동 cyclase 주석»</b>(삭제 entry로 InterPro 204)·«Aquicultorales 6종 결손»은 직접 재확인하지 못했다."],
    ]
    st.append(make_table(t_lim, [18, 485], font_size=6.7, leading=9.15, pad_lr=3.4))
    st.append(Spacer(1, 6))

    # ================= Ⅵ. 데이터·코드 =================
    st.extend(h1("Ⅵ", "데이터·코드 가용성과 재현"))
    st.append(P(
        "◦ 패키지 <code>publish/ppr145-cyclase-audit/</code>: <code>MANUSCRIPT.md</code>, <code>MANUSCRIPT_KO.pdf</code>, <code>README.md</code>, <code>CITATION.cff</code>, <code>NOTICE.md</code>, <code>LICENSE</code>(MIT), <code>LICENSE-DATA</code>(CC BY 4.0), <code>terms_of_use.md</code>, <code>inputs/</code>, <code>scripts/</code>, <code>results/</code>, <code>figures/</code> — 로컬 git 저장소 단일 커밋(외부 릴리스 없음, local build pending release / DOI pending). "
        "◦ <b>입력</b>: AF3 job-request JSON 2종(+ 미제출 단량체 1종), <code>PPR_CYCLASE_145_sequences_verified.fasta</code>, <code>PPR_CYCLASE_145_sequence_metadata.json</code>, <code>README_inputs.md</code>. "
        "◦ <b>결과</b>: <code>results/af3_10model_table.csv</code>·<code>.json</code>(10행 + 뉴클레오타이드별 접촉 + 레지스터 스캔), <code>af3_summary.json</code>(범위·비교), <code>verified_numbers.json</code>(체인 귀속 증거·범위·SHA-256), <code>phase1_headline.json</code>, <code>verify_summary.json</code>, <code>ppr_code_context.json</code>, <code>ppr_code_pairs.json</code>. "
        "◦ <b>원시 AF3 출력은 재배포하지 않는다</b>(AlphaFold Server Output Terms of Use); 스크립트 기본 경로는 <code>../../../research/ppr-cyclase-145</code>(<code>--af3-root</code>로 변경).", "body"))
    st.append(P(
        "<b>재현 명령</b><br/>"
        "<font name=\"NotoSansKR\">cd publish/ppr145-cyclase-audit<br/>"
        "python3 scripts/00_phase1_headline.py<br/>"
        "python3 scripts/01_analyze_af3_10models.py --af3-root ../../research/ppr-cyclase-145<br/>"
        "python3 scripts/02_make_fig1_benchmark.py<br/>"
        "python3 scripts/03_make_fig2_phase1.py<br/>"
        "python3 scripts/04_make_fig3_rna_interface.py<br/>"
        "python3 scripts/05_make_fig4_cyclase_site.py<br/>"
        "python3 scripts/06_build_ko_pdf.py</font>", "note"))

    # ================= Ⅶ. 참고문헌 =================
    st.extend(h1("Ⅶ", "참고문헌"))
    refs = [
        "Anthropic. <i>Claude Conjectures — Conjecture #145: Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea.</i> Version 3, 17 December 2026, status conjecture/Open. <font color='#2C4360'>https://conjectures.claude.com/genome-gazing/145</font> (content_sha256 188f4d70…76ad9).",
        "Barkan, A. et al. A combinatorial amino acid code for RNA recognition by pentatricopeptide repeat proteins. <i>PLoS Genet.</i> <b>8</b>, e1002910 (2012).",
        "Yan, J. et al. Delineation of pentatricopeptide repeat codes for target RNA prediction. <i>Nucleic Acids Res.</i> <b>47</b>, 3728–3738 (2019).",
        "Yin, P. et al. Structural basis for the modular recognition of single-stranded RNA by PPR proteins. <i>Nature</i> <b>504</b>, 168–171 (2013). PDB 4M59 (PPR10–psaJ RNA), 4M57 (PPR10).",
        "Childers, D.L. & Garcin, E.D. (2018) — 2W01 Cya2 active-site numbering (D448, R450, E488, D492, G562, N569, R573, K608) as cited in the Phase-1 audit [1].",
        "RCSB PDB fold-control structures: 2W01 (Cya2), 1WC1 (CyaC), 1CUL (adenylyl cyclase C1/C2), 7R65 (cUMP synthase), 3IGN (GGDEF), 6KBD (Cas10/Csm1), 9ARD (PycC fragment), 4M59/4M57 (PPR10 ± psaJ RNA).",
        "AlphaFold DB models v6: A0A7W1BZL2, A0A7G9Z1B8, A0A8B3S473, A0A398DD84; UniProt/UniParc: UPI0017A2F2CB, UPI0000441622, UPI0010B5412D, UPI001F2585DF, A0A398DD84, A0A398DHC5.",
        "NCBI RefSeq/GenBank: NZ_QXIW01000036.1 / QXIW01000036.1 (Candidatus <i>Cryosericum hinesii</i> SMC3), MT631560.1; SRA SRR32938007.",
        "Google DeepMind / Isomorphic Labs. AlphaFold Server Output Terms of Use. <font color='#2C4360'>https://alphafoldserver.com/output-terms</font> (terms_of_use.md).",
        "LessWrong post (2026-12-22) table mentioning #145 as an example of RNA repeat-code proteins (not an audit).",
    ]
    for i, r in enumerate(refs, 1):
        st.append(Paragraph(f"[{i}]  {r}", S["ref"]))
    st.append(Spacer(1, 8))

    # ================= 부록 A : per-model table =================
    st.append(PageBreak())
    st.extend(h1("부록 A", "10모델 전체 표 (AF3 2작업 × 5모델)"))
    st.append(P(
        "모든 값은 원시 AF3 출력에서 재계산(<code>results/af3_10model_table.csv</code>). pred = 설계 RNA 5′-UCUUAAAAAUC-3′(seed 145002); shuf = 조성 일치 셔플 5′-AAUAUCUAACU-3′(seed 145003). "
        "체인 A = A0A7G9Z1B8, B = ATP, C = Mg1, D = Mg2, E = RNA 11 nt. pRNA = chain-pair ipTM A–E; pATP = A–B; pMg1 = A–C; pMg2 = A–D; PAE-R = <code>chain_pair_pae_min[E][A]</code>; PAE-ATP = [B][A]; "
        "pLDDT는 체인별 원자 평균. 거리 단위 Å(중원자 최소); <2 = RNA–단백질 원자 쌍 <2.0 Å; hb(code) = 염기–단백질 극성 접촉 ≤3.5 Å(괄호 = pos6/pos1′ 코드 잔기); stk = pos1′+2 스태킹 뉴클레오타이드 수; nres = RNA 접촉 잔기(≤4 Å) 수.", "note"))
    rows = [
        ["job", "m", "ipTM", "pTM", "pRNA", "pATP", "pMg1", "pMg2", "PAE-R", "PAE-ATP", "pA", "pATP", "pMg1", "pMg2", "pRNA", "dM1", "dM2", "dMM", "dRA", "dRATP", "<2", "hb(code)", "stk", "nres"],
        ["pred", "0", "0.78", "0.76", "0.90", "0.86", "0.92", "0.87", "1.11", "4.79", "88.65", "61.46", "74.34", "70.65", "81.30", "2.02", "2.42", "3.38", "0.85", "33.61", "6", "5 (4)", "10", "44"],
        ["pred", "1", "0.77", "0.78", "0.92", "0.83", "0.92", "0.86", "1.05", "5.60", "89.33", "59.24", "77.31", "67.21", "82.28", "2.46", "2.26", "3.28", "1.08", "30.92", "9", "6 (6)", "10", "41"],
        ["pred", "2", "0.76", "0.76", "0.91", "0.85", "0.90", "0.83", "1.09", "4.89", "88.76", "60.14", "68.00", "68.32", "81.55", "3.43", "1.68", "2.83", "0.56", "30.83", "9", "5 (5)", "11", "42"],
        ["pred", "3", "0.75", "0.76", "0.91", "0.84", "0.91", "0.82", "1.09", "5.45", "88.67", "62.16", "68.26", "67.98", "82.38", "1.91", "2.06", "1.80", "1.53", "33.87", "4", "3 (2)", "11", "44"],
        ["pred", "4", "0.76", "0.75", "0.91", "0.85", "0.94", "0.90", "1.12", "5.06", "89.04", "61.74", "85.22", "78.67", "79.21", "2.37", "1.57", "3.18", "2.07", "33.04", "0", "4 (4)", "11", "39"],
        ["shuf", "0", "0.79", "0.75", "0.87", "0.89", "0.94", "0.90", "1.81", "3.30", "88.03", "69.40", "86.21", "80.87", "77.20", "2.00", "2.47", "3.29", "0.47", "32.81", "39", "2 (2)", "10", "37"],
        ["shuf", "1", "0.73", "0.71", "0.82", "0.82", "0.91", "0.80", "2.91", "5.96", "87.87", "56.05", "70.68", "59.66", "71.16", "2.03", "2.41", "2.96", "1.64", "31.59", "4", "2 (2)", "10", "36"],
        ["shuf", "2", "0.73", "0.69", "0.84", "0.83", "0.88", "0.80", "2.07", "5.23", "88.33", "58.79", "66.11", "69.78", "74.71", "2.58", "1.67", "1.63", "1.12", "33.76", "8", "2 (2)", "11", "41"],
        ["shuf", "3", "0.72", "0.71", "0.86", "0.83", "0.85", "0.80", "1.84", "5.88", "87.89", "58.09", "59.66", "66.95", "74.58", "1.95", "1.42", "3.69", "0.77", "32.26", "8", "3 (3)", "10", "41"],
        ["shuf", "4", "0.71", "0.68", "0.85", "0.82", "0.89", "0.80", "1.75", "5.81", "88.08", "56.46", "66.87", "65.86", "74.46", "3.01", "1.05", "2.56", "1.21", "34.35", "9", "9 (9)", "11", "44"],
    ]
    st.append(table_block("A1", "AF3 10모델 전체 표 (원시 출력에서 재계산)", make_table(rows, [24, 12, 18, 18, 20, 20, 20, 20, 22, 30, 22, 22, 22, 22, 22, 20, 20, 20, 20, 25, 14, 30, 16, 18], font_size=5.8, leading=7.9, pad_lr=1.8)))
    st.append(P(
        "<code>has_clash</code> = 10모델 모두 0.0; <code>fraction_disordered</code> 0.00–0.02; <code>ranking_score</code> 설계 0.76–0.79, 셔플 0.71–0.79. "
        "레지스터 스캔(평균 최소거리 Å; 코드 일치): 설계 k=−1 9.55–11.26(6/10) · <b>k=0 5.97–7.79(11/11)</b> · <b>k=+1 3.39–4.33(7/10)</b> · k=+2 5.65–8.42(4/9); "
        "셔플 k=−1 5.02–9.24(5/10) · k=0 3.62–5.79(4/11) · k=+1 3.26–10.11(4/10) · k=+2 8.61–15.88(1/9).", "note"))

    # ================= 부록 B : verdict =================
    st.extend(h1("부록 B", "주장별 판정"))
    t_verdict = [
        ["주장 [1]", "이 패키지가 시험한 것", "결과", "판정"],
        ["N-말단 도메인은 class III cyclase fold (2W01 TM 0.76)", "AFDB 모델 · TM-align · 템플릿 기록 · PF00211", "TM 0.759/0.776; 템플릿 전부 PPR; PF00211 무신호(2.33 bits)", "<b>확인</b> (fold 수준)"],
        ["Arg이 전이상태 Asn을 대체; 촉매 6자리", "2W01 구조 정렬 매핑", "3/4: D/D·K…D·R(N569 자리)·R573·K608; Cryosericum I140", "<b>확인</b> (부분집합)"],
        ["PPR 코드 N/D/S/T", "4M59 접촉 보정 PF13041 열", "22/22 · 22/22 · 8/8 · 6/6; Cryosericum 15/18", "<b>확인</b>"],
        ["융합 + 11-repeat가 코드 예측 RNA 5′-UCUUAAAAAUC-3′를 코드대로 결합", "AF3 2작업×5모델(설계 vs 셔플 RNA, ATP/Mg 포함)", "설계 RNA 인터페이스 5/5 우세(pair ipTM 0.90–0.92 vs 0.82–0.87; PAE 1.05–1.12 vs 1.75–2.91 Å; pLDDT 79–82 vs 71–77) — <b>그러나</b> 셔플도 같은 홈(0.82–0.87), 전체 ipTM 동률(셔플 m0 0.79), 레지스터 k=+1, 염기 접촉은 스태킹 → 코드 특이성 <b>미입증</b>", "<b>약함 / 미입증</b>"],
        ["ATP/Mg이 cyclase 자리에 결합", "AF3 ATP+2 Mg, 촉매 잔기 거리", "ATP–Mg1 1.91–3.43 Å, ATP–Mg2 1.57–2.42 Å; D28·D74 배위 1.50–2.50 Å; RNA와 30.8–34.4 Å", "<b>지지</b> (구조 적합성)"],
        ["RNA 결합 / cyclase 활성", "— (미시험)", "in vitro 미검증", "<b>미검증</b>"],
        ["메타게놈 통계(105 대표·96 %·P=0.0007·dN/dS·27-repeat)", "— (데이터 비공개)", "—", "<b>[미확인]</b>"],
        ["원문 인용 UniProt", "UniProt REST 2026-12-27", "3/5 DELETED(UniParc ID 제시)", "신규 관찰"],
        ["선행 독립 감사", "Zenodo·GitHub·Europe PMC·PostPrint·캐시 웹", "0팀(X 미검색)", "<b>0팀</b> (우선권 주장 아님)"],
    ]
    st.append(table_block("B1", "주장별 판정 요약", make_table(t_verdict, [104, 92, 228, 79], font_size=6.5, leading=8.8)))

    # ================= 부록 C : glossary =================
    st.extend(h1("부록 C", "용어"))
    gloss = [
        ["용어", "정의"],
        ["PPR 코드", "repeat당 코드 잔기 2개(position 6·1′)가 뉴클레오타이드를 규정: ND→U, NN→C/U, SN→A, TN→A (Barkan 2012)."],
        ["pos6 / pos1′", "PF13041 HMM 열(state 7·state 37)을 4M59 PPR10–RNA 접촉으로 보정한 코드 위치. A0A7G9Z1B8 쌍은 27잔기 간격(262/289 … 582/609)."],
        ["class III cyclase fold", "2W01 Cya2(201 aa)의 adenylyl/guanylyl cyclase fold; TM-align 참조."],
        ["TM-score", "0–1 구조 유사도(Cα), >0.5면 같은 fold. 후보 길이 정규화 · 참조 길이 정규화 병기."],
        ["체인 귀속", "A = 단백질(752 aa) · B = ATP(31 heavy atoms = 31 tokens) · C = Mg1 · D = Mg2 · E = RNA(11 nt = 11 tokens) — 출력 mmCIF label_asym_id와 full-data 토큰 수로 확인."],
        ["chain-pair ipTM", "AF3 체인 쌍 인터페이스 신뢰도(<code>chain_pair_iptm[i][j]</code>)."],
        ["chain_pair_pae_min", "두 체인 사이 최소 예측 정렬 오차(Å); «행 i → 열 j»로 표기."],
        ["레지스터 스캔", "뉴클레오타이드 i와 repeat i+k 코드 쌍의 최소거리; k=0이 설계 레지스터(뉴클레오타이드 i ↔ repeat i)."],
        ["pos1′+2 스태킹", "pos1′ 뒤 2번째 소수성 잔기(F/V: 291·323·355·387·419·451·483·515·547·579·611)가 AF3 모델에서 염기를 스태킹."],
        ["sub-2 Å 접촉", "RNA–단백질 중원자 최소 거리가 2 Å 미만인 접촉; 10모델 중 9모델에 존재(AF3 has_clash는 0.0)."],
        ["[확인] / [미확인]", "이 감사에서 직접 재계산·확인 / 데이터 비공개·미검색으로 재현하지 못함."],
    ]
    st.append(make_table(gloss, [88, 415], font_size=6.5, leading=8.8))

    st.append(Spacer(1, 6))
    st.append(P(
        f"<b>문서 최종 업데이트: {UPDATE_TS}.</b> 본 보고서의 모든 수치는 2026-12-27(KST) 공개 데이터 응답과 AlphaFold Server 실측 2건"
        "(A0A7G9Z1B8(752 aa)+RNA11 5′-UCUUAAAAAUC-3′+ATP+2 Mg<super>2+</super>, seed 145002; +셔플 RNA11 5′-AAUAUCUAACU-3′+ATP+2 Mg<super>2+</super>, seed 145003; 각 5모델=10모델)에 한정된다. "
        "습식 실험 검증 전 단계의 계산 프리프린트(로컬 패키지, 미투고 · DOI pending)이며, 모든 수치는 <code>scripts/01_analyze_af3_10models.py</code>로 재계산 가능하다. "
        "AF3 Server 출력은 AlphaFold Server Output Terms of Use 적용을 받는다. 의료·임상 조언이 아니다.", "note"))

    return st


def main():
    story = build_story()
    doc = PaperDoc(OUT_PDF)
    doc.multiBuild(story)
    if os.path.exists(OUT_PDF):
        shutil.copyfile(OUT_PDF, PKG_PDF)
    try:
        import fitz
        d = fitz.open(OUT_PDF)
        n = d.page_count
        d.close()
    except Exception:
        n = -1
    print("built", OUT_PDF, os.path.getsize(OUT_PDF), "pages", n, "updated", UPDATE_TS)
    print("copied", PKG_PDF, os.path.getsize(PKG_PDF) if os.path.exists(PKG_PDF) else "-")


if __name__ == "__main__":
    main()
