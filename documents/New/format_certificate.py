import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import pymupdf
import win32com.client
import pythoncom

def set_cell_margins(cell, top=100, bottom=100, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def format_doc(input_path, output_path):
    doc = docx.Document(input_path)
    body = doc._element.body

    # Child 11: Logo paragraph
    p_logo = docx.text.paragraph.Paragraph(body[11], doc)
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_before = Pt(0)
    p_logo.paragraph_format.space_after = Pt(8)
    p_logo.paragraph_format.line_spacing = 1.0

    # Child 12: School / University address
    p_school = docx.text.paragraph.Paragraph(body[12], doc)
    p_school.text = ""  # clear existing runs
    p_school.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_school.paragraph_format.space_before = Pt(0)
    p_school.paragraph_format.space_after = Pt(4)
    p_school.paragraph_format.line_spacing = 1.15

    r1 = p_school.add_run("School of Computer Science and Engineering\n")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(14)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(15, 23, 42)

    r2 = p_school.add_run("RV University\n")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(12)
    r2.font.bold = True
    r2.font.color.rgb = RGBColor(31, 78, 121)

    r3 = p_school.add_run("RV Vidyaniketan, 8th Mile, Mysore Road, Bengaluru, Karnataka, India - 560059")
    r3.font.name = "Times New Roman"
    r3.font.size = Pt(10)
    r3.font.bold = False
    r3.font.color.rgb = RGBColor(71, 85, 105)

    # Child 13: Spacing paragraph (collapse to 0)
    p_space = docx.text.paragraph.Paragraph(body[13], doc)
    p_space.text = ""
    p_space.paragraph_format.space_before = Pt(0)
    p_space.paragraph_format.space_after = Pt(0)
    p_space.paragraph_format.line_spacing = 1.0

    # Child 14: CERTIFICATE title
    p_cert = docx.text.paragraph.Paragraph(body[14], doc)
    p_cert.text = ""
    p_cert.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cert.paragraph_format.space_before = Pt(22)
    p_cert.paragraph_format.space_after = Pt(22)
    p_cert.paragraph_format.line_spacing = 1.15

    r_cert = p_cert.add_run("CERTIFICATE")
    r_cert.font.name = "Times New Roman"
    r_cert.font.size = Pt(16)
    r_cert.font.bold = True
    r_cert.font.color.rgb = RGBColor(15, 23, 42)

    # Child 15: Body text
    p_body = docx.text.paragraph.Paragraph(body[15], doc)
    p_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_body.paragraph_format.space_before = Pt(0)
    p_body.paragraph_format.space_after = Pt(28)
    p_body.paragraph_format.line_spacing = 1.5

    for r in p_body.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.color.rgb = RGBColor(15, 23, 42)

    # Child 16: Table 0 (Signatures Table)
    tbl = docx.table.Table(body[16], doc)
    tbl.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
    tblPr = tbl._element.tblPr
    
    # Explicit borders = none
    borders = parse_xml(f'<w:tblBorders {nsdecls("w")}>\n'
                        f'  <w:top w:val="none"/>\n'
                        f'  <w:left w:val="none"/>\n'
                        f'  <w:bottom w:val="none"/>\n'
                        f'  <w:right w:val="none"/>\n'
                        f'  <w:insideH w:val="none"/>\n'
                        f'  <w:insideV w:val="none"/>\n'
                        f'</w:tblBorders>')
    for b in tblPr.xpath('w:tblBorders'):
        tblPr.remove(b)
    tblPr.append(borders)

    col_width_dxa = 4154
    col_width_in = Inches(2.885)

    tblGrid = tbl._element.tblGrid
    if tblGrid is not None:
        tblGrid.clear()
        for _ in range(2):
            col = parse_xml(f'<w:gridCol {nsdecls("w")} w:w="{col_width_dxa}"/>')
            tblGrid.append(col)

    # Row 0: Guide and Head of CIEn
    row0 = tbl.rows[0]
    trPr0 = row0._tr.get_or_add_trPr()
    trPr0.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    # Cell (0, 0): Guide
    c00 = row0.cells[0]
    c00.width = col_width_in
    set_cell_margins(c00, top=0, bottom=0, left=72, right=72)
    for p in c00.paragraphs:
        p._element.getparent().remove(p._element)

    p_sign_space_g = c00.add_paragraph()
    p_sign_space_g.paragraph_format.space_before = Pt(0)
    p_sign_space_g.paragraph_format.space_after = Pt(36)
    p_sign_space_g.paragraph_format.line_spacing = 1.0

    p_g_name = c00.add_paragraph()
    p_g_name.paragraph_format.space_before = Pt(0)
    p_g_name.paragraph_format.space_after = Pt(2)
    p_g_name.paragraph_format.line_spacing = 1.15
    r = p_g_name.add_run("Prof. Chidhananda R S")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 23, 42)

    p_g_desig = c00.add_paragraph()
    p_g_desig.paragraph_format.space_before = Pt(0)
    p_g_desig.paragraph_format.space_after = Pt(1)
    p_g_desig.paragraph_format.line_spacing = 1.15
    r = p_g_desig.add_run("Guide")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True
    r.font.italic = True
    r.font.color.rgb = RGBColor(31, 78, 121)

    p_g_title = c00.add_paragraph()
    p_g_title.paragraph_format.space_before = Pt(0)
    p_g_title.paragraph_format.space_after = Pt(1)
    p_g_title.paragraph_format.line_spacing = 1.15
    r = p_g_title.add_run("Assistant Professor")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(51, 65, 85)

    p_g_dept = c00.add_paragraph()
    p_g_dept.paragraph_format.space_before = Pt(0)
    p_g_dept.paragraph_format.space_after = Pt(1)
    p_g_dept.paragraph_format.line_spacing = 1.15
    r = p_g_dept.add_run("SoCSE")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(51, 65, 85)

    p_g_univ = c00.add_paragraph()
    p_g_univ.paragraph_format.space_before = Pt(0)
    p_g_univ.paragraph_format.space_after = Pt(0)
    p_g_univ.paragraph_format.line_spacing = 1.15
    r = p_g_univ.add_run("RV University")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(51, 65, 85)

    # Cell (0, 1): Head of CIEn
    c01 = row0.cells[1]
    c01.width = col_width_in
    set_cell_margins(c01, top=0, bottom=0, left=72, right=72)
    for p in c01.paragraphs:
        p._element.getparent().remove(p._element)

    p_sign_space_h = c01.add_paragraph()
    p_sign_space_h.paragraph_format.space_before = Pt(0)
    p_sign_space_h.paragraph_format.space_after = Pt(36)
    p_sign_space_h.paragraph_format.line_spacing = 1.0

    p_h_name = c01.add_paragraph()
    p_h_name.paragraph_format.space_before = Pt(0)
    p_h_name.paragraph_format.space_after = Pt(2)
    p_h_name.paragraph_format.line_spacing = 1.15
    r = p_h_name.add_run("Prof. Suresh N")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 23, 42)

    p_h_desig = c01.add_paragraph()
    p_h_desig.paragraph_format.space_before = Pt(0)
    p_h_desig.paragraph_format.space_after = Pt(1)
    p_h_desig.paragraph_format.line_spacing = 1.15
    r = p_h_desig.add_run("Head Of CIEn")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.bold = True
    r.font.italic = True
    r.font.color.rgb = RGBColor(31, 78, 121)

    p_h_title = c01.add_paragraph()
    p_h_title.paragraph_format.space_before = Pt(0)
    p_h_title.paragraph_format.space_after = Pt(1)
    p_h_title.paragraph_format.line_spacing = 1.15
    r = p_h_title.add_run("Assistant Professor")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(51, 65, 85)

    p_h_dept = c01.add_paragraph()
    p_h_dept.paragraph_format.space_before = Pt(0)
    p_h_dept.paragraph_format.space_after = Pt(1)
    p_h_dept.paragraph_format.line_spacing = 1.15
    r = p_h_dept.add_run("SoCSE")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(51, 65, 85)

    p_h_univ = c01.add_paragraph()
    p_h_univ.paragraph_format.space_before = Pt(0)
    p_h_univ.paragraph_format.space_after = Pt(0)
    p_h_univ.paragraph_format.line_spacing = 1.15
    r = p_h_univ.add_run("RV University")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(51, 65, 85)

    # Row 1: Spacer Row
    row1 = tbl.rows[1]
    trPr1 = row1._tr.get_or_add_trPr()
    trPr1.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    trPr1.append(parse_xml(f'<w:trHeight {nsdecls("w")} w:val="480" w:hRule="exact"/>'))
    for c in row1.cells:
        c.width = col_width_in
        for p in c.paragraphs:
            p.text = ""
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0

    # Row 2: Examiner Header Row
    row2 = tbl.rows[2]
    trPr2 = row2._tr.get_or_add_trPr()
    trPr2.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
    
    c20 = row2.cells[0]
    c20.width = col_width_in
    set_cell_margins(c20, top=72, bottom=0, left=72, right=72)
    for p in c20.paragraphs:
        p._element.getparent().remove(p._element)
    p_ex_hdr1 = c20.add_paragraph()
    p_ex_hdr1.paragraph_format.space_before = Pt(4)
    p_ex_hdr1.paragraph_format.space_after = Pt(8)
    p_ex_hdr1.paragraph_format.line_spacing = 1.15
    r = p_ex_hdr1.add_run("Name of the Examiner")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 23, 42)

    c21 = row2.cells[1]
    c21.width = col_width_in
    set_cell_margins(c21, top=72, bottom=0, left=72, right=72)
    for p in c21.paragraphs:
        p._element.getparent().remove(p._element)
    p_ex_hdr2 = c21.add_paragraph()
    p_ex_hdr2.paragraph_format.space_before = Pt(4)
    p_ex_hdr2.paragraph_format.space_after = Pt(8)
    p_ex_hdr2.paragraph_format.line_spacing = 1.15
    r = p_ex_hdr2.add_run("Signature of the Examiner")
    r.font.name = "Times New Roman"
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.color.rgb = RGBColor(15, 23, 42)

    # Row 3: Examiner Signature Lines
    row3 = tbl.rows[3]
    trPr3 = row3._tr.get_or_add_trPr()
    trPr3.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))

    c30 = row3.cells[0]
    c30.width = col_width_in
    set_cell_margins(c30, top=0, bottom=0, left=72, right=72)
    for p in c30.paragraphs:
        p._element.getparent().remove(p._element)

    p_ex_line1 = c30.add_paragraph()
    p_ex_line1.paragraph_format.space_before = Pt(2)
    p_ex_line1.paragraph_format.space_after = Pt(16)
    p_ex_line1.paragraph_format.line_spacing = 1.15
    r = p_ex_line1.add_run("1.  ________________________________")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(71, 85, 105)

    p_ex_line2 = c30.add_paragraph()
    p_ex_line2.paragraph_format.space_before = Pt(2)
    p_ex_line2.paragraph_format.space_after = Pt(0)
    p_ex_line2.paragraph_format.line_spacing = 1.15
    r = p_ex_line2.add_run("2.  ________________________________")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(71, 85, 105)

    c31 = row3.cells[1]
    c31.width = col_width_in
    set_cell_margins(c31, top=0, bottom=0, left=72, right=72)
    for p in c31.paragraphs:
        p._element.getparent().remove(p._element)

    p_ex_sig1 = c31.add_paragraph()
    p_ex_sig1.paragraph_format.space_before = Pt(2)
    p_ex_sig1.paragraph_format.space_after = Pt(16)
    p_ex_sig1.paragraph_format.line_spacing = 1.15
    r = p_ex_sig1.add_run("1.  ________________________________")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(71, 85, 105)

    p_ex_sig2 = c31.add_paragraph()
    p_ex_sig2.paragraph_format.space_before = Pt(2)
    p_ex_sig2.paragraph_format.space_after = Pt(0)
    p_ex_sig2.paragraph_format.line_spacing = 1.15
    r = p_ex_sig2.add_run("2.  ________________________________")
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(71, 85, 105)

    doc.save(output_path)
    print(f"Saved formatted document to {output_path}")

if __name__ == "__main__":
    format_doc("documents/New/RoadSense_Summer_Internship_Report_SaketMeda.docx", "documents/New/test_cert_formatted.docx")
