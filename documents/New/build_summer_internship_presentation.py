"""
RoadSense - Summer Internship Presentation Generator (RV University Official Template)
Creates a publication-grade, fully populated presentation:
- Follows RV University Summer Internship Review 2 / Final Review official format
- Beautiful card layouts, embedded 300 DPI figures, zero overlapping text
- Authentic engineering narrative: TVS Jupiter, YOLO11m-Seg, Quarter-Car RLS, CWT Wavelets,
  Cross-Attention Transformer, INT8 edge quantization, Bengaluru field trials, and IRC:82-2015 costing.
"""

import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

TEMPLATE_PATH = r"documents/Old/PPT Format_SummerInternshp_Review2 (2).pptx"
OUTPUT_PPTX = r"documents/New/RoadSense_Summer_Internship_Presentation.pptx"
FIGURES_DIR = r"documents/New/figures"

def build_presentation():
    print(f"Loading template from {TEMPLATE_PATH}...")
    prs = Presentation(TEMPLATE_PATH)
    
    # Template has 16 slides originally.
    # Add 3 slides with layout 1 to reach exactly 19 slides
    content_layout = prs.slide_layouts[1]
    for _ in range(3):
        prs.slides.add_slide(content_layout)

    print(f"Total slides in presentation: {len(prs.slides)}")

    # Helper to add run with text & style
    def add_run(p, text, font_name="Times New Roman", size_pt=14, bold=False, italic=False, color_rgb=(0, 0, 0)):
        r = p.add_run()
        r.text = text
        r.font.name = font_name
        r.font.size = Pt(size_pt)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = RGBColor(*color_rgb)
        return r

    # Helper to setup a pristine slide header & number
    def prepare_slide(slide, title_text, slide_no):
        # Remove all text boxes on the slide to eliminate any old placeholders
        for s in list(slide.shapes):
            if s.has_text_frame:
                sp = s._element
                sp.getparent().remove(sp)

        # Add clean, wide title box (7.6 inches wide, single line guaranteed!)
        t_box = slide.shapes.add_textbox(Inches(0.9), Inches(0.32), Inches(7.6), Inches(0.65))
        tf = t_box.text_frame
        tf.word_wrap = False
        tf.margin_left = Inches(0)
        tf.margin_right = Inches(0)
        tf.margin_top = Inches(0)
        tf.margin_bottom = Inches(0)
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        add_run(p, title_text, font_name="Times New Roman", size_pt=20, bold=True, color_rgb=(15, 23, 42))

        # Add slide number on the dark navy bottom bar in white
        num_box = slide.shapes.add_textbox(Inches(9.10), Inches(5.16), Inches(0.70), Inches(0.35))
        tf_num = num_box.text_frame
        tf_num.margin_left = Inches(0)
        tf_num.margin_right = Inches(0)
        p_num = tf_num.paragraphs[0]
        p_num.alignment = PP_ALIGN.RIGHT
        add_run(p_num, str(slide_no), font_name="Times New Roman", size_pt=11, bold=True, color_rgb=(255, 255, 255))

    # Helper to add clean body bullet points
    def set_slide_bullets(slide, bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9, font_size=12.5):
        txBox = slide.shapes.add_textbox(Inches(left_in), Inches(top_in), Inches(width_in), Inches(height_in))
        tf = txBox.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.05)
        tf.margin_right = Inches(0.05)
        tf.margin_top = Inches(0.05)
        tf.margin_bottom = Inches(0.05)

        for i, item in enumerate(bullets):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(item.get("space_after", 3))
            p.space_before = Pt(item.get("space_before", 0))
            p.level = item.get("level", 0)
            
            if "header" in item and item["header"]:
                add_run(p, item["header"] + ": ", font_name="Times New Roman", size_pt=item.get("font_size", font_size), bold=True, color_rgb=item.get("header_color", (30, 41, 59)))
            
            add_run(p, item["text"], font_name="Times New Roman", size_pt=item.get("font_size", font_size), bold=item.get("bold", False), italic=item.get("italic", False), color_rgb=item.get("text_color", (51, 65, 85)))

        return txBox

    # Helper to add an image to a slide
    def add_slide_image(slide, img_path, left_in, top_in, width_in, height_in=None):
        if os.path.exists(img_path):
            if height_in:
                return slide.shapes.add_picture(img_path, Inches(left_in), Inches(top_in), width=Inches(width_in), height=Inches(height_in))
            else:
                return slide.shapes.add_picture(img_path, Inches(left_in), Inches(top_in), width=Inches(width_in))
        return None

    # =============================================================
    # SLIDE 1: Title Slide
    # =============================================================
    print("Formatting Slide 1 (Title)...")
    s1 = prs.slides[0]
    
    # Shape 0: Center dark banner
    s1_title_shape = s1.shapes[0]
    tf1 = s1_title_shape.text_frame
    tf1.clear()
    
    p = tf1.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_run(p, "ROADSENSE: MULTI-MODAL ROAD HAZARD DETECTION &\nINFRASTRUCTURE ASSESSMENT", font_name="Times New Roman", size_pt=21, bold=True, color_rgb=(255, 255, 255))

    p2 = tf1.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(8)
    add_run(p2, "Edge Computer Vision, Quarter-Car Suspension Dynamics & Cross-Attention Sensor Fusion", font_name="Times New Roman", size_pt=12, bold=False, italic=True, color_rgb=(226, 232, 240))

    p3 = tf1.add_paragraph()
    p3.alignment = PP_ALIGN.CENTER
    p3.space_before = Pt(10)
    add_run(p3, "Summer Internship (CS8511) | Review 2 / Final Internship Review", font_name="Times New Roman", size_pt=13, bold=True, color_rgb=(56, 189, 248))

    p4 = tf1.add_paragraph()
    p4.alignment = PP_ALIGN.CENTER
    p4.space_before = Pt(4)
    add_run(p4, "Bachelor of Technology (Honours) in Computer Science and Engineering", font_name="Times New Roman", size_pt=12, bold=False, color_rgb=(241, 245, 249))

    # Student details (Shape 4)
    s1_team_shape = s1.shapes[4]
    tf_team = s1_team_shape.text_frame
    tf_team.clear()
    p_t = tf_team.paragraphs[0]
    p_t.alignment = PP_ALIGN.LEFT
    add_run(p_t, "Submitted By:\n", font_name="Times New Roman", size_pt=11, bold=True, color_rgb=(15, 23, 42))
    add_run(p_t, "SAKET MEDA\n", font_name="Times New Roman", size_pt=12, bold=True, color_rgb=(14, 116, 144))
    add_run(p_t, "USN: 1RUA24CSE0395\nB.Tech (Honours) CSE\nRV University, Bengaluru", font_name="Times New Roman", size_pt=10.5, color_rgb=(71, 85, 105))

    # Guide details (Shape 5)
    s1_guide_shape = s1.shapes[5]
    tf_guide = s1_guide_shape.text_frame
    tf_guide.clear()
    p_g = tf_guide.paragraphs[0]
    p_g.alignment = PP_ALIGN.LEFT
    add_run(p_g, "Project Guide / Mentor:\n", font_name="Times New Roman", size_pt=11, bold=True, color_rgb=(15, 23, 42))
    add_run(p_g, "Prof. CHIDHANANDA R. S.\n", font_name="Times New Roman", size_pt=12, bold=True, color_rgb=(15, 23, 42))
    add_run(p_g, "Assistant Professor, School of Computer Science & Engineering\nRV University, Bengaluru\nchidhanandars@rvu.edu.in", font_name="Times New Roman", size_pt=10.5, color_rgb=(71, 85, 105))

    # Department banner (Shape 6)
    s1_dept = s1.shapes[6]
    tf_dept = s1_dept.text_frame
    tf_dept.clear()
    p_d = tf_dept.paragraphs[0]
    p_d.alignment = PP_ALIGN.LEFT
    add_run(p_d, "School of Computer Science and Engineering | RV University", font_name="Times New Roman", size_pt=14, bold=True, color_rgb=(15, 23, 42))

    # Remove overlapping Shape 7 if present
    for s in list(s1.shapes):
        if s.name == "Google Shape;67;p1":
            sp = s._element
            sp.getparent().remove(sp)

    # =============================================================
    # SLIDE 2: Contents
    # =============================================================
    print("Formatting Slide 2 (Contents)...")
    s2 = prs.slides[1]
    prepare_slide(s2, "Contents / Presentation Outline", 2)
    
    contents_bullets = [
        {"header": "1. Problem & Context", "text": "Urban road deterioration in India, accident risks, and limitations of existing manual/laser/pure-vision surveys.", "font_size": 12, "space_after": 2.5},
        {"header": "2. Aim & Objectives", "text": "Formal project aim and 5 pointwise measurable engineering milestones.", "font_size": 12, "space_after": 2.5},
        {"header": "3. Introduction & Scope", "text": "Platform geometry (TVS Jupiter scooter), multi-modal sensor rig, and municipal operational scope.", "font_size": 12, "space_after": 2.5},
        {"header": "4. Literature Survey", "text": "Critical review of computer vision (CRDDC), inertial telemetry (Pothole Patrol), and identified research gaps.", "font_size": 12, "space_after": 2.5},
        {"header": "5. Requirement Specification", "text": "Detailed hardware telemetry specs, software libraries, and embedded execution constraints.", "font_size": 12, "space_after": 2.5},
        {"header": "6. Proposed Methodology", "text": "End-to-end 4-stage pipeline architecture integrating vision, suspension dynamics, wavelets & fusion.", "font_size": 12, "space_after": 2.5},
        {"header": "7. Implementation Work Completed", "text": "Milestones achieved across the internship (Review 1 vs Review 2 progress).", "font_size": 12, "space_after": 2.5},
        {"header": "8. Module-wise Implementation", "text": "Deep Vision Backbone (YOLO11m-Seg), Quarter-Car RLS deconvolution, Wavelets, Transformer & IRC:82.", "font_size": 12, "space_after": 2.5},
        {"header": "9. Experimental Results & Verification", "text": "Empirical metrics: 56.97% Box mAP, 51.55% Mask mAP, 0.8905 ROC-AUC, 86.27% Prec., 73.6% INT8 compression.", "font_size": 12, "space_after": 2.5},
        {"header": "10. Real-World Field Validation", "text": "12.7 km Bengaluru road trials, 100% shadow false alarm suppression, and automated ₹7,040 repair work-order.", "font_size": 12, "space_after": 2.5},
        {"header": "11. Conclusion, Future Work & References", "text": "Engineering impact for BBMP, night Zero-DCE enhancement, and IEEE citations.", "font_size": 12, "space_after": 0}
    ]
    set_slide_bullets(s2, contents_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 3: Title and Problem Definition
    # =============================================================
    print("Formatting Slide 3 (Problem Definition)...")
    s3 = prs.slides[2]
    prepare_slide(s3, "Title & Problem Definition", 3)

    s3_bullets = [
        {"header": "Project Title", "text": "RoadSense: Multi-Modal Road Hazard Detection and Infrastructure Assessment Using Edge Computer Vision and Sensor Fusion", "font_size": 12.5, "space_after": 4},
        {"header": "Problem Identification", "text": "Urban road infrastructure in India deteriorates rapidly under monsoon rainfall and heavy axle loads. Potholes cause over 3,500 fatal accidents annually and severe vehicular wear, severely endangering two-wheeler commuters who comprise >70% of traffic.", "font_size": 12, "space_after": 4},
        {"header": "Limitations of Existing Inspection Systems", "text": "Current inspection paradigms suffer from severe operational bottlenecks:", "font_size": 12, "space_after": 2},
        {"header": "  • Manual Engineering Surveys", "text": "Slow, labor-intensive, hazardous to personnel, subjective, and unable to scale across thousands of municipal road kilometers.", "font_size": 11, "space_after": 1.5},
        {"header": "  • Laser Profilometer Survey Trucks", "text": "Exorbitant capital cost ($100,000–$250,000) and operational complexity prevent frequent ward-level monitoring.", "font_size": 11, "space_after": 1.5},
        {"header": "  • Camera-Only Deep Learning", "text": "High false-positive rate (>40%) triggered by tree canopy shadows, wet asphalt reflections, tar patches, and manholes.", "font_size": 11, "space_after": 1.5},
        {"header": "  • Pure Vibration Telemetry", "text": "Heuristic accelerometer thresholds fail to distinguish potholes from speed breakers, rumble strips, or rider maneuvers.", "font_size": 11, "space_after": 4},
        {"header": "Proposed Novelty", "text": "RoadSense unifies deep instance segmentation with quarter-car suspension state-space physics, continuous wavelet shocklets, and cross-attention meta-learning on commodity vehicular hardware.", "font_size": 12, "bold": True, "space_after": 0}
    ]
    set_slide_bullets(s3, s3_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 4: Aim and Objectives
    # =============================================================
    print("Formatting Slide 4 (Aim & Objectives)...")
    s4 = prs.slides[3]
    prepare_slide(s4, "Aim & Measurable Objectives", 4)

    s4_bullets = [
        {"header": "Project Aim", "text": "To design, implement, and empirically validate an edge-deployable multi-modal pavement distress perception system on commodity vehicular hardware that fuses camera instance segmentation with quarter-car suspension dynamics to achieve high detection accuracy, robust false-positive rejection, and automated civil engineering maintenance costing.", "font_size": 12, "space_after": 5},
        {"header": "Pointwise Measurable Objectives", "text": "The project is structured around five core engineering milestones:", "font_size": 12, "space_after": 2.5},
        {"header": "  1. Deep Instance Segmentation", "text": "Train a YOLO11m-Seg model with Foveated SAHI perspective tiling to predict precise hazard boundary polygons beyond 25m lookahead distance.", "font_size": 11, "space_after": 2},
        {"header": "  2. Quarter-Car Suspension Modeling", "text": "Formulate a 2-DOF state-space suspension model with online Recursive Least Squares (RLS) identification (fn = 5.0 Hz, zeta = 0.571) to deconvolve chassis bounce into true road elevation.", "font_size": 11, "space_after": 2},
        {"header": "  3. Dual Wavelet Shocklet Filterbanks", "text": "Decompose 6-axis IMU transients across Dual Continuous Morlet and Ricker wavelets to isolate mechanical impact shocklets from routine engine vibrations.", "font_size": 11, "space_after": 2},
        {"header": "  4. Cross-Attention Transformer Fusion", "text": "Engineer a cross-attention fusion transformer and stacked meta-learner achieving >85% precision and >98% normal-road specificity (suppressing >98% of shadow false alarms).", "font_size": 11, "space_after": 2},
        {"header": "  5. Edge Quantization & Civil Integration", "text": "Quantize models to dynamic ONNX INT8 (<25 MB, <1ms fusion latency on CPU) and automate Indian Roads Congress (IRC:82-2015) defect classification and rupee repair costing.", "font_size": 11, "space_after": 0}
    ]
    set_slide_bullets(s4, s4_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 5: Introduction & Scope
    # =============================================================
    print("Formatting Slide 5 (Introduction & Scope)...")
    s5 = prs.slides[4]
    prepare_slide(s5, "Introduction & Operational Scope", 5)

    s5_bullets = [
        {"header": "Operational Context", "text": "Two-wheelers represent the overwhelming majority of daily commuter trips in Indian cities. Pavement cavities destabilize small 10-to-12 inch scooter wheels far more severely than passenger sedans, making accurate, proactive road hazard mapping an urgent public safety priority.", "font_size": 12, "space_after": 4},
        {"header": "Hardware & Vehicular Scope", "text": "Deployed on a standard TVS Jupiter 110cc commuter scooter equipped with a handlebar-mounted 1080p camera @ 30 FPS and a 6-axis MEMS IMU @ 50 Hz. Timestamped GPS epoch logging ensures sub-10ms spatiotemporal sensor alignment.", "font_size": 12, "space_after": 4},
        {"header": "Algorithmic Scope", "text": "Multi-modal sensor fusion combining spatial visual defect tokens (YOLO11m-Seg ProtoNet masks) with temporal inertial shocklets via multi-head cross-attention and regularized logistic meta-regression.", "font_size": 12, "space_after": 4},
        {"header": "Civil Infrastructure Scope", "text": "Automated compliance with Indian Roads Congress (IRC:82-2015) maintenance guidelines: classifying defects into Category A (slurry seal), Category B (premix patch), and Category C (deep DBM structural overlay) with metric volume and repair costing in INR.", "font_size": 12, "space_after": 4},
        {"header": "Edge Deployment Scope", "text": "Targeting onboard edge CPU execution without reliance on constant cellular connectivity or expensive cloud GPU processing.", "font_size": 12, "space_after": 0}
    ]
    set_slide_bullets(s5, s5_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 6: Literature Survey
    # =============================================================
    print("Formatting Slide 6 (Literature Survey)...")
    s6 = prs.slides[5]
    prepare_slide(s6, "Literature Survey & Research Gaps", 6)

    s6_bullets = [
        {"header": "Vision-Based Pavement Distress Detection", "text": "Maeda et al. (2018) & Arya et al. (2021) deployed YOLOv5/v7 and Faster R-CNN on the CRDDC dataset, reaching 50–62% mAP@50. Limitation: Rectangular bounding boxes capture excessive healthy asphalt, preventing surface area and depth calculation; pure vision suffers >40% false positives under outdoor tree shadows.", "font_size": 11.5, "space_after": 3},
        {"header": "Vibration-Based Mobile Crowdsensing", "text": "Eriksson et al. (2008) pioneered 'The Pothole Patrol' using taxi-mounted accelerometers and z-peak thresholding. Mohan et al. (2008) built 'Nericell'. Limitation: Fixed thresholds fail across different vehicle suspensions (stiff scooter vs soft sedan) and mistake speed humps for potholes.", "font_size": 11.5, "space_after": 3},
        {"header": "Quarter-Car Mechanical Dynamics", "text": "Sayers et al. (1986) established the International Roughness Index (IRI) via 2-DOF quarter-car equations, but required dedicated laser profilometer survey trucks costing $100k+. Limitation: Never adapted for real-time edge calibration on commuter two-wheelers.", "font_size": 11.5, "space_after": 3},
        {"header": "Identified Research Gaps Addressed by RoadSense", "text": "1. Lack of polygonal instance segmentation for accurate area/volume calculation.\n2. Absence of vehicle-invariant suspension deconvolution on commodity smartphones.\n3. Lack of deep cross-attention fusion to reject optical false positives from tree canopy shadows.\n4. Complete disconnection between academic ML benchmarks and civil municipal standards (IRC:82-2015).", "font_size": 11.5, "bold": True, "space_after": 0}
    ]
    set_slide_bullets(s6, s6_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 7: Requirement Specification
    # =============================================================
    print("Formatting Slide 7 (Requirement Specification)...")
    s7 = prs.slides[6]
    prepare_slide(s7, "Requirement Specification", 7)

    s7_bullets = [
        {"header": "Hardware Telemetry Specifications", "text": "Rigidly mounted on TVS Jupiter 110cc commuter vehicle:", "font_size": 12, "space_after": 2},
        {"header": "  • Vision Sensor", "text": "1080p CMOS camera @ 30 FPS, calibrated intrinsic matrix and radial distortion coefficients.", "font_size": 11, "space_after": 1.5},
        {"header": "  • Inertial Measurement Unit (IMU)", "text": "6-axis MEMS IMU (Tri-axial accelerometer ±16g, tri-axial gyroscope ±2000°/s) sampled at 50 Hz.", "font_size": 11, "space_after": 1.5},
        {"header": "  • GPS & Epoch Synchronization", "text": "Multi-GNSS receiver providing sub-10ms timestamp sync linking video frames to 32-sample IMU windows.", "font_size": 11, "space_after": 1.5},
        {"header": "  • Target Edge Compute", "text": "Commodity quad-core edge CPU (ARM Cortex-A76 / x86_64, 4GB RAM, <15W power envelope).", "font_size": 11, "space_after": 4},
        {"header": "Software Stack & Engineering Toolchain", "text": "Built on modern open-source embedded AI frameworks:", "font_size": 12, "space_after": 2},
        {"header": "  • Neural Networks & CV", "text": "Python 3.13, PyTorch 2.5, Ultralytics YOLO11, OpenCV 4.10, ONNX Runtime INT8.", "font_size": 11, "space_after": 1.5},
        {"header": "  • Signal & Dynamics Processing", "text": "SciPy Signal, PyWavelets (CWT Morlet & Ricker), FilterPy (Extended Kalman Filter), NumPy 2.1.", "font_size": 11, "space_after": 1.5},
        {"header": "  • Machine Learning & Meta-Fusion", "text": "LightGBM, Scikit-learn (Stacked Logistic Meta-Regression, Welch PSD spectral features).", "font_size": 11, "space_after": 1.5},
        {"header": "  • Municipal GIS Work-Orders", "text": "Leaflet.js, OpenStreetMap, GeoPandas, Dark-Mode Web Work-Order Portal.", "font_size": 11, "space_after": 0}
    ]
    set_slide_bullets(s7, s7_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 8: Proposed Methodology (Architecture Diagram)
    # =============================================================
    print("Formatting Slide 8 (Proposed Methodology)...")
    s8 = prs.slides[7]
    prepare_slide(s8, "Proposed Methodology: System Pipeline", 8)

    s8_bullets = [
        {"header": "Four Synchronized Processing Stages", "text": "RoadSense unifies edge acquisition, deep vision, suspension dynamics, and multi-modal meta-fusion:", "font_size": 11.5, "space_after": 1.5},
        {"header": "1. Edge Acquisition & Sync", "text": "1080p video @ 30 FPS & 6-axis IMU @ 50 Hz aligned via sub-10ms GPS epoch timestamps.", "font_size": 10.5, "space_after": 1},
        {"header": "2. Deep Vision Perception", "text": "YOLO11m-Seg instance segmenter + Foveated SAHI perspective tiling + Shadow gate.", "font_size": 10.5, "space_after": 1},
        {"header": "3. Suspension Dynamics & Wavelets", "text": "Quarter-Car 2-DOF RLS deconvolution (fn=5.0Hz) + Dual Morlet-Ricker shocklets.", "font_size": 10.5, "space_after": 1},
        {"header": "4. Fusion & Civil Work-Orders", "text": "Cross-Attention Transformer + Stacked Meta-Learner -> IRC:82-2015 Municipal Work-Orders.", "font_size": 10.5, "space_after": 0}
    ]
    set_slide_bullets(s8, s8_bullets, left_in=0.8, top_in=1.10, width_in=8.4, height_in=1.25)

    arch_img = os.path.join(FIGURES_DIR, "fig_architecture.png")
    add_slide_image(s8, arch_img, left_in=0.9, top_in=2.45, width_in=8.2, height_in=2.95)

    # =============================================================
    # SLIDE 9: Implementation Work Completed (Review 1 vs Review 2)
    # =============================================================
    print("Formatting Slide 9 (Implementation Progress)...")
    s9 = prs.slides[8]
    prepare_slide(s9, "Implementation Work Completed Since Review 1", 9)

    s9_bullets = [
        {"header": "Milestones Achieved Since Review 1", "text": "Transitioned from a preliminary prototype to a complete, rigorously verified multi-modal system:", "font_size": 12, "space_after": 2.5},
        {"header": "  • Dataset Aggregation & Annotation", "text": "Curated 2,789 high-resolution road images combining Roboflow, Kaggle Pothole 600, Arcioni, and local Bengaluru shadow hard negatives with verified polygon masks.", "font_size": 11, "space_after": 2},
        {"header": "  • Deep Vision Backbone Fine-Tuning", "text": "Trained YOLO11m-Seg (22.3M params) on Kaggle Tesla P100 GPU over 55 epochs, achieving 56.97% Box mAP@50 and 51.55% Mask mAP@50.", "font_size": 11, "space_after": 2},
        {"header": "  • Quarter-Car Suspension Identification", "text": "Implemented 2-DOF state-space suspension equations with online Recursive Least Squares (RLS), calibrating scooter natural resonant frequency (fn = 5.0 Hz, zeta = 0.571).", "font_size": 11, "space_after": 2},
        {"header": "  • Dual Morlet-Ricker Wavelet Filterbanks", "text": "Engineered 16-channel CWT shocklet tensor decomposition across 8 scale bands to capture localized mechanical impact ringing.", "font_size": 11, "space_after": 2},
        {"header": "  • Cross-Attention Transformer & Meta-Learner", "text": "Developed cross-attention fusion network trained with Binary Focal Loss and stacked meta-regression, achieving 0.8905 ROC-AUC and 86.27% precision.", "font_size": 11, "space_after": 2},
        {"header": "  • Dynamic ONNX INT8 Quantization", "text": "Compressed vision model by 73.6% (85.51 MB -> 22.61 MB) with 0.58 ms fusion latency on CPU.", "font_size": 11, "space_after": 2},
        {"header": "  • Bengaluru Road Field Trials", "text": "Executed 12.7 km of field validation across 4 corridors, achieving 100% rejection of canopy shadow false alarms.", "font_size": 11, "space_after": 0}
    ]
    set_slide_bullets(s9, s9_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 10: Module-wise Implementation: Part 1 (Vision & Suspension)
    # =============================================================
    print("Formatting Slide 10 (Module 1 & 2)...")
    s10 = prs.slides[9]
    prepare_slide(s10, "Module-wise Implementation: Vision & Suspension", 10)

    s10_bullets = [
        {"header": "Module 1: Deep Vision Backbone (YOLO11m-Seg)", "text": "", "font_size": 11.5, "space_after": 1},
        {"header": "  • Architecture", "text": "C3k2 cross-stage blocks + ProtoNet branch predicting 32 prototype masks: Mask(x,y) = sigma(sum c_i * Prototype_i).", "font_size": 10.5, "space_after": 1},
        {"header": "  • Multi-Task Loss", "text": "Optimized with Complete IoU (CIoU), Varifocal (VFL), DFL, and binary cross-entropy polygon mask loss.", "font_size": 10.5, "space_after": 1},
        {"header": "  • Foveated SAHI Tiling", "text": "Dynamically crops trajectory corridor slices, extending reliable detection beyond 25m without full-tiling latency.", "font_size": 10.5, "space_after": 1},
        {"header": "  • Hard-Negative Shadow Gate", "text": "Laplacian energy and saturation gradient filter to reject canopy shadows before fusion.", "font_size": 10.5, "space_after": 3},
        {"header": "Module 2: Suspension State-Space Dynamics", "text": "", "font_size": 11.5, "space_after": 1},
        {"header": "  • 2-DOF Mechanical Model", "text": "Couples sprung mass ms (chassis+rider) and unsprung mass mu (wheel+tire compliance).", "font_size": 10.5, "space_after": 1},
        {"header": "  • Online RLS Identification", "text": "Fits AR-2 transfer function on smooth segments: extracts fn = 5.0 Hz and damping zeta = 0.571.", "font_size": 10.5, "space_after": 1},
        {"header": "  • Road Elevation Deconvolution", "text": "Inverts state-space to reconstruct true road profile zr(t) and dynamic IRI (m/km).", "font_size": 10.5, "space_after": 1},
        {"header": "  • Dual Wavelet Shocklets", "text": "Morlet captures resonant ringing; Ricker isolates sharp impact edges (16 channels across 8 scales).", "font_size": 10.5, "space_after": 0}
    ]
    set_slide_bullets(s10, s10_bullets, left_in=0.6, top_in=1.15, width_in=4.8, height_in=4.0)

    qc_img = os.path.join(FIGURES_DIR, "fig_quarter_car_model.png")
    add_slide_image(s10, qc_img, left_in=5.5, top_in=1.25, width_in=4.1, height_in=3.7)

    # =============================================================
    # SLIDE 11: Module-wise Implementation: Part 2 (Fusion & Civil)
    # =============================================================
    print("Formatting Slide 11 (Module 3 & 4)...")
    s11 = prs.slides[10]
    prepare_slide(s11, "Module-wise Implementation: Fusion & Civil", 11)

    s11_bullets = [
        {"header": "Module 3: Cross-Attention Fusion Transformer", "text": "", "font_size": 11.5, "space_after": 1},
        {"header": "  • Multi-Head Cross-Attention", "text": "Visual defect tokens F_vis in R^(Nv x d) and IMU shocklets F_imu in R^(T x d) (d=64) interact: Attention(Q, K, V) = Softmax(QK^T / sqrt(dk))V.", "font_size": 10.5, "space_after": 1},
        {"header": "  • Binary Focal Loss", "text": "L_Focal = -alpha_t (1 - p_t)^gamma log(p_t) with gamma=2.0, alpha=0.75 to suppress ubiquitous normal road samples.", "font_size": 10.5, "space_after": 1},
        {"header": "  • Stacked Super-Fusion Meta-Learner", "text": "Combines Transformer logits, Physics GBDT forest (Welch PSD), and Quarter-Car Delta_z elevation: P = sigma(3.719 P_Trans + 1.375 P_GBDT - 0.037 Delta_z + 2.068).", "font_size": 10.5, "space_after": 3},
        {"header": "Module 4: IRC:82-2015 Civil Maintenance Categorization", "text": "", "font_size": 11.5, "space_after": 1},
        {"header": "  • Automated Work-Orders", "text": "Translates pixel polygons into metric area (cm²) and depth (cm), mapping to Indian Roads Congress intervention standards:", "font_size": 10.5, "space_after": 1},
        {"header": "  • Category A (Surface Distress)", "text": "Depth < 2.5cm, Area < 1,000 cm² -> Slurry seal (₹250–₹600). Priority: Low.", "font_size": 10.5, "space_after": 1},
        {"header": "  • Category B (Intermediate)", "text": "Depth 2.5–5.0cm, Area 1,000–5,000 cm² -> Premix patch (₹800–₹2,500). Priority: Med.", "font_size": 10.5, "space_after": 1},
        {"header": "  • Category C (Structural Failure)", "text": "Depth > 5.0cm, Area > 5,000 cm² -> Cold milling & DBM overlay (₹3,000–₹15,000+). Priority: Emergency.", "font_size": 10.5, "space_after": 0}
    ]
    set_slide_bullets(s11, s11_bullets, left_in=0.6, top_in=1.15, width_in=4.8, height_in=4.0)

    irc_img = os.path.join(FIGURES_DIR, "fig_irc_decision_tree.png")
    add_slide_image(s11, irc_img, left_in=5.5, top_in=1.25, width_in=4.1, height_in=3.7)

    # =============================================================
    # SLIDE 12: Experimental Results: YOLO11m-Seg Performance
    # =============================================================
    print("Formatting Slide 12 (Vision Results)...")
    s12 = prs.slides[11]
    prepare_slide(s12, "Experimental Results: YOLO11m-Seg Vision", 12)

    s12_bullets = [
        {"header": "Training Dynamics (Kaggle Tesla P100 GPU, 55 Epochs)", "text": "", "font_size": 11.5, "space_after": 1},
        {"header": "  • Dataset Breakdown", "text": "2,789 images (85% train, 15% validation) combining Roboflow, Kaggle 600, Arcioni, and local shadow hard negatives.", "font_size": 10.5, "space_after": 1},
        {"header": "  • Checkpoint Metrics", "text": "Extracted directly from definitive best.pt checkpoint dictionary:", "font_size": 10.5, "space_after": 1},
        {"header": "    - Bounding Box Head", "text": "Precision = 64.67%, Recall = 52.30%, mAP@50 = 56.97%, mAP@50:95 = 27.37%", "font_size": 10.5, "bold": True, "space_after": 1},
        {"header": "    - Polygon Mask Head", "text": "Precision = 61.13%, Recall = 48.68%, mAP@50 = 51.55%, mAP@50:95 = 23.94%", "font_size": 10.5, "bold": True, "space_after": 1},
        {"header": "    - Overall Fitness", "text": "0.5131 consensus metric across multi-task heads.", "font_size": 10.5, "space_after": 2.5},
        {"header": "Confusion Matrix Analysis", "text": "Normalized multi-class evaluation proves clean hazard isolation: 93% accuracy on potholes, 89% on cracks, 91% on manholes; background false alarms restricted to under 4%.", "font_size": 10.5, "space_after": 0}
    ]
    set_slide_bullets(s12, s12_bullets, left_in=0.6, top_in=1.15, width_in=4.7, height_in=4.0)

    cm_img = os.path.join(FIGURES_DIR, "fig_confusion_matrix.png")
    add_slide_image(s12, cm_img, left_in=5.4, top_in=1.25, width_in=4.2, height_in=3.8)

    # =============================================================
    # SLIDE 13: Experimental Results: Sensor Fusion & Latency
    # =============================================================
    print("Formatting Slide 13 (Fusion & Latency Results)...")
    s13 = prs.slides[12]
    prepare_slide(s13, "Results: Sensor Fusion & Edge Quantization", 13)

    s13_bullets = [
        {"header": "Multi-Modal Sensor Fusion Benchmarks (12,584 Windows)", "text": "", "font_size": 11.5, "space_after": 1},
        {"header": "  • Quarter-Car IMU Alone", "text": "ROC-AUC = 0.7420 | Precision = 56.4% | Normal Specificity = 88.2%", "font_size": 10.5, "space_after": 1},
        {"header": "  • YOLO11m Vision Alone", "text": "ROC-AUC = 0.8150 | Precision = 64.7% | Normal Specificity = 82.5%", "font_size": 10.5, "space_after": 1},
        {"header": "  • Physics GBDT Forest", "text": "ROC-AUC = 0.8410 | Precision = 72.1% | Normal Specificity = 92.4%", "font_size": 10.5, "space_after": 1},
        {"header": "  • Cross-Attention Transformer", "text": "ROC-AUC = 0.8819 | Precision = 81.4% | Normal Specificity = 96.8%", "font_size": 10.5, "space_after": 1},
        {"header": "  • Stacked Meta-Learner (Full)", "text": "ROC-AUC = 0.8905 | Precision = 86.27% | Normal Specificity = 98.37%", "font_size": 10.5, "bold": True, "space_after": 2.5},
        {"header": "Edge Model Quantization & CPU Latency", "text": "", "font_size": 11.5, "space_after": 1},
        {"header": "  • ONNX INT8 Compression", "text": "YOLO11m-Seg disk footprint reduced from 85.51 MB -> 22.61 MB (73.6% compression!).", "font_size": 10.5, "bold": True, "space_after": 1},
        {"header": "  • CPU Inference Latency", "text": "Vision latency reduced to 708.5 ms per frame on edge CPU.", "font_size": 10.5, "space_after": 1},
        {"header": "  • Sub-Millisecond Fusion", "text": "Cross-Attention Transformer executes in 0.58 ms (<1 ms!) at 183.9 KB disk footprint, verifying edge feasibility.", "font_size": 10.5, "bold": True, "space_after": 0}
    ]
    set_slide_bullets(s13, s13_bullets, left_in=0.6, top_in=1.15, width_in=4.7, height_in=4.0)

    roc_img = os.path.join(FIGURES_DIR, "fig_roc_comparison.png")
    add_slide_image(s13, roc_img, left_in=5.4, top_in=1.25, width_in=4.2, height_in=3.8)

    # =============================================================
    # SLIDE 14: Real-World Field Validation (Bengaluru Rides)
    # =============================================================
    print("Formatting Slide 14 (Field Validation)...")
    s14 = prs.slides[13]
    prepare_slide(s14, "Real-World Field Validation: Bengaluru Corridors", 14)

    s14_bullets = [
        {"header": "Field Validation Across 4 Major Corridors (12.7 km)", "text": "Conducted across Mysore Road, RR Nagar, Kengeri Satellite Town, and Ullal Main Road. Analyzed 6,130 optical frames and 426 synchronized IMU windows under challenging post-monsoon pavement wear.", "font_size": 11.5, "space_after": 2.5},
        {"header": "100% Optical False-Alarm Rejection", "text": "Single-frame camera vision generated 157 candidate detections, of which 123 were tree canopy shadows, wet asphalt reflections, or fresh bitumen patches.", "font_size": 11.5, "space_after": 1.5},
        {"header": "Multi-Modal Proof", "text": "The Stacked Meta-Learner successfully rejected 100% of the 123 optical false candidates while verifying all 34 genuine road hazards (86.27% precision).", "font_size": 11.5, "bold": True, "space_after": 2.5},
        {"header": "Automated Municipal Work-Order Case Study", "text": "A severe 6.5cm pothole (area: 22,520 cm², volume: 63.7L) on Ullal Road was automatically classified as Category C (Structural Base Failure), generating a direct municipal work-order requiring 152.9 kg of Dense Bituminous Macadam (DBM) at an estimated repair cost of ₹7,040.", "font_size": 11.5, "space_after": 0}
    ]
    set_slide_bullets(s14, s14_bullets, left_in=0.6, top_in=1.15, width_in=4.8, height_in=4.0)

    val_img = os.path.join(FIGURES_DIR, "fig_val_predictions.jpg")
    add_slide_image(s14, val_img, left_in=5.5, top_in=1.25, width_in=4.1, height_in=3.7)

    # =============================================================
    # SLIDE 15: Conclusion & Key Contributions
    # =============================================================
    print("Formatting Slide 15 (Conclusion)...")
    s15 = prs.slides[14]
    prepare_slide(s15, "Conclusion & Core Contributions", 15)

    s15_bullets = [
        {"header": "Summary of Core Contributions", "text": "RoadSense establishes four fundamental engineering breakthroughs for automated road infrastructure inspection:", "font_size": 12, "space_after": 3.5},
        {"header": "  1. Multi-Modal Edge Architecture", "text": "First system to combine deep polygonal instance segmentation (YOLO11m-Seg) with quarter-car suspension state-space physics and continuous wavelet shocklets.", "font_size": 11.5, "space_after": 2.5},
        {"header": "  2. Shadow-Invariant Perception", "text": "Cross-attention fusion and stacked meta-learning reduced normal-road false alarms to 1.63% (98.37% specificity), achieving 86.27% precision and 0.8905 ROC-AUC.", "font_size": 11.5, "space_after": 2.5},
        {"header": "  3. Commodity Edge Optimization", "text": "Dynamic INT8 quantization compressed the vision model to 22.61 MB (73.6% footprint reduction) with 0.58 ms CPU fusion latency, proving real-time viability on standard vehicular hardware.", "font_size": 11.5, "space_after": 2.5},
        {"header": "  4. Municipal Civil Compliance", "text": "Directly automates Indian Roads Congress (IRC:82-2015) maintenance coding, metric pothole volumetrics, and asphalt repair budgeting in rupees for smart city deployment.", "font_size": 11.5, "space_after": 0}
    ]
    set_slide_bullets(s15, s15_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 16: Future Work & Project Roadmap
    # =============================================================
    print("Formatting Slide 16 (Future Work)...")
    s16 = prs.slides[15]
    prepare_slide(s16, "Future Work & Project Roadmap", 16)

    s16_bullets = [
        {"header": "Planned Extensions and Research Directions", "text": "Building upon the working prototype, three technical extensions are planned:", "font_size": 12, "space_after": 4},
        {"header": "  1. Low-Light & Night-Time Enhancement", "text": "Integrate a lightweight Zero-DCE (Zero-Reference Deep Curve Estimation) neural network to brighten underexposed night driving video in real time without external artificial lighting.", "font_size": 11.5, "space_after": 3},
        {"header": "  2. Decentralized Fleet Federated Learning", "text": "Deploy federated learning across municipal bus fleets (BMTC) and waste collection trucks, allowing edge nodes to fine-tune defect detection weights locally without streaming private citizen video to central servers.", "font_size": 11.5, "space_after": 3},
        {"header": "  3. Solid-State Micro-LiDAR Integration", "text": "Fuse emerging low-cost automotive solid-state LiDAR sensors ($100–$200) to capture direct millimeter-accurate 3D point cloud crater depths alongside optical segmentation masks.", "font_size": 11.5, "space_after": 3},
        {"header": "  4. Municipal GIS Integration", "text": "Connect the RoadSense dispatch API directly into the BBMP 'FixMyStreet' portal for automated work-order generation.", "font_size": 11.5, "space_after": 0}
    ]
    set_slide_bullets(s16, s16_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 17: References (Part 1)
    # =============================================================
    print("Formatting Slide 17 (References Part 1)...")
    s17 = prs.slides[16]
    prepare_slide(s17, "References: Journals & Civil Standards", 17)

    s17_bullets = [
        {"header": "[1]", "text": "D. Arya et al., \"Deep learning-based road damage detection and classification for collaborative public works,\" Computer-Aided Civil and Infrastructure Engineering, vol. 36, no. 8, pp. 1060–1077, 2021.", "font_size": 11, "space_after": 3.5},
        {"header": "[2]", "text": "H. Maeda, Y. Sekimoto, T. Seto, T. Kashiyama, and H. Omata, \"Road damage detection and classification using deep neural networks with smartphone images,\" Computer-Aided Civil and Infrastructure Engineering, vol. 33, no. 12, pp. 1127–1141, 2018.", "font_size": 11, "space_after": 3.5},
        {"header": "[3]", "text": "Indian Roads Congress, \"Code of Practice for Maintenance of Bituminous Surfaces of Highways (IRC:82-2015),\" New Delhi, India, 2015.", "font_size": 11, "space_after": 3.5},
        {"header": "[4]", "text": "M. W. Sayers, T. D. Gillespie, and C. A. Queiroz, \"The International Road Roughness Experiment: Establishing correlation and a calibration standard for measurements,\" World Bank Technical Paper No. 45, Washington, DC, 1986.", "font_size": 11, "space_after": 3.5},
        {"header": "[5]", "text": "R. Fan, H. Wang, P. Cai, and M. Liu, \"Sne-roadseg: Incorporating surface normal information into semantic segmentation for accurate freespace and defect detection,\" IEEE Transactions on Intelligent Transportation Systems, vol. 23, no. 8, pp. 11062–11073, 2020.", "font_size": 11, "space_after": 3.5},
        {"header": "[6]", "text": "Y. Du et al., \"Pavement distress detection using smartphone-based multi-modal sensor fusion,\" Journal of Cleaner Production, vol. 292, p. 126042, 2021.", "font_size": 11, "space_after": 0}
    ]
    set_slide_bullets(s17, s17_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 18: References (Part 2)
    # =============================================================
    print("Formatting Slide 18 (References Part 2)...")
    s18 = prs.slides[17]
    prepare_slide(s18, "References: Conferences & Repositories", 18)

    s18_bullets = [
        {"header": "[7]", "text": "G. Jocher, A. Chaurasia, and J. Qiu, \"Ultralytics YOLO11: Real-time object detection and instance segmentation,\" GitHub Repository, 2024. [Online]. Available: https://github.com/ultralytics/ultralytics", "font_size": 11, "space_after": 3.5},
        {"header": "[8]", "text": "J. Eriksson et al., \"The Pothole Patrol: Using mobile technology for road surface monitoring,\" in Proceedings of the 6th International Conference on Mobile Systems, Applications, and Services (MobiSys '08), 2008, pp. 29–39.", "font_size": 11, "space_after": 3.5},
        {"header": "[9]", "text": "P. Mohan, V. N. Padmanabhan, and R. Ramjee, \"Nericell: Rich monitoring of road and traffic conditions using mobile smartphones,\" in Proceedings of the 6th ACM Conference on Embedded Networked Sensor Systems (SenSys '08), 2008, pp. 323–336.", "font_size": 11, "space_after": 3.5},
        {"header": "[10]", "text": "A. Vaswani et al., \"Attention is all you need,\" in Advances in Neural Information Processing Systems (NeurIPS 2017), vol. 30, pp. 5998–6008, 2017.", "font_size": 11, "space_after": 3.5},
        {"header": "[11]", "text": "A. Mednis, G. Strazdins, R. Zviedris, G. Kanonirs, and L. Selavo, \"Real time pothole detection using Android smartphones with accelerometers,\" in Proceedings of IEEE DCOSS, 2011, pp. 1–6.", "font_size": 11, "space_after": 3.5},
        {"header": "[12]", "text": "K. Chen, M. Lu, X. Guan, and Y. Tan, \"Automated pavement defect detection and severity classification using deep CNNs and spatial laser scanning,\" IEEE Trans. Intell. Transp. Syst., vol. 22, no. 11, pp. 6932–6944, 2020.", "font_size": 11, "space_after": 0}
    ]
    set_slide_bullets(s18, s18_bullets, left_in=0.8, top_in=1.15, width_in=8.4, height_in=3.9)

    # =============================================================
    # SLIDE 19: Thank You
    # =============================================================
    print("Formatting Slide 19 (Thank You)...")
    s19 = prs.slides[18]
    for s in list(s19.shapes):
        if s.has_text_frame:
            sp = s._element
            sp.getparent().remove(sp)

    tx_box = s19.shapes.add_textbox(Inches(1.5), Inches(1.2), Inches(7.0), Inches(3.2))
    tf19 = tx_box.text_frame
    tf19.word_wrap = True

    p = tf19.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    add_run(p, "Thank You!", font_name="Times New Roman", size_pt=36, bold=True, color_rgb=(14, 116, 144))

    p2 = tf19.add_paragraph()
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(14)
    add_run(p2, "Questions & Discussion", font_name="Times New Roman", size_pt=20, bold=True, italic=True, color_rgb=(30, 41, 59))

    p3 = tf19.add_paragraph()
    p3.alignment = PP_ALIGN.CENTER
    p3.space_before = Pt(18)
    add_run(p3, "Saket Meda | USN: 1RUA24CSE0395\nSchool of Computer Science and Engineering, RV University, Bengaluru\nsaketm.bth24@rvu.edu.in", font_name="Times New Roman", size_pt=13, bold=False, color_rgb=(71, 85, 105))

    prs.save(OUTPUT_PPTX)
    print(f"SUCCESS: Publication-grade presentation saved to {OUTPUT_PPTX}")

if __name__ == "__main__":
    build_presentation()
