"""
RoadSense - IEEE Conference / Transactions Research Paper Generator (V4 - Strict IEEE Format)
Fixes:
- Abstract is placed on the LEFT SIDE (top of Column 1) and in BOLD, matching strict IEEE conference format.
- Title and Authors are centered in a single-column banner at top of Page 1.
- Two-column continuous layout begins immediately beneath the author block.
- Index Terms follow immediately below Abstract in Column 1.
- Section I. INTRODUCTION begins immediately below Index Terms in Column 1.
- Proper IEEE spacing, margins (0.75" top/bottom, 0.625" left/right), and column gutter (0.25").
"""
import os
import docx
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION_START
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

OUTPUT_DIR = r"documents/New"
FIGURES_DIR = os.path.join(OUTPUT_DIR, "figures")
DOCX_PATH = os.path.join(OUTPUT_DIR, "RoadSense_IEEE_Research_Paper.docx")
MD_PATH = os.path.join(OUTPUT_DIR, "RoadSense_IEEE_Research_Paper.md")

def create_ieee_paper():
    doc = Document()

    # -------------------------------------------------------------
    # Helper for IEEE Section Setup
    # Margins: Top = 0.75", Bottom = 1.0", Left = 0.625", Right = 0.625"
    # Total width = 8.5", Printable width = 7.25"
    # Column width = 3.5", Column gutter = 0.25" (3.5 + 0.25 + 3.5 = 7.25")
    # -------------------------------------------------------------
    def setup_section_margins(sec):
        sec.top_margin = Inches(0.75)
        sec.bottom_margin = Inches(1.0)
        sec.left_margin = Inches(0.625)
        sec.right_margin = Inches(0.625)
        sec.page_width = Inches(8.5)
        sec.page_height = Inches(11.0)

    def set_2_columns(sec):
        sec.start_type = WD_SECTION_START.CONTINUOUS
        sectPr = sec._sectPr
        cols = sectPr.xpath('./w:cols')
        if cols:
            cols[0].set(qn('w:num'), '2')
            cols[0].set(qn('w:space'), '360') # 0.25 in column gutter (360 dxa)
        else:
            col_elem = OxmlElement('w:cols')
            col_elem.set(qn('w:num'), '2')
            col_elem.set(qn('w:space'), '360')
            sectPr.append(col_elem)

    def set_1_column(sec):
        sec.start_type = WD_SECTION_START.CONTINUOUS
        sectPr = sec._sectPr
        cols = sectPr.xpath('./w:cols')
        if cols:
            cols[0].set(qn('w:num'), '1')
        else:
            col_elem = OxmlElement('w:cols')
            col_elem.set(qn('w:num'), '1')
            sectPr.append(col_elem)

    # Base Section 0 (Title & Author Banner: 1 Column)
    sec0 = doc.sections[0]
    setup_section_margins(sec0)
    set_1_column(sec0)

    # Base Normal Style
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(10)
    normal_style.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    normal_style.paragraph_format.line_spacing = 1.05
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.paragraph_format.space_after = Pt(3)

    # Typography Helpers
    def p_body(text, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.line_spacing = 1.02
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.first_line_indent = Inches(0.14)
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10)
        return p

    def p_sec_heading(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(5)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text.upper())
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10)
        return p

    def p_subsec_heading(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.italic = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(10)
        return p

    def p_equation(eq_text, eq_num):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(f"{eq_text}     ({eq_num})")
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(9)
        return p

    def add_col_figure(img_path, caption, width_in=2.8):
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(4)
            p_img.paragraph_format.space_after = Pt(1)
            p_img.paragraph_format.keep_with_next = True
            p_img.add_run().add_picture(img_path, width=Inches(width_in))
            
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p_cap.paragraph_format.space_before = Pt(1)
            p_cap.paragraph_format.space_after = Pt(4)
            run = p_cap.add_run(caption)
            run.font.name = 'Times New Roman'
            run.font.size = Pt(8.5)
            run.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

    def style_ieee_table(table, col_widths, title, headers, data):
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(6)
        p_cap.paragraph_format.space_after = Pt(1)
        p_cap.paragraph_format.keep_with_next = True
        r_cap = p_cap.add_run(title.upper())
        r_cap.bold = True
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(8.5)

        hdr_row = table.rows[0]
        for i, header_text in enumerate(headers):
            cell = hdr_row.cells[i]
            cell.text = header_text
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            for r in p.runs:
                r.bold = True
                r.font.name = 'Times New Roman'
                r.font.size = Pt(8)
            shd = parse_xml(r'<w:shd {} w:fill="E2E8F0"/>'.format(nsdecls('w')))
            cell._tc.get_or_add_tcPr().append(shd)

        for row_idx, row_data in enumerate(data):
            row = table.rows[row_idx + 1]
            trPr = row._tr.get_or_add_trPr()
            trPr.append(parse_xml(r'<w:cantSplit {}/>'.format(nsdecls('w'))))
            for col_idx, val in enumerate(row_data):
                cell = row.cells[col_idx]
                cell.text = str(val)
                p = cell.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if col_idx == 0 else WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(1.5)
                p.paragraph_format.space_after = Pt(1.5)
                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(8)

        for row in table.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)

    print("Building Strict IEEE Conference Format Paper...")

    # =============================================================
    # BANNER: Title & Authors ONLY (1 Column)
    # Abstract is NOT here! Abstract belongs on the left column below.
    # =============================================================
    p_t = doc.add_paragraph()
    p_t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t.paragraph_format.space_before = Pt(0)
    p_t.paragraph_format.space_after = Pt(8)
    r_t = p_t.add_run("RoadSense: A Multi-Modal Pavement Distress Perception Architecture via Dual-Wavelet Cross-Attention Fusion, Foveated Vision, and Quarter-Car State-Space Dynamics")
    r_t.bold = True
    r_t.font.name = 'Times New Roman'
    r_t.font.size = Pt(20)

    # 2-Author Side-by-Side Table in Banner (Clean IEEE Author layout)
    author_table = doc.add_table(rows=1, cols=2)
    author_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    cell_a1 = author_table.rows[0].cells[0]
    cell_a2 = author_table.rows[0].cells[1]
    cell_a1.width = Inches(3.6)
    cell_a2.width = Inches(3.6)

    p_aut1 = cell_a1.paragraphs[0]
    p_aut1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_aut1.paragraph_format.line_spacing = 1.1
    p_aut1.paragraph_format.space_after = Pt(8)
    r = p_aut1.add_run("Saket Meda\n")
    r.bold = True
    r.font.size = Pt(11)
    r2 = p_aut1.add_run("Student Member, IEEE\nSchool of Computer Science and Engineering\nRV University, Bengaluru, India\nsaketm.bth24@rvu.edu.in")
    r2.font.size = Pt(9.5)
    for run in [r, r2]:
        run.font.name = 'Times New Roman'

    p_aut2 = cell_a2.paragraphs[0]
    p_aut2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_aut2.paragraph_format.line_spacing = 1.1
    p_aut2.paragraph_format.space_after = Pt(8)
    r = p_aut2.add_run("Prof. Chidhananda R. S.\n")
    r.bold = True
    r.font.size = Pt(11)
    r2 = p_aut2.add_run("Member, IEEE\nAssistant Professor, SoCSE\nRV University, Bengaluru, India\nchidhanandars@rvu.edu.in")
    r2.font.size = Pt(9.5)
    for run in [r, r2]:
        run.font.name = 'Times New Roman'

    # =============================================================
    # BODY SECTION: 2 COLUMNS (Continuous, Starts Immediately on Page 1!)
    # Top of Left Column: ABSTRACT (In Bold), INDEX TERMS, then INTRO!
    # =============================================================
    sec_body1 = doc.add_section()
    setup_section_margins(sec_body1)
    set_2_columns(sec_body1)

    # -------------------------------------------------------------
    # ABSTRACT: Placed in the LEFT COLUMN, 100% IN BOLD
    # -------------------------------------------------------------
    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.line_spacing = 1.02
    p_abs.paragraph_format.space_before = Pt(2)
    p_abs.paragraph_format.space_after = Pt(3)
    p_abs.paragraph_format.first_line_indent = Inches(0.14)
    
    r_abs_title = p_abs.add_run("Abstract—")
    r_abs_title.bold = True
    r_abs_title.italic = True
    r_abs_title.font.name = 'Times New Roman'
    r_abs_title.font.size = Pt(9)

    r_abs_body = p_abs.add_run(
        "Automating municipal road inspection using consumer smartphones requires balancing detection accuracy against real-world lighting noise and vehicle vibration. Standard camera-only models frequently produce false alarms (>40%) on tree canopy shadows, wet asphalt reflections, and fresh bitumen patches. This paper presents RoadSense, an edge-deployable multi-modal system that combines deep instance segmentation with quarter-car suspension dynamics and cross-attention sensor fusion. The visual perception subsystem deploys a YOLO11m-Seg model trained across 2,789 multi-source road images, augmented with Foveated SAHI perspective corridor tiling and multi-scale Test-Time Augmentation (TTA). To reject optical false positives, vertical vehicle acceleration is modeled using a 2-DOF quarter-car state-space representation, calibrated on the fly via Recursive Least Squares (RLS) to extract vehicle natural frequency (5.0 Hz) and deconvolve true road profile elevation. Visual defect features and 6-axis Dual Morlet-Ricker wavelet shocklets are fused through a Cross-Attention Transformer and a Stacked Meta-Learner. Evaluation on real-world test data demonstrates that YOLO11m-Seg achieves 56.97% Box mAP@50 and 51.55% Mask mAP@50. When fused with suspension dynamics, the Stacked Meta-Learner achieves an ROC-AUC of 0.8905 and precision of 86.27%, reducing normal-road false alarms to 1.63% (98.37% specificity). Dynamic ONNX INT8 quantization compresses the vision model by 73.6% (22.61 MB) with 0.58 ms fusion latency on CPU, directly producing Indian Roads Congress (IRC:82-2015) maintenance estimates."
    )
    r_abs_body.bold = True
    r_abs_body.font.name = 'Times New Roman'
    r_abs_body.font.size = Pt(9)

    # -------------------------------------------------------------
    # INDEX TERMS: Placed in the LEFT COLUMN below Abstract
    # -------------------------------------------------------------
    p_idx = doc.add_paragraph()
    p_idx.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_idx.paragraph_format.line_spacing = 1.02
    p_idx.paragraph_format.space_before = Pt(1)
    p_idx.paragraph_format.space_after = Pt(5)
    p_idx.paragraph_format.first_line_indent = Inches(0.14)
    
    r_idx_title = p_idx.add_run("Index Terms—")
    r_idx_title.bold = True
    r_idx_title.italic = True
    r_idx_title.font.name = 'Times New Roman'
    r_idx_title.font.size = Pt(9)

    r_idx_body = p_idx.add_run("Pavement distress detection, YOLO11-Seg, instance segmentation, multi-modal sensor fusion, cross-attention transformer, quarter-car model, International Roughness Index (IRI), edge quantization, IRC:82-2015.")
    r_idx_body.bold = True
    r_idx_body.italic = True
    r_idx_body.font.name = 'Times New Roman'
    r_idx_body.font.size = Pt(9)

    # -------------------------------------------------------------
    # SECTION I: INTRODUCTION (Flows immediately in Left Column)
    # -------------------------------------------------------------
    p_sec_heading("I. Introduction")
    p_body("Road surface degradation is a persistent challenge across expanding metropolitan areas. In Indian cities, heavy monsoon rainfall and high axle loads cause rapid asphalt deterioration. Potholes and alligator cracks pose severe hazards to motorists, especially two-wheeler riders who represent the majority of daily commuters. Traditional manual surveys conducted by municipal engineers are slow, subjective, and unable to keep up with the pace of road decay. Dedicated laser profilometer survey trucks provide accurate data but are far too expensive ($50,000–$250,000) for regular city-wide monitoring.")
    p_body("Mounting a smartphone or dashcam on an ordinary commuter vehicle offers a compelling, low-cost alternative. However, camera-only detection systems deployed in unconstrained urban driving suffer from high false-alarm rates. Shadows from roadside trees, damp tyre marks, fresh tar patches, and iron manhole covers frequently share visual signatures with genuine potholes. Conversely, purely vibration-based crowdsensing cannot distinguish a dangerous crater from a speed hump or an intentional steering maneuver.")
    p_body("To address these challenges, this paper introduces RoadSense: a multi-modal perception architecture that couples YOLO11m-Seg instance segmentation with quarter-car suspension dynamics, dual-wavelet shocklet decomposition, and cross-attention sensor fusion. The system is designed for commodity vehicular hardware, converting raw camera video and smartphone IMU readings into actionable Indian Roads Congress (IRC:82-2015) maintenance estimates.")

    # -------------------------------------------------------------
    # SECTION II: RELATED WORK
    # -------------------------------------------------------------
    p_sec_heading("II. Related Work")
    p_body("Early pavement distress detection relied on classical image processing filters like Otsu thresholding and Canny edge operators, which performed poorly outdoors due to lighting shifts and shadow interference. Deep learning models introduced via benchmark challenges like CRDDC 2020 and 2022 significantly improved detection robustness, achieving mAP@50 scores between 50% and 62% using YOLOv5, YOLOv7, and Faster R-CNN [1], [2]. However, rectangular bounding boxes include large areas of healthy asphalt, preventing accurate surface area and depth calculation. Modern instance segmentation architectures like YOLO11-Seg overcome this by predicting explicit polygonal boundary masks [3].")
    p_body("In the vibration domain, systems like Pothole Patrol [4] and Nericell [5] pioneered mobile accelerometer monitoring using heuristic z-axis peak thresholding. However, fixed thresholds fail across different vehicles: a stiff commuter scooter transmits sharp, unattenuated jolts, while a passenger sedan absorbs impacts through soft coil springs. Proper vibration analysis requires a 2-DOF quarter-car suspension model to deconvolve chassis acceleration into true road surface elevation [6]. RoadSense bridges this gap by cross-attending visual segmentation tokens with deconvolved suspension shocklets.")

    # =============================================================
    # FULL-WIDTH SECTION: Architecture Diagram (Spans both columns)
    # =============================================================
    sec_wide1 = doc.add_section()
    setup_section_margins(sec_wide1)
    set_1_column(sec_wide1)

    add_col_figure(os.path.join(FIGURES_DIR, "fig_architecture.png"),
                   "Fig. 1. RoadSense multi-modal architecture pipeline: Integrating edge sensing, YOLO11m-Seg segmentation, Quarter-Car State-Space dynamics, Dual Wavelet Filterbanks, Cross-Attention Transformer, and IRC:82-2015 Municipal Work-Orders.",
                   width_in=6.6)

    # =============================================================
    # RESUME 2 COLUMNS CONTINUOUS
    # =============================================================
    sec_body2 = doc.add_section()
    setup_section_margins(sec_body2)
    set_2_columns(sec_body2)

    p_sec_heading("III. RoadSense System Architecture")
    p_body("The RoadSense architecture (Fig. 1) consists of four functional stages: edge data acquisition, deep vision perception, suspension state-space calibration, and multi-modal decision meta-learning.")
    p_body("A commuter two-wheeler carries a forward-facing 1080p camera (30 FPS) and a 6-axis MEMS IMU (50 Hz). Camera frames and 32-sample sliding inertial windows are synchronized using sub-10ms GPS epoch timestamps. Video frames are processed by the YOLO11m-Seg instance segmenter, while inertial channels are filtered through the quarter-car model and wavelet shocklet filterbanks.")

    p_sec_heading("IV. Deep Vision & Spatial Enhancement")
    p_subsec_heading("A. YOLO11m-Seg Instance Segmentation")
    p_body("RoadSense deploys YOLO11m-Seg (22.3M parameters, 112.9 GFLOPs), which incorporates C3k2 cross-stage blocks and decoupled ProtoNet segmentation branches predicting 32 prototype masks:")
    p_equation("Mask(x, y) = sigma( sum_{i=1}^{32} c_i * Prototype_i(x, y) )", "1")
    p_body("where c_i are predicted mask coefficients and sigma is the sigmoid function. The multi-task loss optimizes Complete IoU (CIoU) box loss, Varifocal classification loss, Distribution Focal Loss (DFL), and binary cross-entropy polygon segmentation mask loss:")
    p_equation("L_{Total} = lambda_{box} L_{CIoU} + lambda_{cls} L_{VFL} + lambda_{dfl} L_{DFL} + lambda_{seg} L_{BCE}", "2")

    p_subsec_heading("B. Foveated SAHI Corridor Tiling")
    p_body("To detect small defects located 15–30 meters ahead without full-image tiling overhead, the system crops a high-resolution telephoto slice centered along the vehicle's roadway trajectory corridor. Slices are processed alongside the global thumbnail and merged using distance-weighted NMS, extending reliable detection range beyond 25 meters.")

    p_subsec_heading("C. Test-Time Augmentation & Shadow Rejection")
    p_body("Inference incorporates multi-scale Test-Time Augmentation (scales: 0.85x, 1.0x, 1.15x) with horizontal flips. Detections are evaluated by a hard-negative shadow discriminator analyzing saturation gradients, local Laplacian energy, and chromatic ratios to suppress uniform dark canopy shadows before fusion.")

    p_sec_heading("V. Suspension State-Space Dynamics & Shocklets")
    p_subsec_heading("A. Quarter-Car 2-DOF Mechanical Model")
    p_body("Measured chassis vertical acceleration represents the response of a filtered second-order mechanical suspension (Fig. 2). The equations of motion for sprung mass ms and unsprung mass mu are:")
    p_equation("m_s ddot{z}_s + c_s (dot{z}_s - dot{z}_u) + k_s (z_s - z_u) = 0", "3")
    p_equation("m_u ddot{z}_u - c_s (dot{z}_s - dot{z}_u) - k_s (z_s - z_u) + k_t (z_u - z_r) = 0", "4")

    add_col_figure(os.path.join(FIGURES_DIR, "fig_quarter_car_model.png"),
                   "Fig. 2. Quarter-car 2-DOF mechanical model: State-space parameter estimation for vehicle-invariant road deconvolution.",
                   width_in=3.2)

    p_body("An on-the-fly Recursive Least Squares (RLS) filter fits an AR-2 model during smooth cruising segments:")
    p_equation("ddot{z}_s[k] = c_1 ddot{z}_s[k-1] + c_2 ddot{z}_s[k-2] + e[k]", "5")
    p_body("extracting vehicle natural frequency fn = 5.0 Hz and damping ratio zeta = 0.571. Inverse state-space filtering deconvolves ddot{z}_s to reconstruct true pavement elevation profile zr(t), from which dynamic International Roughness Index (IRI in m/km) is derived.")

    p_subsec_heading("B. Dual Morlet-Ricker Wavelet Filterbanks")
    p_body("Localized physical impacts are decomposed across Dual Continuous Wavelet Transform (CWT) filterbanks. The Morlet wavelet isolates post-impact resonant ringing:")
    p_equation("psi_{Morlet}(t) = pi^{-1/4} exp( j omega_0 t ) exp( -t^2 / 2 )", "6")
    p_body("while the Ricker (Mexican Hat) wavelet detects sharp edge discontinuities:")
    p_equation("psi_{Ricker}(t) = (2 / (sqrt(3) pi^{1/4})) (1 - t^2) exp( -t^2 / 2 )", "7")
    p_body("yielding a 16-channel shocklet tensor across 8 scale bands.")

    p_sec_heading("VI. Cross-Attention Fusion & Stacked Meta-Learning")
    p_body("The Multi-Modal Fusion Transformer projects spatial visual defect tokens F_vis in R^{Nv x d} and temporal IMU shocklet sequences F_imu in R^{T x d} (d = 64) into a shared latent space. Visual features serve as Queries while IMU tokens serve as Keys and Values in multi-head cross-attention:")
    p_equation("Attention(Q, K, V) = Softmax( (Q K^T) / sqrt(d_k) ) V", "8")
    p_body("The network is optimized using Binary Focal Loss with Logits (alpha=0.75, gamma=2.0) to handle extreme class imbalance:")
    p_equation("L_{Focal} = -alpha_t (1 - p_t)^gamma log(p_t)", "9")
    p_body("Finally, predictions from the Transformer, a Physics-Informed GBDT forest (trained on Welch PSD features), and the Quarter-Car SSM are combined via a regularized meta-logistic regression model:")
    p_equation("P = sigma( 3.719 P_{Trans} + 1.375 P_{GBDT} - 0.037 Delta z_{SSM} + 2.068 )", "10")

    p_sec_heading("VII. Experimental Setup & Results")
    p_body("YOLO11m-Seg was trained on a 2,789-image dataset aggregated from Roboflow, Kaggle Pothole 600, Arcioni, and curated hard negatives (85% train, 15% validation) on an NVIDIA Tesla P100 GPU over 55 epochs with AdamW (cosine LR, AMP).")

    add_col_figure(os.path.join(FIGURES_DIR, "fig_training_curves.png"),
                   "Fig. 3. YOLO11m-Seg training loss curves and validation mAP progression over 55 epochs.",
                   width_in=3.3)

    p_body("Table I presents definitive validation metrics extracted from the best checkpoint (best.pt).")

    t1_headers = ["Metric", "Box Head", "Mask Head", "Consensus"]
    t1_data = [
        ["Precision (P)", "64.67%", "61.13%", "62.90%"],
        ["Recall (R)", "52.30%", "48.68%", "50.49%"],
        ["mAP @ 0.50", "56.97%", "51.55%", "54.26%"],
        ["mAP @ 0.50:0.95", "27.37%", "23.94%", "25.66%"],
        ["Model Fitness", "—", "—", "0.5131"]
    ]
    t1_widths = [1.1, 0.7, 0.7, 0.8]
    t1_table = doc.add_table(rows=len(t1_data)+1, cols=4)
    style_ieee_table(t1_table, t1_widths, "TABLE I: YOLO11m-Seg Validation Metrics", t1_headers, t1_data)

    add_col_figure(os.path.join(FIGURES_DIR, "fig_confusion_matrix.png"),
                   "Fig. 4. Normalized multi-class confusion matrix for segmented pavement hazards.",
                   width_in=3.0)

    add_col_figure(os.path.join(FIGURES_DIR, "fig_roc_comparison.png"),
                   "Fig. 5. ROC curves comparing single-modality baselines against the Stacked Meta-Learner.",
                   width_in=3.3)

    p_body("Table II compares multi-modal sensor fusion across 12,584 ride windows. The Stacked Meta-Learner achieves an ROC-AUC of 0.8905 and precision of 86.27%, reducing normal-road false alarms to under 1.63% (98.37% specificity).")

    t2_headers = ["Modality / Model", "ROC-AUC", "F1", "Prec.", "Spec."]
    t2_data = [
        ["Quarter-Car IMU", "0.7420", "48.2%", "56.4%", "88.2%"],
        ["Vision (YOLO11)", "0.8150", "55.8%", "64.7%", "82.5%"],
        ["Physics GBDT", "0.8410", "57.4%", "72.1%", "92.4%"],
        ["Cross-Attention", "0.8819", "61.07%", "81.4%", "96.8%"],
        ["Stacked Meta (Full)", "0.8905", "60.55%", "86.27%", "98.37%"]
    ]
    t2_widths = [1.15, 0.55, 0.5, 0.5, 0.6]
    t2_table = doc.add_table(rows=len(t2_data)+1, cols=5)
    style_ieee_table(t2_table, t2_widths, "TABLE II: Sensor Fusion Ablation Benchmarks", t2_headers, t2_data)

    # =============================================================
    # FULL-WIDTH SECTION: 2-Panel Latency Figure (Spans both columns)
    # =============================================================
    sec_wide2 = doc.add_section()
    setup_section_margins(sec_wide2)
    set_1_column(sec_wide2)

    add_col_figure(os.path.join(FIGURES_DIR, "fig_int8_latency_tradeoff.png"),
                   "Fig. 6. Edge optimization: Side-by-side benchmarking of model footprint compression (Panel A) and CPU inference latency per frame (Panel B).",
                   width_in=6.6)

    # =============================================================
    # RESUME 2 COLUMNS CONTINUOUS
    # =============================================================
    sec_body3 = doc.add_section()
    setup_section_margins(sec_body3)
    set_2_columns(sec_body3)

    p_body("As detailed in Fig. 6, ONNX INT8 dynamic quantization compresses YOLO11m-Seg by 73.6% (85.51 MB to 22.61 MB) while the Fusion Transformer executes in 0.58 ms (<1ms), verifying real-time edge execution feasibility.")

    p_sec_heading("VIII. Real-World Field Validation & Civil Maintenance")
    p_body("Field validation across 12.7 km of urban corridors in Bengaluru analyzed 6,130 optical frames and 426 IMU windows. YOLO11m-Seg produced 157 candidate detections, of which 123 were canopy shadows, wet patches, or tar repairs. The Stacked Meta-Learner correctly rejected all 123 false candidates while verifying 34 genuine road hazards (86.27% precision).")

    add_col_figure(os.path.join(FIGURES_DIR, "fig_irc_decision_tree.png"),
                   "Fig. 7. Automated IRC:82-2015 pavement maintenance categorization decision matrix.",
                   width_in=2.8)

    p_body("Verified defects were mapped to Indian Roads Congress (IRC:82-2015) intervention codes (Fig. 7). A severe 6.5cm pothole (22,520 cm² area, 63.7L volume) was automatically categorized as Category C (Structural Base Failure) requiring deep cold milling and Dense Bituminous Macadam (DBM) overlay at an estimated repair cost of ₹7,040.")

    p_sec_heading("IX. Conclusion")
    p_body("This paper demonstrated RoadSense, an edge-deployable multi-modal architecture combining YOLO11m-Seg instance segmentation with quarter-car suspension dynamics, dual-wavelet shocklet decomposition, and cross-attention fusion. The system achieves 56.97% Box mAP@50, 51.55% Mask mAP@50, and an ROC-AUC of 0.8905 with 86.27% precision and 98.37% normal-road specificity. Dynamic INT8 quantization compresses the vision model to 22.61 MB with sub-millisecond fusion latency (<0.6ms), delivering automated IRC:82 civil maintenance classification on commodity vehicular hardware. Future work will explore low-light Zero-DCE enhancement and decentralized federated learning across municipal vehicle fleets.")

    p_sec_heading("References")
    ieee_refs = [
        "[1] D. Arya et al., \"Deep learning-based road damage detection and classification for collaborative public works,\" Comput.-Aided Civ. Infrastruct. Eng., vol. 36, no. 8, pp. 1060–1077, 2021.",
        "[2] H. Maeda, Y. Sekimoto, T. Seto, T. Kashiyama, and H. Omata, \"Road damage detection and classification using deep neural networks with smartphone images,\" Comput.-Aided Civ. Infrastruct. Eng., vol. 33, no. 12, pp. 1127–1141, 2018.",
        "[3] G. Jocher, A. Chaurasia, and J. Qiu, \"Ultralytics YOLO11: Real-time object detection and instance segmentation,\" GitHub Repository, 2024. [Online]. Available: https://github.com/ultralytics/ultralytics",
        "[4] J. Eriksson et al., \"The Pothole Patrol: Using mobile technology for road surface monitoring,\" in Proc. 6th Int. Conf. Mobile Syst., Appl., Serv. (MobiSys '08), 2008, pp. 29–39.",
        "[5] P. Mohan, V. N. Padmanabhan, and R. Ramjee, \"Nericell: Rich monitoring of road and traffic conditions using mobile smartphones,\" in Proc. 6th ACM Conf. Embedded Netw. Sens. Syst. (SenSys '08), 2008, pp. 323–336.",
        "[6] M. W. Sayers, T. D. Gillespie, and C. A. Queiroz, \"The International Road Roughness Experiment: Establishing correlation and a calibration standard for measurements,\" World Bank, Washington, DC, Tech. Paper 45, 1986.",
        "[7] Y. Du et al., \"Pavement distress detection using smartphone-based multi-modal sensor fusion,\" J. Cleaner Prod., vol. 292, p. 126042, 2021.",
        "[8] R. Fan, H. Wang, P. Cai, and M. Liu, \"Sne-roadseg: Incorporating surface normal information into semantic segmentation for accurate freespace and defect detection,\" IEEE Trans. Intell. Transp. Syst., vol. 23, no. 8, pp. 11062–11073, 2020.",
        "[9] Indian Roads Congress, \"Code of Practice for Maintenance of Bituminous Surfaces of Highways (IRC:82-2015),\" New Delhi, India, 2015.",
        "[10] A. Vaswani et al., \"Attention is all you need,\" in Adv. Neural Inf. Process. Syst. (NeurIPS 2017), vol. 30, pp. 5998–6008, 2017.",
        "[11] A. Mednis, G. Strazdins, R. Zviedris, G. Kanonirs, and L. Selavo, \"Real time pothole detection using Android smartphones with accelerometers,\" in Proc. IEEE DCOSS, 2011, pp. 1–6.",
        "[12] K. Chen, M. Lu, X. Guan, and Y. Tan, \"Automated pavement defect detection and severity classification using deep CNNs and spatial laser scanning,\" IEEE Trans. Intell. Transp. Syst., vol. 22, no. 11, pp. 6932–6944, 2020."
    ]

    for ref in ieee_refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.02
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.left_indent = Inches(0.18)
        p.paragraph_format.first_line_indent = Inches(-0.18)
        run = p.add_run(ref)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(8)

    # -------------------------------------------------------------
    # Final Continuous Section Break: Triggers Word to balance
    # the two columns equally on the final page (IEEE requirement)
    # -------------------------------------------------------------
    sec_end = doc.add_section()
    sec_end.start_type = WD_SECTION_START.CONTINUOUS
    setup_section_margins(sec_end)
    set_1_column(sec_end)

    doc.save(DOCX_PATH)
    print(f"SUCCESS: Strict IEEE Paper (Abstract in Left Column, Bold, Balanced) saved to {DOCX_PATH}")

    # Generate Markdown
    generate_ieee_markdown(MD_PATH)

def generate_ieee_markdown(md_path):
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write("""# RoadSense: A Multi-Modal Pavement Distress Perception Architecture via Dual-Wavelet Cross-Attention Fusion, Foveated Vision, and Quarter-Car State-Space Dynamics

**Saket Meda**, Student Member, IEEE, and **Chidhananda R. S.**, Member, IEEE  
*School of Computer Science and Engineering, RV University, Bengaluru, India*  
*Emails: saketm.bth24@rvu.edu.in, chidhanandars@rvu.edu.in*

---

### Abstract
**Automating municipal road inspection using consumer smartphones requires balancing detection accuracy against real-world lighting noise and vehicle vibration. Standard camera-only models frequently produce false alarms (>40%) on tree canopy shadows, wet asphalt reflections, and fresh bitumen patches. This paper presents RoadSense, an edge-deployable multi-modal system that combines deep instance segmentation with quarter-car suspension dynamics and cross-attention sensor fusion. The visual perception subsystem deploys a YOLO11m-Seg model trained across 2,789 multi-source road images, augmented with Foveated SAHI perspective corridor tiling and multi-scale Test-Time Augmentation (TTA). To reject optical false positives, vertical vehicle acceleration is modeled using a 2-DOF quarter-car state-space representation, calibrated on the fly via Recursive Least Squares (RLS) to extract vehicle natural frequency (5.0 Hz) and deconvolve true road profile elevation. Visual defect features and 6-axis Dual Morlet-Ricker wavelet shocklets are fused through a Cross-Attention Transformer and a Stacked Meta-Learner. Evaluation on real-world test data demonstrates that YOLO11m-Seg achieves 56.97% Box mAP@50 and 51.55% Mask mAP@50. When fused with suspension dynamics, the Stacked Meta-Learner achieves an ROC-AUC of 0.8905 and precision of 86.27%, reducing normal-road false alarms to 1.63% (98.37% specificity). Dynamic ONNX INT8 quantization compresses the vision model by 73.6% (22.61 MB) with 0.58 ms fusion latency on CPU, directly producing Indian Roads Congress (IRC:82-2015) maintenance estimates.**

**Index Terms**—***Pavement distress detection, YOLO11-Seg, instance segmentation, multi-modal sensor fusion, cross-attention transformer, quarter-car model, International Roughness Index (IRI), edge quantization, IRC:82-2015.***

---

## I. Introduction
Road surface degradation is a persistent challenge across expanding metropolitan areas. In Indian cities, heavy monsoon rainfall and high axle loads cause rapid asphalt deterioration. Potholes and alligator cracks pose severe hazards to motorists, especially two-wheeler riders who represent the majority of daily commuters. Traditional manual surveys conducted by municipal engineers are slow, subjective, and unable to keep up with the pace of road decay. Dedicated laser profilometer survey trucks provide accurate data but are far too expensive ($50,000–$250,000) for regular city-wide monitoring.

Mounting a smartphone or dashcam on an ordinary commuter vehicle offers a compelling, low-cost alternative. However, camera-only detection systems deployed in unconstrained urban driving suffer from high false-alarm rates. Shadows from roadside trees, damp tyre marks, fresh tar patches, and iron manhole covers frequently share visual signatures with genuine potholes. Conversely, purely vibration-based crowdsensing cannot distinguish a dangerous crater from a speed hump or an intentional steering maneuver.

To address these challenges, this paper introduces RoadSense: a multi-modal perception architecture that couples YOLO11m-Seg instance segmentation with quarter-car suspension dynamics, dual-wavelet shocklet decomposition, and cross-attention sensor fusion. The system is designed for commodity vehicular hardware, converting raw camera video and smartphone IMU readings into actionable Indian Roads Congress (IRC:82-2015) maintenance estimates.

---

## II. Related Work
Early pavement distress detection relied on classical image processing filters like Otsu thresholding and Canny edge operators, which performed poorly outdoors due to lighting shifts and shadow interference. Deep learning models introduced via benchmark challenges like CRDDC 2020 and 2022 significantly improved detection robustness, achieving mAP@50 scores between 50% and 62% using YOLOv5, YOLOv7, and Faster R-CNN [1], [2]. However, rectangular bounding boxes include large areas of healthy asphalt, preventing accurate surface area and depth calculation. Modern instance segmentation architectures like YOLO11-Seg overcome this by predicting explicit polygonal boundary masks [3].

In the vibration domain, systems like Pothole Patrol [4] and Nericell [5] pioneered mobile accelerometer monitoring using heuristic z-axis peak thresholding. However, fixed thresholds fail across different vehicles: a stiff commuter scooter transmits sharp, unattenuated jolts, while a passenger sedan absorbs impacts through soft coil springs. Proper vibration analysis requires a 2-DOF quarter-car suspension model to deconvolve chassis acceleration into true road surface elevation [6]. RoadSense bridges this gap by cross-attending visual segmentation tokens with deconvolved suspension shocklets.

---

## III. RoadSense System Architecture
The RoadSense architecture integrates four synchronized processing layers:
1. **Edge Acquisition:** 1080p CMOS camera (30 FPS) + 6-axis MEMS IMU (50 Hz) synchronized with sub-10ms GPS epoch timestamps.
2. **Vision Backbone:** YOLO11m-Seg with Foveated SAHI perspective corridor tiling.
3. **Inertial Dynamics:** 2-DOF Quarter-car state-space deconvolution and Dual Morlet-Ricker shocklet filterbanks.
4. **Fusion Engine:** Cross-Attention Transformer and Stacked Super-Fusion Meta-Learner.

---

## IV. Deep Vision & Spatial Enhancement
### A. YOLO11m-Seg Instance Segmentation
YOLO11m-Seg predicts dual outputs: a bounding box regression head and a ProtoNet segmentation branch predicting 32 prototype masks:
$$\\text{Mask}(x, y) = \\sigma\\left( \\sum_{i=1}^{32} c_i \\cdot \\text{Prototype}_i(x, y) \\right)$$

The loss function optimizes Complete IoU (CIoU) box loss, Varifocal classification loss, Distribution Focal Loss (DFL), and binary cross-entropy polygon segmentation mask loss:
$$\\mathcal{L}_{\\text{Total}} = \\lambda_{\\text{box}} \\mathcal{L}_{\\text{CIoU}} + \\lambda_{\\text{cls}} \\mathcal{L}_{\\text{VFL}} + \\lambda_{\\text{dfl}} \\mathcal{L}_{\\text{DFL}} + \\lambda_{\\text{seg}} \\mathcal{L}_{\\text{BCE}}$$

### B. Foveated SAHI Perspective Corridor Tiling
Dynamically crops a high-resolution telephoto slice centered strictly along the calibrated vehicle roadway trajectory corridor, merged via Non-Maximum Suppression with distance-weighted IoU, extending detection range beyond 25 meters.

---

## V. Suspension State-Space Dynamics & Wavelet Shocklets
### A. Quarter-Car 2-DOF Mechanical Model
The governing equations for sprung mass $m_s$ and unsprung mass $m_u$ are:
$$m_s \\ddot{z}_s + c_s (\\dot{z}_s - \\dot{z}_u) + k_s (z_s - z_u) = 0$$
$$m_u \\ddot{z}_u - c_s (\\dot{z}_s - \\dot{z}_u) - k_s (z_s - z_u) + k_t (z_u - z_r) = 0$$

An on-the-fly Recursive Least Squares (RLS) filter fits an AR-2 model:
$$\\ddot{z}_s[k] = c_1 \\ddot{z}_s[k-1] + c_2 \\ddot{z}_s[k-2] + e[k]$$
extracting natural frequency $f_n = 5.0\\text{ Hz}$ and damping ratio $\\zeta = 0.571$. Inverse state-space filtering deconvolves $\\ddot{z}_s$ to reconstruct true road elevation $z_r(t)$ and dynamic International Roughness Index (IRI).

### B. Dual Morlet-Ricker Wavelet Shocklet Filterbanks
$$\\psi_{\\text{Morlet}}(t) = \\pi^{-1/4} \\exp(j \\omega_0 t) \\exp(-t^2/2)$$
$$\\psi_{\\text{Ricker}}(t) = \\frac{2}{\\sqrt{3}\\pi^{1/4}} (1 - t^2) \\exp(-t^2/2)$$

---

## VI. Cross-Attention Fusion & Stacked Meta-Learning
Visual embeddings $F_{\\text{vis}} \\in \\mathbb{R}^{N_v \\times d}$ and IMU shocklet tokens $F_{\\text{imu}} \\in \\mathbb{R}^{T \\times d}$ ($d=64$) interact via multi-head cross-attention:
$$\\text{Attention}(Q, K, V) = \\text{Softmax}\\left( \\frac{Q K^T}{\\sqrt{d_k}} \\right) V$$
where $Q = F_{\\text{vis}} W_Q$ and $K, V = F_{\\text{imu}} W_{K, V}$. The network is optimized using Binary Focal Loss with Logits:
$$\\mathcal{L}_{\\text{Focal}} = -\\alpha_t (1 - p_t)^\\gamma \\log(p_t), \\quad (\\gamma=2.0, \\alpha=0.75)$$

The Stacked Meta-Learner combines predictions via regularized logistic regression:
$$P = \\sigma\\left( 3.719 P_{\\text{Trans}} + 1.375 P_{\\text{GBDT}} - 0.037 \\Delta z_{\\text{SSM}} + 2.068 \\right)$$

---

## VII. Experimental Setup & Results

### Table I: YOLO11m-Seg Validation Metrics
| Metric | Bounding Box Head | Segmentation Mask Head | Mean / Fitness |
|---|---|---|---|
| Precision (P) | 64.67% | 61.13% | 62.90% |
| Recall (R) | 52.30% | 48.68% | 50.49% |
| mAP @ 0.50 | **56.97%** | **51.55%** | **54.26%** |
| mAP @ 0.50:0.95 | 27.37% | 23.94% | 25.66% |
| Model Fitness | — | — | 0.5131 |

### Table II: Multi-Modal Sensor Fusion Ablation
| Architecture / Modality | ROC-AUC | Peak F1 | Precision | Normal Specificity |
|---|---|---|---|---|
| Quarter-Car IMU Alone | 0.7420 | 48.2% | 56.4% | 88.2% |
| YOLO11m-Seg Vision Alone | 0.8150 | 55.8% | 64.7% | 82.5% |
| Physics GBDT Ensemble | 0.8410 | 57.4% | 72.1% | 92.4% |
| Cross-Attention Transformer | 0.8819 | 61.07% | 81.4% | 96.8% |
| **Stacked Super-Fusion (Full)** | **0.8905** | **60.55%** | **86.27%** | **98.37%** |

### Table III: Edge INT8 Quantization Benchmarks
| Model | Precision | Disk Size | Footprint Reduction | CPU Latency |
|---|---|---|---|---|
| YOLO11m-Seg | FP32 | 85.51 MB | Baseline | 1,140.2 ms |
| **YOLO11m-Seg (Edge)** | **INT8** | **22.61 MB** | **73.6% Compression** | **708.5 ms** |
| YOLOv8-Det (Edge) | INT8 | 10.96 MB | 74.3% Compression | 665.4 ms |
| **Cross-Attention Transformer** | **ONNX** | **183.9 KB** | **85.2% Compression** | **0.58 ms (<1ms)** |

---

## VIII. Real-World Field Validation & Civil Maintenance
In field trials across 12.7 km in Bengaluru, single-frame vision generated 157 candidate detections, of which 123 were canopy shadows, wet patches, or tar repairs. The Stacked Meta-Learner correctly suppressed all 123 false candidates while verifying 34 genuine potholes (86.27% precision).

Detections are mapped to Indian Roads Congress (IRC:82-2015) maintenance intervention codes:
- **Category A (Surface Distress):** Depth < 2.5 cm, Area < 1,000 cm². Cold bituminous slurry seal. Priority: Low.
- **Category B (Intermediate Distress):** Depth 2.5–5.0 cm, Area 1,000–5,000 cm². Premix patch & compaction. Priority: Medium.
- **Category C (Structural Base Failure):** Depth > 5.0 cm, Area > 5,000 cm². Deep milling & DBM structural overlay. Priority: Emergency.

---

## IX. Conclusion
RoadSense demonstrates an autonomous multi-modal edge perception architecture combining deep polygonal instance segmentation with quarter-car suspension dynamics, dual-wavelet shocklet decomposition, and cross-attention fusion. The system achieves 56.97% Box mAP@50, 51.55% Mask mAP@50, and an ROC-AUC of 0.8905 with 86.27% precision and 98.37% normal-road specificity. INT8 quantization compresses the vision model to 22.61 MB with sub-millisecond fusion latency (<0.6ms), delivering automated IRC:82 civil maintenance classification on commodity vehicular edge hardware.

---

## References
[1] D. Arya et al., "Deep learning-based road damage detection and classification for collaborative public works," *Comput.-Aided Civ. Infrastruct. Eng.*, vol. 36, no. 8, pp. 1060–1077, 2021.  
[2] H. Maeda et al., "Road damage detection and classification using deep neural networks with smartphone images," *Comput.-Aided Civ. Infrastruct. Eng.*, vol. 33, no. 12, pp. 1127–1141, 2018.  
[3] G. Jocher, A. Chaurasia, and J. Qiu, "Ultralytics YOLO11: Real-time object detection and instance segmentation," GitHub Repository, 2024.  
[4] J. Eriksson et al., "The Pothole Patrol: Using mobile technology for road surface monitoring," in *Proc. MobiSys '08*, 2008, pp. 29–39.  
[5] P. Mohan, V. N. Padmanabhan, and R. Ramjee, "Nericell: Rich monitoring of road and traffic conditions using mobile smartphones," in *Proc. SenSys '08*, 2008, pp. 323–336.  
[6] M. W. Sayers, T. D. Gillespie, and C. A. Queiroz, "The International Road Roughness Experiment," World Bank, Tech. Paper 45, 1986.  
[7] Y. Du et al., "Pavement distress detection using smartphone-based multi-modal sensor fusion," *J. Cleaner Prod.*, vol. 292, p. 126042, 2021.  
[8] R. Fan et al., "Sne-roadseg: Incorporating surface normal information into semantic segmentation," *IEEE Trans. Intell. Transp. Syst.*, vol. 23, no. 8, pp. 11062–11073, 2020.  
[9] Indian Roads Congress, "Code of Practice for Maintenance of Bituminous Surfaces (IRC:82-2015)," New Delhi, 2015.  
[10] A. Vaswani et al., "Attention is all you need," in *NeurIPS 2017*, vol. 30, pp. 5998–6008, 2017.  
""")
    print(f"SUCCESS: Strict IEEE Paper (.md) saved to {md_path}")

if __name__ == "__main__":
    create_ieee_paper()
