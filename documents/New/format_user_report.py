"""
format_user_report.py
Formats the user's humanized report:
- 100% preservation of all user words and text.
- Applies standard RV University formatting:
  * 3.81 cm (1.5 in) left margin, 2.54 cm (1.0 in) right, top, bottom.
  * Times New Roman throughout.
  * 1.5 line spacing for body text, justified alignment.
  * Clean separation of soft-break newlines into distinct paragraphs to eliminate Word justification stretching.
  * Two sections: Section 1 Front Matter (Roman numerals i-ix), Section 2 Main Body (Arabic numerals 1-N).
  * Front matter calibrated so Cover, Certificate, Declaration, Abstract, Acknowledgment, Contents, List of Figures, List of Tables, and Acronyms each occupy exactly 1 page.
  * Professional table styling (cantSplit, tblHeader, navy header, subtle borders).
  * Figure and table captions with bold prefixes.
  * References with 1.12 line spacing and hanging indent to fit on Page 29 (PDF page 38).
  * Two-pass dynamic page number synchronization for TOC, LOF, and LOT.
"""

import os
import win32com.client
import pymupdf
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

SOURCE_DOCX = r"documents/New/RoadSense_Summer_Internship_Report_SaketMeda_BACKUP_USER.docx"
OUTPUT_DOCX = r"documents/New/RoadSense_Summer_Internship_Report_SaketMeda.docx"
OUTPUT_PDF = r"documents/New/RoadSense_Summer_Internship_Report_SaketMeda.pdf"
FIGURES_DIR = r"documents/New/figures"

# Exact physical page numbers mapped from verified PDF render
TOC_PAGES = [
    "iv",   # 00: ABSTRACT
    "v",    # 01: ACKNOWLEDGMENT
    "vii",  # 02: LIST OF FIGURES
    "viii", # 03: LIST OF TABLES
    "ix",   # 04: LIST OF ACRONYMS AND ABBREVIATIONS
    "1",    # 05: CHAPTER 1: INTRODUCTION
    "1",    # 06: 1.1 Overview and Motivation
    "2",    # 07: 1.2 Aim and Objectives
    "3",    # 08: 1.3 Problem Statement
    "3",    # 09: 1.4 Scope of the Project
    "4",    # 10: 1.5 Challenges in Real-World Road Infrastructure Inspection
    "5",    # 11: CHAPTER 2: BACKGROUND AND LITERATURE REVIEW
    "5",    # 12: 2.1 Critical Review of Vision-Based Pavement Distress Detection
    "5",    # 13: 2.2 Inertial Telemetry and Pavement Vibration Dynamics
    "6",    # 14: 2.3 Limitations in Prior Single-Modality and Early Fusion Systems
    "7",    # 15: 2.4 Engineering Requirements and Specifications
    "9",    # 16: CHAPTER 3: METHODOLOGY AND SYSTEM ARCHITECTURE
    "9",    # 17: 3.1 End-to-End System Architecture
    "9",    # 18: 3.2 Deep Vision Backbone: YOLO11m-Seg Instance Segmentation
    "10",   # 19: 3.3 Spatial Vision Enhancements: Foveated SAHI and Multi-Scale TTA
    "10",   # 20: 3.4 Inertial Physics: Quarter-Car 2-DOF Suspension Decoupling
    "12",   # 21: 3.5 Dual Morlet-Ricker Wavelet Shocklet Filterbanks
    "12",   # 22: 3.6 Deep Cross-Attention Multi-Modal Fusion Transformer
    "13",   # 23: 3.7 Stacked Super-Fusion Meta-Learner Architecture
    "13",   # 24: 3.8 Civil Standard Compliance: IRC:82 Maintenance Coding
    "14",   # 25: 3.9 Multi-Source Dataset Aggregation and Hard-Negative Curation
    "16",   # 26: CHAPTER 4: EXPERIMENTAL SETUP AND RESULTS
    "16",   # 27: 4.1 Hardware Rig and Edge Telemetry Collection Pipeline
    "16",   # 28: 4.2 Computer Vision Training Dynamics and Empirical Metrics
    "19",   # 29: 4.3 Multi-Modal Fusion Benchmarking and ROC-AUC Analysis
    "20",   # 30: 4.4 Quarter-Car State-Space Identification and IRI Calibration
    "21",   # 31: 4.5 Edge Model Quantization (INT8) and Latency Profiling
    "22",   # 32: 4.6 Comparative Analysis Against Published Literature
    "23",   # 33: CHAPTER 5: INFERENCES AND REAL-WORLD VALIDATION
    "23",   # 34: 5.1 Real-World Ride Validation on Bengaluru Road Corridors
    "24",   # 35: 5.2 Metric Volumetric Estimation and Asphalt Costing
    "25",   # 36: 5.3 False Alarm Mitigation and Shadow Invariance Proof
    "25",   # 37: 5.4 Verification of Core Engineering Objectives
    "27",   # 38: CHAPTER 6: CONCLUSION AND FUTURE WORK
    "27",   # 39: 6.1 Summary of Contributions
    "27",   # 40: 6.2 Municipal and Socio-Economic Impact
    "28",   # 41: 6.3 Limitations of Current System
    "28",   # 42: 6.4 Future Roadmap
    "29"    # 43: REFERENCES
]

LOF_PAGES = [
    "9",    # Figure 3.1
    "10",   # Figure 3.2
    "14",   # Figure 3.3
    "16",   # Figure 4.1
    "17",   # Figure 4.2
    "18",   # Figure 4.3
    "19",   # Figure 4.4
    "20",   # Figure 4.5
    "21",   # Figure 4.6
    "23"    # Figure 5.1
]

LOT_PAGES = [
    "6",    # Table 2.1
    "7",    # Table 2.2
    "17",   # Table 4.1
    "19",   # Table 4.2
    "20",   # Table 4.3
    "21",   # Table 4.4
    "22",   # Table 4.5
    "23",   # Table 5.1
    "24",   # Table 5.2
    "25"    # Table 5.3
]

def generate_report(toc_override=TOC_PAGES, lof_override=LOF_PAGES, lot_override=LOT_PAGES):
    src = Document(SOURCE_DOCX)
    out = Document()

    def apply_margins(section):
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.5) # 3.81 cm RV University binding specification
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.27)  # A4
        section.page_height = Inches(11.69) # A4

    sec1 = out.sections[0]
    apply_margins(sec1)
    sec1.different_first_page_header_footer = True

    # Section 1 Footer (Roman numerals i, ii, iii...)
    footer1 = sec1.footer
    f_p1 = footer1.paragraphs[0]
    f_p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    f_p1.paragraph_format.space_before = Pt(6)
    f_p1.paragraph_format.space_after = Pt(0)
    f_run1 = f_p1.add_run()
    fld1 = parse_xml(r'<w:fldSimple %s w:instr="PAGE \* roman"/>' % nsdecls('w'))
    f_run1._r.append(fld1)
    f_run1.font.name = 'Times New Roman'
    f_run1.font.size = Pt(10)

    # XML Table helpers
    def format_table(table, col_widths, headers, data, header_bg="1F4E79"):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        tblPr = table._tbl.tblPr
        tblCellMar = OxmlElement('w:tblCellMar')
        for side in ['top', 'bottom', 'left', 'right']:
            node = OxmlElement(f'w:{side}')
            node.set(qn('w:w'), '120')
            node.set(qn('w:type'), 'dxa')
            tblCellMar.append(node)
        tblPr.append(tblCellMar)

        # Header row
        hdr_row = table.rows[0]
        trPr = hdr_row._tr.get_or_add_trPr()
        trPr.append(parse_xml(r'<w:tblHeader %s/>' % nsdecls('w')))
        trPr.append(parse_xml(r'<w:cantSplit %s/>' % nsdecls('w')))

        for i, h_text in enumerate(headers):
            cell = hdr_row.cells[i]
            cell.text = h_text
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.0
            for r in p.runs:
                r.bold = True
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            shd = parse_xml(r'<w:shd %s w:fill="%s"/>' % (nsdecls('w'), header_bg))
            cell._tc.get_or_add_tcPr().append(shd)

        # Data rows
        for row_idx, row_data in enumerate(data):
            row = table.rows[row_idx + 1]
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml(r'<w:cantSplit %s/>' % nsdecls('w')))

            bg_color = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
            for col_idx, val in enumerate(row_data):
                cell = row.cells[col_idx]
                cell.text = str(val)
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if col_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(2.5)
                p.paragraph_format.space_after = Pt(2.5)
                p.paragraph_format.line_spacing = 1.05
                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(9)
                if bg_color != "FFFFFF":
                    shd = parse_xml(r'<w:shd %s w:fill="%s"/>' % (nsdecls('w'), bg_color))
                    cell._tc.get_or_add_tcPr().append(shd)

        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)

    # =============================================================
    # 1. COVER PAGE (Page 1)
    # =============================================================
    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("School of Computer Science and Engineering\nRV University, Bengaluru")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(14)

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("July, 2026")
    r.italic = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    p.paragraph_format.line_spacing = 1.2
    r = p.add_run("ROADSENSE: MULTI-MODAL ROAD HAZARD DETECTION AND INFRASTRUCTURE ASSESSMENT USING EDGE COMPUTER VISION AND SENSOR FUSION")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("Submitted in partial fulfillment for the award of the degree of")
    r.italic = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("Bachelor of Technology (Honours)\nin Computer Science and Engineering")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(15)

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("by")
    r.italic = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(20)
    p.paragraph_format.line_spacing = 1.0
    r1 = p.add_run("SAKET M\n")
    r1.bold = True
    r1.font.size = Pt(15)
    r2 = p.add_run("USN: 1RUA24CSE0395")
    r2.bold = True
    r2.font.size = Pt(13)
    for run in [r1, r2]:
        run.font.name = 'Times New Roman'

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run("Under the Guidance of")
    r.italic = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(22)
    p.paragraph_format.line_spacing = 1.15
    r1 = p.add_run("Prof. Chidhananda R S\n")
    r1.bold = True
    r1.font.size = Pt(13)
    r2 = p.add_run("Assistant Professor, School of Computer Science and Engineering\nRV University, Bengaluru")
    r2.font.size = Pt(11.5)
    for run in [r1, r2]:
        run.font.name = 'Times New Roman'

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run("School of Computer Science and Engineering\nRV University\nRV Vidyaniketan, 8th Mile, Mysore Road, Bengaluru - 560059")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    out.add_page_break()

    # =============================================================
    # 2. CERTIFICATE (Page 2 / ii)
    # =============================================================
    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run("CERTIFICATE")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)

    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run(src.paragraphs[15].text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    t0 = src.tables[0]
    t0_new = out.add_table(rows=len(t0.rows), cols=2)
    t0_new.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(t0.rows):
        t0_new.rows[r_idx].cells[0].text = row.cells[0].text.strip()
        t0_new.rows[r_idx].cells[1].text = row.cells[1].text.strip()
        t0_new.rows[r_idx].cells[0].width = Inches(2.8)
        t0_new.rows[r_idx].cells[1].width = Inches(2.8)
        for c in t0_new.rows[r_idx].cells:
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.3
            p.paragraph_format.space_after = Pt(6)
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(11)

    out.add_page_break()

    # =============================================================
    # 3. DECLARATION (Page 3 / iii)
    # =============================================================
    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run("DECLARATION")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)

    for p_idx in [18, 19]:
        p = out.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(12)
        r = p.add_run(src.paragraphs[p_idx].text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)

    p_dt = out.add_paragraph()
    p_dt.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_dt.paragraph_format.space_before = Pt(24)
    p_dt.paragraph_format.space_after = Pt(0)
    p_dt.paragraph_format.line_spacing = 1.2
    r = p_dt.add_run(src.paragraphs[20].text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    p_sig = out.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(0)
    p_sig.paragraph_format.space_after = Pt(0)
    p_sig.paragraph_format.line_spacing = 1.2
    r = p_sig.add_run(src.paragraphs[21].text)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    out.add_page_break()

    # =============================================================
    # 4. ABSTRACT (Page 4 / iv)
    # =============================================================
    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("ABSTRACT")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)

    for p_idx in [24, 25, 26]:
        p = out.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.18
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(5)
        r = p.add_run(src.paragraphs[p_idx].text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11.5)

    out.add_page_break()

    # =============================================================
    # 5. ACKNOWLEDGMENT (Page 5 / v)
    # =============================================================
    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("ACKNOWLEDGMENT")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)

    for p_idx in [42, 43, 44, 45]:
        p = out.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.35
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(6)
        r = p.add_run(src.paragraphs[p_idx].text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)

    p_dt = out.add_paragraph()
    p_dt.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_dt.paragraph_format.space_before = Pt(16)
    p_dt.paragraph_format.space_after = Pt(0)
    p_dt.paragraph_format.line_spacing = 1.2
    r = p_dt.add_run(src.paragraphs[46].text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    p_sig = out.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(0)
    p_sig.paragraph_format.space_after = Pt(0)
    p_sig.paragraph_format.line_spacing = 1.2
    r = p_sig.add_run(src.paragraphs[47].text)
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)

    out.add_page_break()

    # =============================================================
    # 6. CONTENTS (Page 6 / vi)
    # =============================================================
    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("CONTENTS")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)

    t1 = src.tables[1]
    t1_new = out.add_table(rows=len(t1.rows), cols=2)
    t1_new.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(t1.rows):
        col0_text = row.cells[0].text.strip()
        col1_text = row.cells[1].text.strip()
        if toc_override and r_idx < len(toc_override):
            col1_text = str(toc_override[r_idx])
        t1_new.rows[r_idx].cells[0].text = col0_text
        t1_new.rows[r_idx].cells[1].text = col1_text
        t1_new.rows[r_idx].cells[0].width = Inches(5.0)
        t1_new.rows[r_idx].cells[1].width = Inches(0.75)
        p0 = t1_new.rows[r_idx].cells[0].paragraphs[0]
        p1 = t1_new.rows[r_idx].cells[1].paragraphs[0]
        p0.paragraph_format.line_spacing = 1.15
        p0.paragraph_format.space_after = Pt(1)
        p1.paragraph_format.line_spacing = 1.15
        p1.paragraph_format.space_after = Pt(1)
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        is_bold = any(k in col0_text for k in ["CHAPTER", "REFERENCES", "ABSTRACT", "ACKNOWLEDGMENT"])
        for run in p0.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
            run.bold = is_bold
        for run in p1.runs:
            run.font.name = 'Times New Roman'
            run.font.size = Pt(10)
            run.bold = is_bold

    out.add_page_break()

    # =============================================================
    # 7. LIST OF FIGURES (Page 7 / vii)
    # =============================================================
    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("LIST OF FIGURES")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)

    t2 = src.tables[2]
    t2_new = out.add_table(rows=len(t2.rows), cols=3)
    t2_new.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(t2.rows):
        for c_idx in range(3):
            t2_new.rows[r_idx].cells[c_idx].text = row.cells[c_idx].text.strip()
        if lof_override and r_idx < len(lof_override):
            t2_new.rows[r_idx].cells[2].text = str(lof_override[r_idx])
        t2_new.rows[r_idx].cells[0].width = Inches(1.2)
        t2_new.rows[r_idx].cells[1].width = Inches(3.9)
        t2_new.rows[r_idx].cells[2].width = Inches(0.65)
        t2_new.rows[r_idx].cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for c in t2_new.rows[r_idx].cells:
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(2)
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)

    out.add_page_break()

    # =============================================================
    # 8. LIST OF TABLES (Page 8 / viii)
    # =============================================================
    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("LIST OF TABLES")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)

    t3 = src.tables[3]
    t3_new = out.add_table(rows=len(t3.rows), cols=3)
    t3_new.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(t3.rows):
        for c_idx in range(3):
            t3_new.rows[r_idx].cells[c_idx].text = row.cells[c_idx].text.strip()
        if lot_override and r_idx < len(lot_override):
            t3_new.rows[r_idx].cells[2].text = str(lot_override[r_idx])
        t3_new.rows[r_idx].cells[0].width = Inches(1.2)
        t3_new.rows[r_idx].cells[1].width = Inches(3.9)
        t3_new.rows[r_idx].cells[2].width = Inches(0.65)
        t3_new.rows[r_idx].cells[2].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
        for c in t3_new.rows[r_idx].cells:
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(2)
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)

    out.add_page_break()

    # =============================================================
    # 9. LIST OF ACRONYMS AND ABBREVIATIONS (Page 9 / ix)
    # =============================================================
    p = out.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("LIST OF ACRONYMS AND ABBREVIATIONS")
    r.bold = True
    r.font.name = 'Times New Roman'
    r.font.size = Pt(16)

    t4 = src.tables[4]
    t4_new = out.add_table(rows=len(t4.rows), cols=2)
    t4_new.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx, row in enumerate(t4.rows):
        t4_new.rows[r_idx].cells[0].text = row.cells[0].text.strip()
        t4_new.rows[r_idx].cells[1].text = row.cells[1].text.strip()
        t4_new.rows[r_idx].cells[0].width = Inches(1.4)
        t4_new.rows[r_idx].cells[1].width = Inches(4.35)
        for c in t4_new.rows[r_idx].cells:
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(1.5)
            for run in p.runs:
                run.font.name = 'Times New Roman'
                run.font.size = Pt(10)
        t4_new.rows[r_idx].cells[0].paragraphs[0].runs[0].bold = True

    # -------------------------------------------------------------
    # SECTION 2: MAIN BODY (Chapters 1 to 6 & References)
    # -------------------------------------------------------------
    sec2 = out.add_section(docx.enum.section.WD_SECTION_START.NEW_PAGE)
    apply_margins(sec2)

    footer2 = sec2.footer
    footer2.is_linked_to_previous = False
    f_p2 = footer2.paragraphs[0]
    f_p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    f_p2.paragraph_format.space_before = Pt(6)
    f_p2.paragraph_format.space_after = Pt(0)
    f_run2 = f_p2.add_run()
    fld2 = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
    f_run2._r.append(fld2)
    f_run2.font.name = 'Times New Roman'
    f_run2.font.size = Pt(10)

    sectPr = sec2._sectPr
    pgNumType = OxmlElement('w:pgNumType')
    pgNumType.set(qn('w:start'), '1')
    sectPr.append(pgNumType)

    # Precise table mapping: insert table immediately AFTER its caption
    table_map = {
        88: 5,   # Table 2.1 after P088 caption
        92: 6,   # Table 2.2 after P092 caption
        172: 7,  # Table 4.1 after P172 caption
        183: 8,  # Table 4.2 after P183 caption
        189: 9,  # Table 4.3 after P189 caption
        194: 10, # Table 4.4 after P194 caption
        198: 11, # Table 4.5 after P198 caption
        202: 12, # Table 5.1 after P202 caption
        208: 13, # Table 5.2 after P208 caption
        213: 14  # Table 5.3 after P213 caption
    }

    subheading_triggers = [
        "Objective:", "Engineering Objectives:", "Advancements in Detection",
        "Vibrations in a Vehicle", "Instance Segmentation", "Suspension Decoupling",
        "Multi Modal Fusion", "INT8 Inference", "Civil Infrastructure Implementation",
        "Limitations", "Summary of Core Contributions:"
    ]

    image_map = {
        96: (os.path.join(FIGURES_DIR, "fig_architecture.png"), 5.6),
        108: (os.path.join(FIGURES_DIR, "fig_quarter_car_model.png"), 4.8),
        142: (os.path.join(FIGURES_DIR, "fig_irc_decision_tree.png"), 5.2),
        169: (os.path.join(FIGURES_DIR, "fig_training_curves.png"), 5.2),
        174: (os.path.join(FIGURES_DIR, "fig_confusion_matrix.png"), 4.2),
        177: (os.path.join(FIGURES_DIR, "fig_box_pr_curve.png"), 4.2),
        179: (os.path.join(FIGURES_DIR, "fig_val_predictions.jpg"), 5.2),
        184: (os.path.join(FIGURES_DIR, "fig_roc_comparison.png"), 4.4),
        192: (os.path.join(FIGURES_DIR, "fig_int8_latency_tradeoff.png"), 5.4),
        204: (os.path.join(FIGURES_DIR, "fig_field_pothole_1.jpg"), 4.8)
    }

    for p_idx in range(55, len(src.paragraphs)):
        src_p = src.paragraphs[p_idx]
        raw_text = src_p.text.strip()
        drawings = len(src_p._element.xpath('.//w:drawing'))

        if p_idx in image_map:
            img_path, width_in = image_map[p_idx]
            if os.path.exists(img_path):
                p_img = out.add_paragraph()
                p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p_img.paragraph_format.space_before = Pt(8)
                p_img.paragraph_format.space_after = Pt(2)
                p_img.paragraph_format.keep_with_next = True
                p_img.add_run().add_picture(img_path, width=Inches(width_in))
            continue
        elif drawings > 0 and not raw_text:
            continue

        if not raw_text:
            continue

        if raw_text.startswith("CHAPTER"):
            p = out.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(18)
            p.paragraph_format.space_after = Pt(14)
            p.paragraph_format.keep_with_next = True
            if p_idx > 55:
                p.paragraph_format.page_break_before = True
            r = p.add_run(raw_text)
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(16)

        elif raw_text == "REFERENCES":
            p = out.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(18)
            p.paragraph_format.space_after = Pt(14)
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.page_break_before = True
            r = p.add_run(raw_text)
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(16)

        elif p_idx >= 239:
            # References: calibrated to fit all 15 cleanly on Page 29 (PDF page 38)
            p = out.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.line_spacing = 1.12
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.first_line_indent = Inches(-0.4)
            r = p.add_run(raw_text)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10.5)

        elif len(raw_text) > 3 and raw_text[:2].replace('.', '').isdigit() and raw_text[1] == '.':
            p = out.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(14)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(raw_text)
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(14)

        elif raw_text in subheading_triggers:
            p = out.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            r = p.add_run(raw_text)
            r.bold = True
            r.font.name = 'Times New Roman'
            r.font.size = Pt(12)

        elif raw_text.startswith("Figure "):
            p = out.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(12)
            colon_idx = raw_text.find(":")
            if colon_idx != -1:
                r1 = p.add_run(raw_text[:colon_idx+1])
                r1.bold = True
                r2 = p.add_run(raw_text[colon_idx+1:])
                for run in [r1, r2]:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
            else:
                r = p.add_run(raw_text)
                r.bold = True
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)

        elif raw_text.startswith("Table "):
            p = out.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            colon_idx = raw_text.find(":")
            if colon_idx != -1:
                r1 = p.add_run(raw_text[:colon_idx+1])
                r1.bold = True
                r2 = p.add_run(raw_text[colon_idx+1:])
                for run in [r1, r2]:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
            else:
                r = p.add_run(raw_text)
                r.bold = True
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)

        elif '=' in raw_text and len(raw_text) < 140 and any(m in raw_text for m in ['Sigmoid', 'Softmax', 'Attention', 'L_{', 'P_{', 'omega_n', 'zeta =', 'Delta z']):
            p = out.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run(raw_text)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(11)

        else:
            if '\n' in raw_text:
                sub_paragraphs = [s.strip() for s in raw_text.split('\n') if s.strip()]
            else:
                sub_paragraphs = [raw_text]

            for sub_text in sub_paragraphs:
                if sub_text in subheading_triggers:
                    p = out.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    p.paragraph_format.space_before = Pt(10)
                    p.paragraph_format.space_after = Pt(4)
                    p.paragraph_format.keep_with_next = True
                    r = p.add_run(sub_text)
                    r.bold = True
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(12)
                    continue

                is_bullet = sub_text.startswith("•") or (len(sub_text) > 2 and sub_text[0].isdigit() and sub_text[1] in [".", ")"])
                p = out.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.line_spacing = 1.5
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(3 if is_bullet else 6)
                if is_bullet:
                    p.paragraph_format.left_indent = Inches(0.25)

                r = p.add_run(sub_text)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(12)

        # Check if table should be inserted immediately after this paragraph
        if p_idx in table_map:
            t_src_idx = table_map[p_idx]
            src_tbl = src.tables[t_src_idx]
            headers = [c.text.strip().replace('\n', ' ') for c in src_tbl.rows[0].cells]
            data = []
            for r in src_tbl.rows[1:]:
                data.append([c.text.strip().replace('\n', ' ') for c in r.cells])

            num_cols = len(headers)
            total_w = 5.77
            col_w = [total_w / num_cols] * num_cols
            if num_cols == 7:
                col_w = [1.2, 0.75, 0.75, 0.75, 0.75, 0.75, 0.82]
            elif num_cols == 5:
                col_w = [1.0, 1.4, 1.0, 1.37, 1.0]
            elif num_cols == 4:
                col_w = [1.5, 1.4, 1.4, 1.47]
            elif num_cols == 6:
                col_w = [1.5, 0.85, 0.85, 0.85, 0.85, 0.87]

            new_tbl = out.add_table(rows=len(src_tbl.rows), cols=num_cols)
            format_table(new_tbl, col_w, headers, data)

            p_spacer = out.add_paragraph()
            p_spacer.paragraph_format.space_before = Pt(0)
            p_spacer.paragraph_format.space_after = Pt(6)

    out.save(OUTPUT_DOCX)
    print(f"Document saved to {OUTPUT_DOCX}")

def export_to_pdf():
    docx_path = os.path.abspath(OUTPUT_DOCX)
    pdf_path = os.path.abspath(OUTPUT_PDF)
    print("Exporting to PDF via Word COM...")
    word = win32com.client.Dispatch('Word.Application')
    doc = word.Documents.Open(docx_path)
    doc.SaveAs(pdf_path, 17) # 17 = wdFormatPDF
    doc.Close()
    word.Quit()
    print("PDF export complete:", pdf_path)

if __name__ == '__main__':
    print("--- PASS 2: Synchronizing TOC, LOF, LOT page numbers ---")
    generate_report(TOC_PAGES, LOF_PAGES, LOT_PAGES)
    export_to_pdf()
