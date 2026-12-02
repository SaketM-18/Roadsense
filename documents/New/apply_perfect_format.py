import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import win32com.client
import pythoncom
import pymupdf

def run_formatting():
    # Source is the user's latest humanized report
    backup_path = os.path.abspath('archive/backups/RoadSense_Summer_Internship_Report_SaketMeda_USER_HUMANIZED_1454.docx')
    doc_path = os.path.abspath('documents/New/RoadSense_Summer_Internship_Report_SaketMeda.docx')
    
    # Reload from user's pristine humanized backup to start fresh
    doc = Document(backup_path)

    # 1. Page Margins (RV University Specification)
    for s_idx, sec in enumerate(doc.sections):
        sec.top_margin = Inches(1.0)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(1.5) # 3.81 cm
        sec.right_margin = Inches(1.0)
        sec.page_width = Inches(8.27)
        sec.page_height = Inches(11.69)
        if s_idx == 0:
            sec.different_first_page_header_footer = True

    # 2. Separate drawing from P207 if present
    p207 = doc.paragraphs[207]
    for r_idx, r in enumerate(p207.runs):
        drawings = r._element.xpath('.//w:drawing')
        if drawings:
            drawing_elem = drawings[0]
            new_p_elem = parse_xml(r'<w:p %s><w:pPr><w:jc w:val="center"/><w:spacing w:before="60" w:after="60"/><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/></w:rPr></w:pPr><w:r></w:r></w:p>' % nsdecls('w'))
            new_p_elem.xpath('.//w:r')[0].append(drawing_elem)
            p207._element.addnext(new_p_elem)
            print("Separated inline drawing from P207 into its own paragraph.")
            break

    doc.save(doc_path)
    doc = Document(doc_path)

    # 3. Format Paragraphs
    total_p = len(doc.paragraphs)
    print(f"Formatting {total_p} paragraphs...")

    in_ch1_bullets = False
    in_references = False

    for idx, p in enumerate(doc.paragraphs):
        text = p.text.strip()
        has_img = bool(p._element.xpath('.//a:blip'))
        has_br = bool(p._element.xpath('.//w:br[@w:type="page"]'))

        for r in p.runs:
            r.font.name = 'Times New Roman'

        if not text:
            if has_img:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(3)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.keep_with_next = True
            elif not has_br:
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.line_spacing = 1.0
            continue

        # Front Matter Specifics (P0 to P43)
        if idx <= 43:
            if idx in [14, 17, 23, 28, 36, 38, 40, 42]: # Headings
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(14)
                p.paragraph_format.space_after = Pt(14)
                p.paragraph_format.line_spacing = 1.15
                for r in p.runs:
                    r.font.size = Pt(16)
                    r.font.bold = True
            elif idx == 15: # Certificate body
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(28)
                p.paragraph_format.line_spacing = 1.5
                for r in p.runs:
                    r.font.size = Pt(12)
            elif idx in [18, 19]: # Declaration body
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(12)
                p.paragraph_format.line_spacing = 1.5
                for r in p.runs:
                    r.font.size = Pt(12)
            elif idx in [24, 25, 26]: # Abstract body
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(4)
                p.paragraph_format.line_spacing = 1.16
                for r in p.runs:
                    r.font.size = Pt(11.5)
            elif idx in [29, 30, 31, 32]: # Acknowledgment body
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(5)
                p.paragraph_format.line_spacing = 1.30
                for r in p.runs:
                    r.font.size = Pt(12)
            continue

        # Main Body (P44+)
        if text.startswith("CHAPTER 1"):
            in_ch1_bullets = True
        elif text.startswith("CHAPTER 2"):
            in_ch1_bullets = False
        elif text == "REFERENCES":
            in_references = True

        # Chapter Headings
        if text.startswith("CHAPTER") or text == "REFERENCES":
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(16)
            p.paragraph_format.space_after = Pt(10)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.keep_with_next = True
            for r in p.runs:
                r.font.size = Pt(16)
                r.font.bold = True

        # Section Headings (e.g. 1.1, 2.3, 5.4...)
        elif any(text.startswith(f"{c}.") for c in range(1, 10)) and len(text.split()[0]) <= 5 and not text.startswith("1. Morlet") and not text.startswith("2. Ricker"):
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(11)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.keep_with_next = True
            for r in p.runs:
                r.font.size = Pt(14)
                r.font.bold = True

        # Figure Captions
        elif text.startswith("Figure "):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.keep_with_next = True
            for r in p.runs:
                r.font.size = Pt(11)
                r.font.bold = True

        # Table Captions
        elif text.startswith("Table "):
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(7)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.keep_with_next = True
            for r in p.runs:
                r.font.size = Pt(11)
                r.font.bold = True

        # References Citations
        elif in_references and not text.startswith("CHAPTER") and not text == "REFERENCES":
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(2.0)
            p.paragraph_format.line_spacing = 1.08
            p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.first_line_indent = Inches(-0.4)
            for r in p.runs:
                r.font.size = Pt(10)
                r.font.bold = False

        # Subsection Headings / Sub-headings
        elif (len(text) < 45 and not text.endswith(".") and not text.endswith(":") and not any(c in text for c in [",", ";"]) and not text.startswith("•")):
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            sb = Pt(4) if in_ch1_bullets else Pt(6)
            sa = Pt(1.5)
            p.paragraph_format.space_before = sb
            p.paragraph_format.space_after = sa
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.keep_with_next = True
            for r in p.runs:
                r.font.size = Pt(12)
                r.font.bold = True

        # Bullets
        elif text.startswith("•") or text.startswith("-"):
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_before = Pt(1)
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.line_spacing = 1.20
            for r in p.runs:
                r.font.size = Pt(12)

        # Standard Body Paragraphs
        else:
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_before = Pt(0)
            if in_ch1_bullets:
                p.paragraph_format.space_after = Pt(3.5)
                p.paragraph_format.line_spacing = 1.38 # Calibrated so Chapter 1 fits perfectly on 4 pages
            else:
                p.paragraph_format.space_after = Pt(4.0)
                p.paragraph_format.line_spacing = 1.48 # Publication grade 1.5 line spacing
            for r in p.runs:
                r.font.size = Pt(12)

    # 4. Format Tables
    print(f"Formatting {len(doc.tables)} tables...")
    for t_idx in range(1, len(doc.tables)):
        tbl = doc.tables[t_idx]
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        is_front_matter_table = (t_idx <= 4)
        
        # Cell margins
        tblPr = tbl._tbl.tblPr
        for m in tblPr.xpath('w:tblCellMar'):
            tblPr.remove(m)
        tblCellMar = OxmlElement('w:tblCellMar')
        
        # Very tight margins for TOC (t1) and Acronyms (t4) to guarantee 1-page fit
        if t_idx == 1 or t_idx == 4:
            pad_v = '15' # 0.75 pt
            pad_h = '60' # 3 pt
        else:
            pad_v = '40' # 2 pt
            pad_h = '80' # 4 pt
            
        for side, dxa in [('top', pad_v), ('bottom', pad_v), ('left', pad_h), ('right', pad_h)]:
            node = OxmlElement(f'w:{side}')
            node.set(qn('w:w'), dxa)
            node.set(qn('w:type'), 'dxa')
            tblCellMar.append(node)
        tblPr.append(tblCellMar)

        # Header row (Row 0)
        hdr_row = tbl.rows[0]
        trPr = hdr_row._tr.get_or_add_trPr()
        trPr.append(parse_xml(r'<w:tblHeader %s/>' % nsdecls('w')))
        trPr.append(parse_xml(r'<w:cantSplit %s/>' % nsdecls('w')))
        
        for cell in hdr_row.cells:
            for p in cell.paragraphs:
                p.paragraph_format.space_before = Pt(1) if is_front_matter_table else Pt(3)
                p.paragraph_format.space_after = Pt(1) if is_front_matter_table else Pt(3)
                p.paragraph_format.line_spacing = 1.0
                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    if not is_front_matter_table:
                        r.font.size = Pt(9.5)
                        r.font.bold = True
                        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                    else:
                        r.font.size = Pt(9.5) if (t_idx == 1 or t_idx == 4) else Pt(10)
            if not is_front_matter_table:
                shd = parse_xml(r'<w:shd %s w:fill="1F4E79"/>' % nsdecls('w'))
                cell._tc.get_or_add_tcPr().append(shd)

        # Data rows
        for r_idx in range(1, len(tbl.rows)):
            row = tbl.rows[r_idx]
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml(r'<w:cantSplit %s/>' % nsdecls('w')))
            
            bg_color = "F8FAFC" if (r_idx % 2 == 1 and not is_front_matter_table) else "FFFFFF"
            for c_idx, cell in enumerate(row.cells):
                for p in cell.paragraphs:
                    if t_idx == 1: # Contents
                        p.paragraph_format.space_before = Pt(0)
                        p.paragraph_format.space_after = Pt(0.5)
                        p.paragraph_format.line_spacing = 1.0
                    elif t_idx == 4: # Acronyms
                        p.paragraph_format.space_before = Pt(0)
                        p.paragraph_format.space_after = Pt(0.5)
                        p.paragraph_format.line_spacing = 1.0
                    else:
                        p.paragraph_format.space_before = Pt(1.5)
                        p.paragraph_format.space_after = Pt(1.5)
                        p.paragraph_format.line_spacing = 1.05
                    for r in p.runs:
                        r.font.name = 'Times New Roman'
                        if not is_front_matter_table:
                            r.font.size = Pt(9)
                        else:
                            r.font.size = Pt(9.5) if t_idx == 1 else (Pt(9.0) if t_idx == 4 else Pt(10))
                if bg_color != "FFFFFF":
                    shd = parse_xml(r'<w:shd %s w:fill="%s"/>' % (nsdecls('w'), bg_color))
                    cell._tc.get_or_add_tcPr().append(shd)

    # 5. Calibrate Figure Heights
    print("Calibrating image extents...")
    height_map = {
        'Figure 3.1': (Inches(5.4), Inches(2.7)),
        'Figure 3.2': (Inches(4.4), Inches(2.5)),
        'Figure 3.3': (Inches(4.8), Inches(2.1)),
        'Figure 4.1': (Inches(4.8), Inches(1.4)),
        'Figure 4.2': (Inches(3.6), Inches(2.3)),
        'Figure 4.3': (Inches(3.6), Inches(2.2)),
        'Figure 4.4': (Inches(4.6), Inches(2.3)),
        'Figure 4.5': (Inches(4.0), Inches(2.4)),
        'Figure 4.6': (Inches(4.8), Inches(1.8)),
        'Figure 5.1': (Inches(4.2), Inches(3.2)),
    }

    for i, p in enumerate(doc.paragraphs):
        blips = p._element.xpath('.//a:blip')
        if blips:
            next_text = ""
            for next_i in range(i+1, min(i+4, len(doc.paragraphs))):
                if doc.paragraphs[next_i].text.strip():
                    next_text = doc.paragraphs[next_i].text.strip()
                    break
            
            for key, (w_in, h_in) in height_map.items():
                if key in next_text:
                    extents = p._element.xpath('.//wp:extent')
                    if extents:
                        cx = int(w_in.inches * 914400)
                        cy = int(h_in.inches * 914400)
                        extents[0].set('cx', str(cx))
                        extents[0].set('cy', str(cy))
                        print(f"Resized {key} to {w_in.inches:.1f}\" x {h_in.inches:.1f}\"")
                    break

    doc.save(doc_path)
    print(f"Saved formatted document to {doc_path}")

if __name__ == '__main__':
    run_formatting()
