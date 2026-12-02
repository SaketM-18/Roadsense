# RoadSense — Complete Presentation & Viva Master Guide

**Presenter:** Saket M | **USN:** `1RUA24CSE0395` | **Target Time:** 4.5 to 5 Minutes + Live Demo

> **How to Use This Guide:** This document is split into **3 clear parts**:
> - **Part 1:** Slide-by-Slide Script & Explanation (Slides 1 to 10)
> - **Part 2:** Complete Project Deep-Dive (All 6 Core Parts + Every Doubt You Asked)
> - **Part 3:** Viva & Technical Judge Q&A Bank (with Plain-English Answers)

---

# PART 1: SLIDE-BY-SLIDE SCRIPT & EXPLANATION

---

## Slide 1: Title Slide — Turning Any Smartphone into a Smart Road Auditor
**Target Time:** `0:00 – 0:20` (20 seconds)

### What to Say (Script)
> *"Good morning everyone. I am Saket M, and today I am presenting RoadSense. It is a simple system that turns any normal smartphone mounted on a scooter or car into a smart road auditor. It automatically detects potholes, builds a live road health map, and generates clear repair sheets for city crews using just a mounted phone."*

### Explanation of This Slide
- **Purpose:** Hook the audience in 20 seconds without using any technical jargon.
- **Visuals on Slide:** Two unmistakable, severe street potholes detected by our AI with tight green polygon outlines (`83%` and `86%`), plus your name (`Saket M`) and USN (`1RUA24CSE0395`).
- **Delivery Tip:** Point briefly to the right card when you say *"automatically detects potholes"* so judges immediately see real AI output on Slide 1.

---

## Slide 2: The Problem — Bad roads hurt everyone, and fixing them is slow
**Target Time:** `0:20 – 0:50` (30 seconds)

### What to Say (Script)
> *"Let us look at who actually suffers from broken roads. First, everyday commuters, especially scooter riders who face sudden crashes and vehicle damage, especially in the rain or under tree shadows. Second, city engineers, because citizen complaints only have vague street names and no photos, so engineers must visit every spot manually just to verify it. Third, repair contractors, who do not know how big the pothole is beforehand. They bring the wrong amount of bitumen or send a huge lorry into a narrow lane, forcing 2 to 3 repeat trips."*

### Explanation of This Slide
- **Purpose:** Show practical, real-world empathy for all 3 stakeholders (Commuters, City Engineers, Repair Contractors).
- **Visuals on Slide:** Three clean cards highlighting Safety & Damage, Slow Verification, and Wasted Trips.
- **Delivery Tip:** Emphasize the **narrow lane + big lorry** example — judges love practical Indian-street thinking.

---

## Slide 3: Proof the Problem Exists — This is not a small issue. It is a daily crisis.
**Target Time:** `0:50 – 1:15` (25 seconds)

### What to Say (Script)
> *"This is not just a minor annoyance. Official Ministry of Road Transport reports show pothole crashes rising every year, crossing 4,800 crashes and 2,161 deaths in India in 2023 alone. Right here in Bengaluru, BBMP logs over 15,000 potholes every monsoon, and most of those complaint logs have zero photos and zero size estimates."*

### Explanation of This Slide
- **Purpose:** Back up the problem with official government data (MoRTH & BBMP) so it is clearly proven, not just an opinion.
- **Visuals on Slide:** Custom bar chart showing rising crashes (`3,564 → 4,800`) and deaths (`1,471 → 2,161`) from 2020 to 2023, paired with 3 big stat cards (`2,161`, `15,000+`, `0 Photos`).

---

## Slide 4: Cost of the Problem — Existing road audits are too expensive to run often
**Target Time:** `1:15 – 1:40` (25 seconds)

### What to Say (Script)
> *"So why do cities not audit roads every week? Because commercial laser LiDAR survey vans cost around 2 Crore rupees each, so cities cannot scale them. Without data, public money leaks in three ways: crews waste fuel on repeat trips, heavy lorries get sent into narrow lanes where a small auto with 10 kg of mix would finish in 15 minutes, and a small 400 rupee crack ignored for two months turns into a deep 2,500 rupee road failure."*

### Explanation of This Slide
- **Purpose:** Show the economic pain point — both survey hardware cost AND wasted maintenance money.
- **Visuals on Slide:** Log-scale cost comparison chart (`Rs. 2.0 Crore` LiDAR van vs `Rs. 18 Lakhs/yr` manual team vs `Rs. 15,000` RoadSense smartphone — **over 99% cheaper**).

---

## Slide 5: Our Solution — Simple as mounting a phone and driving
**Target Time:** `1:40 – 2:05` (25 seconds)

### What to Say (Script)
> *"Our solution is built to be very simple. Step 1: Mount any regular smartphone on a scooter or car dashboard and tap New Survey. Step 2: Drive normally — no manual calibration needed. Step 3: RoadSense automatically ignores tree shadows, parked cars, and speedbreakers so only real damage stays. Step 4: It outputs a Green, Yellow, and Red Google Map plus a printable repair PDF with photos, exact bitumen weight, and direct Google Maps links."*

### Explanation of This Slide
- **Purpose:** Explain the product in 100% plain English so someone with zero technical background understands it instantly.
- **Visuals on Slide:** 4 numbered step cards (`01 Mount Any Phone`, `02 Drive Normally`, `03 Smart Filtering`, `04 Instant Repair Sheet`).

---

## Slide 6: Technical Architecture — How the AI + Physics pipeline works under the hood
**Target Time:** `2:05 – 2:45` (40 seconds)

### What to Say (Script)
> *"Now let me briefly explain how it works under the hood. RoadSense runs a 5-stage pipeline that combines what the camera sees with what the suspension feels. First, we capture video, GPS, and 40Hz IMU vibration. Second, our Gated Vision cascade runs fast YOLOv8 as a gatekeeper, and only triggers YOLO11-Seg to draw the exact polygon when both overlap with IoU of at least 0.20. Third, our Vibration Engine uses hardware IMU — or Lucas-Kanade optical flow if a phone has no accelerometer — while pitch gyro filters out speedbreakers. Fourth, Haversine DBSCAN merges nearby GPS points within 8 to 12 meters to remove GPS drift. Finally, we compute ASTM PCI scores, IRC repair codes, realistic bitumen weight using Inverse Perspective Mapping, and generate the Map and PDF."*

### Explanation of This Slide
- **Purpose:** First technical slide — proves real systems engineering (Computer Vision + Physics + Geospatial Clustering + Civil Standards).
- **Visuals on Slide:** 5-stage pipeline cards across the top, plus 3 bottom highlight boxes (`Lookahead Sync`, `Speedbreaker Filter`, `Realistic Bitumen`).

---

## Slide 7: Real World ML Iteration — Solving Indian street false alarms with data
**Target Time:** `2:45 – 3:15` (30 seconds)

### What to Say (Script)
> *"Here is the biggest real-world ML lesson we learned on Bengaluru streets. When we tested YOLO11-Seg by itself on 100 real street frames, it gave 67% giant false-alarm blobs like you see in the top-left photo, and ran 3.3 times slower — mostly because of tree shadows and close-up training bias. By gating it with YOLOv8, masking out the top 36% sky and bottom 25% handlebar, and adding a bright-spot shadow filter, we dropped giant false alarms from 67% to 0%, made it 3.3 times faster, and got clean polygon outlines on real potholes."*

### Explanation of This Slide
- **Purpose:** Second technical slide — your strongest engineering proof! Judges love seeing a real benchmark and a real failure you diagnosed and fixed.
- **Visuals on Slide:** Left side = custom benchmark chart (`67% → 0%` false alarms, `1,438 ms → 440 ms`). Right side = real **Before vs After** photos (`Before: Ungated Blob 94%` vs `After: Exact Polygon Mask`, plus monsoon street pothole and Bengaluru street crack).

---

## Slide 8: Live Product Demo — Let us see RoadSense in action
**Target Time:** `3:15 – 4:15` (60 seconds)

### What to Say (Script)
> *"Let me show you RoadSense live."*
> *(Switch to Chrome `http://localhost:8000`)*
> *"Here is our Command Center showing 4 real Bengaluru test rides covering 3.5 km — 45 verified hazards, 30 severe, 152.8 kg of cold-mix bitumen, and a Rs. 20,374 estimated budget. If I open Test Run two, you can zoom straight into Google Maps street level to see Green smooth stretches and Red severe zones. Scrolling down, every RED zone matches a verified road photo 1-to-1. Finally, clicking Download Municipal PDF produces a work order where a contractor can click Open in Google Maps and navigate straight to the exact pothole."*
> *(Optional 15s: Hold up phone with Netlify HTTPS link showing live `New Survey` camera/sensor screen.)*

### Explanation of This Slide
- **Purpose:** Transition smoothly to the live demo, and act as a visual backup if Wi-Fi or projector lags.
- **Visuals on Slide:** Live screenshots of your **current RoadSense Command Center**, your **live Bengaluru Citywide Hazard Map**, and a verified severe pothole polygon.

---

## Slide 9: Real World Impact — Before vs After RoadSense
**Target Time:** `4:15 – 4:40` (25 seconds)

### What to Say (Script)
> *"To sum up the practical impact: survey hardware cost drops by over 99% from a 2 Crore LiDAR van to a normal 15,000 rupee smartphone. Inspection time drops from days of manual visits to minutes. Most importantly, contractors know the exact bitumen weight — 1 to 14 kg per hole — before leaving the yard, so for narrow lanes they send a small auto instead of a lorry and finish the repair in one trip."*

### Explanation of This Slide
- **Purpose:** Clean side-by-side comparison across 5 constraints (Cost, Time, Material Planning, Narrow Street Dispatch, Audit Proof).

---

## Slide 10: What's Next & Q&A — Built to scale across every Indian city
**Target Time:** `4:40 – 5:00` (20 seconds)

### What to Say (Script)
> *"Looking ahead, we already compressed our vision model to a 10.96 MB INT8 ONNX file — 74% smaller — ready to run directly on a phone. Cities can mount these on existing garbage trucks, buses, or delivery bikes to audit the whole city every week for almost zero cost, and even auto-close tickets when a second ride feels smooth asphalt over a repaired spot. Thank you for listening, and I would love to take your questions."*

### Explanation of This Slide
- **Purpose:** End strong with real scalability + clear closing contact card (`Saket M | USN: 1RUA24CSE0395 | github.com/SaketM-18/Roadsense`).

---

<div class="page-break"></div>

# PART 2: COMPLETE PROJECT DEEP-DIVE (6 CORE PARTS + ALL YOUR DOUBTS)

---

## Core Part 1: The Big Picture & End-to-End Architecture
RoadSense solves a broken civic workflow by combining **two independent senses** — **Vision (Camera)** and **Feel (Vibration)** — plus **GPS**, all from one normal smartphone:
1. **Capture (Smartphone PWA):** Records road video, GPS coordinates, and 40Hz accelerometer (`accel_z`) + gyroscope (`gyro_y`).
   - *Your Doubt — Why did we host `main/survey_app` on Netlify for the phone?* Mobile browsers (Android Chrome / iOS Safari) **block camera, GPS, and motion sensors on plain HTTP**. Uploading only `main/survey_app` (~3 MB) to Netlify gives instant **HTTPS** so you can demonstrate live phone recording, while your laptop (`localhost:8000`) runs the Python FastAPI backend for rides, DBSCAN, and PDF generation.
2. **Vision Filtering:** Masks out sky/cars/handlebars and runs our **Gated Hybrid AI** (`YOLOv8` → `YOLO11-Seg`).
3. **Vibration Physics:** Confirms real physical impact via hardware IMU or optical-flow Visual-IMU, and separates speedbreakers using pitch gyro.
4. **Geospatial Deduplication:** Merges repeated frames and multi-ride GPS drift using **Haversine DBSCAN**.
5. **Actionable Municipal Output:** Interactive Google Maps dashboard + printable **Municipal PDF Work Order** with photos, IRC codes, bitumen kg, cost, and clickable Google Maps navigation links.

---

## Core Part 2: Computer Vision & Our Gated Hybrid AI
- **Why not just one model?**
  - **July `YOLOv8` (`pothole_yolov8.pt`, 21.5 MB):** Fast (`426 ms/frame` CPU), **0% giant blob false alarms**, but outputs rectangular bounding boxes only.
  - **`YOLO11-Seg` (`pothole_yolo11_seg.pt`, 43.1 MB):** Draws pixel-accurate polygon contours for area calculation, **BUT** when run alone on 100 real Bengaluru frames it was **3.4× slower (`1,438 ms/frame`)** and had **67% giant false-alarm blobs** (6 of 9 hits painted the whole road!) due to top-down close-up training bias.
- **Our Gated Hybrid Cascade Solution:**
  1. **ROI Corridor Masking:** Crops out the **top 36%** (sky, buildings, gates, parked cars) and **bottom 25%** (scooter handlebar/front fender).
  2. **Stage 1 Gatekeeper (`YOLOv8`):** Runs first (`conf >= 0.50`). If YOLOv8 sees nothing, Stage 2 is skipped completely (saving 70% compute!).
  3. **Bright-Spot-in-Shadow Filter:** Rejects boxes where bright sunlit pixels (`>205`) exceed `16%` or inner brightness is higher than the surrounding border by `+12` (dappled sunlight through Bengaluru trees is *brighter* than shaded asphalt; real potholes are darker/rougher).
  4. **Daylight Enhancement Gating:** CLAHE / Zero-DCE night enhancement only triggers when road brightness `< 65` (night/dusk), never distorting bright daylight shadows.
  5. **Stage 2 Polygon Refiner (`YOLO11-Seg`):** Runs *only* on YOLOv8-confirmed frames and attaches a polygon **only if both models agree (`IoU >= 0.20`) and polygon area `<= 18%` of frame**.
  - **Result:** Giant blob false alarms dropped **67% → 0%**, speed jumped **3.3× faster (`~440 ms/frame`)**.

---

## Core Part 3: Vibration Physics, Hardware IMU & Visual-IMU Fallback
- **Hardware IMU Mode (Ride `Four`):**
  - Uses 40Hz vertical acceleration (`accel_z`) + pitch angular velocity (`gyro_y`) + Butterworth bandpass filter (`5–18 Hz`).
  - **Self-Calibrating Trimmed Baseline:** Learns the vehicle's normal road texture automatically by speed bin — works on any scooter or car with zero manual calibration.
  - **Lookahead Time Sync (`t_impact = t_vision + d / v`):** A camera spots a pothole ~3.5 meters ahead, and the front tire hits it ~0.5 seconds later. Lookahead sync pairs the exact camera frame with the exact wheel impact!
  - **Speedbreaker Filter (`|gyro_y| > 40 deg/s`):** A speedbreaker pitches the scooter upward then downward smoothly; a pothole is a sharp downward drop. Speedbreakers are automatically tagged as **IRC:99-2018** instead of severe potholes.
- **Visual-IMU Optical-Flow Mode (Rides `one`, `two`, `Three`):**
  - *Obstacle we hit:* Three of our real Bengaluru recordings only had GPS + video (no hardware `accel_z` column).
  - *How we solved it:* Built `extract_visual_imu_z_scores()` using **Lucas-Kanade optical flow** on the raw unstabilized video to measure frame-to-frame vertical camera shake (`dy`). Comparing a **1.0-second rolling median** against the full-ride median & standard deviation cleanly keeps smooth streets **Green (0% flagged)** and flags genuinely bumpy stretches **Yellow / Orange / Red** without any hardcoding.

---

## Core Part 4: DBSCAN Clustering, 10m Segments & Evidence Photo Alignment
- **Haversine DBSCAN (`eps = 8m–12m`):** Because video detects the same pothole across multiple consecutive frames and phone GPS drifts by 3–6 meters across passes, DBSCAN merges nearby detections into **one canonical hazard** so we never double-count.
- **Your Doubt — *"A pothole isn't 10 meters wide — why does the map show 10m segments?"***
  - **Clear Answer:** A single 10-meter stretch of an Indian road often contains **3 to 4 closely spaced potholes or continuous broken asphalt**. On a city map, trying to draw tiny 30 cm dots overlaps into unreadable clutter. Coloring **10-meter road segments** (Green = smooth, Yellow = worn, Red = severe) gives engineers an instant macro view of **corridor health**, while the **Visual Evidence Gallery** and **PDF Work Order** give the exact pinpoint GPS coordinates and unwarped full-frame photo for each specific severe zone inside that segment.
- **Your Doubt — *"Why didn't the number of RED zones match the number of SEVERE photos before, and why were photos tilted/missing?"***
  - **How we solved it:** (1) Captured shock photos directly from raw unstabilized `.webm` video (removing black warp borders), (2) dynamically sized badge text with `cv2.getTextSize()` so labels never clip, (3) enforced **ride-isolated filenames** (`one_*`, `two_*`, `three_*`, `four_*`) and **1-to-1 alignment** between every contiguous RED map zone and a verified SEVERE photo (e.g., Ride `two`: 6 RED zones = 6 SEVERE photos), and (4) added `/api/evidence/{filename}` fallback in `server.py`.
- **Why Indoor Ride `Five` is excluded:** `main/test/Five` was an indoor marble hallway test with decorative floor tiles — kept on disk as requested, excluded from `/api/rides` and `spatial_cluster.py`.

---

## Core Part 5: Civil Engineering Standards & Realistic Bitumen Math
- **ASTM D6433 PCI (0–100):** Pavement Condition Index computed from **deduplicated unique hazards** per km.
- **ASTM E1926 IRI (m/km):** International Roughness Index estimating suspension roughness.
- **IRC Maintenance Codes:**
  - **Severe (`IRC:82-Clause 6.4`):** Deep square milling, edge priming & cold-mix bituminous infill.
  - **Moderate (`IRC:SP:77-Clause 4.1`):** Cold-mix bituminous patching & roller compaction.
  - **Low (`IRC:82-Clause 5.2`):** Surface seal coating & crack sealing.
  - **Speedbreaker (`IRC:99-2018`):** Traffic-calming profile audit & thermoplastic striping.
- **Bitumen Volume & Mass Math:**
  - Inverse Perspective Mapping (IPM) converts pixel box/polygon size to ground-plane area (`cm²`).
  - Parabolic cavity volume: `V (liters) = 0.5 × Area (cm²) × Depth (cm) × 10^-3`
  - Cold-mix bitumen mass: `Mass (kg) = V × 2.35 kg/L`
  - **Obstacle we solved:** Originally, summing raw 0.5-second rows + unconstrained IPM boxes inflated total bitumen to **6,000+ kg**. Capping physical pothole bounds (`150–3,500 cm²`, `2.0–6.5 cm` depth, `0.7–18.0 kg` per hole) and summing only on **deduplicated canonical clusters** brought citywide totals to a realistic **152.8 kg** across **45 verified hazards** (`Rs. 20,374` budget).

---

## Core Part 6: Training Strategy, Datasets, Real Results & All 6 Obstacles Solved (Today's Doubts)

### A. Datasets Used (The 3-Layer Answer)
1. **Base Pothole Dataset (`6,704 images`):** Roboflow pothole benchmark split cleanly into **5,872 train / 555 validation / 277 unseen test** images (`mixed_dataset`).
2. **Indian Hard-Negative Shadow Set (`55 custom frames`):** Real Bengaluru tree-shadow & dappled-light frames (`shadow_dataset`) labeled with `0 potholes` to fight Indian road false alarms.
3. **Real Bengaluru Field Dataset (`4 live scooter rides, 3.5 km`):** Synchronized video + GPS + IMU recorded on actual Bengaluru streets (`one`, `two`, `Three`, `Four`).

### B. What Type of Training We Did & Why
1. **Transfer Learning + Fine-Tuning (`YOLOv8` & `YOLO11-Seg`):** Started from pretrained COCO weights and fine-tuned on our 6,704-image pothole dataset — avoids needing 100,000+ images and expensive cloud GPUs.
2. **Hard-Negative Shadow Fine-Tuning (`shadow_tuning` & `mixed_tuning`):** Mixed the 55 empty-label Bengaluru shadow frames into fine-tuning so the detector explicitly learns dark shadows are background.
3. **Supervised Vibration ML (`Random Forest` + `Stacked Fusion`) + Unsupervised Baseline:** Trained classifiers on `accel_z` / `gyro_y` features to classify Smooth vs. Pothole vs. Speedbreaker, backed by a self-calibrating trimmed Z-score baseline that adapts to any vehicle automatically.
4. **Post-Training Quantization (`INT8 ONNX`):** Compressed 32-bit weights (`43.1 MB`) down to 8-bit integers (`10.96 MB` — **74% smaller**) for direct on-phone edge execution.

### C. Key Results to Remember
- **ML Benchmark (100 real Bengaluru frames on CPU):** Giant false alarms **67% → 0%**, speed **1,438 ms → 440 ms (3.3× faster)**.
- **Live Bengaluru Field Audit:** **4 rides / 3.5 km**, **45 verified hazards** (`30 severe`), **152.8 kg** total bitumen, **Rs. 20,374** budget, **1-to-1** RED-zone-to-SEVERE-photo match.
- **Edge Model Size:** **10.96 MB INT8 ONNX** (74% smaller).

### D. Four ML Metric Terms (1-Line Plain Definitions)
- **Precision:** Out of everything the model flagged as a pothole, how many were *actually* potholes? (High precision = fewer false alarms.)
- **Recall:** Out of all the real potholes on the road, how many did the model *catch*? (High recall = fewer missed potholes.)
- **IoU (Intersection over Union):** Overlap between two boxes (`0%` to `100%`). We require `IoU >= 0.20` between YOLOv8 and YOLO11-Seg before attaching a polygon.
- **Domain Shift / Overfitting:** Scoring well on clean online datasets but struggling on real Bengaluru streets due to camera angle and tree shadows — solved via ROI masking, shadow hard negatives, and our gated cascade.

### E. Summary Table: 6 Real Obstacles & How We Solved Them
| # | Obstacle | Root Cause | Solution |
| :---: | :--- | :--- | :--- |
| **1** | Tree shadows caused false alarms | Bengaluru canopy sunlight creates crater-like dark patches | 55 shadow hard negatives + Top 36% / Bot 25% ROI mask + bright-spot shadow filter |
| **2** | `YOLO11-Seg` giant street blobs (67%) & slow speed | Top-down close-up training bias on angled scooter video | Gated Hybrid Cascade (`YOLOv8` gatekeeper + `YOLO11-Seg` only if `IoU >= 0.20` & area ≤ 18%) → **0% blobs, 3.3× faster** |
| **3** | 3 rides missing hardware `accel_z` | Mobile browser / dashcam recorded GPS + video only | Lucas-Kanade **Visual-IMU optical flow** (`dy` 1.0s median vs full-ride baseline) |
| **4** | Speedbreakers triggered pothole spikes | Both cause high vertical `accel_z` spikes | Pitch gyro filter (`|gyro_y| > 40 deg/s`) tags humps under `IRC:99-2018` |
| **5** | Duplicate counts & 6,000+ kg bitumen bug | Multi-frame counts + GPS drift + unconstrained IPM boxes | Haversine **DBSCAN (`8m–12m`)** + physical bounds (`1–14 kg/hole`) → **152.8 kg** citywide |
| **6** | Map tile blocks (`403` / API key / z17 cap) & warped photos | Free tile limits + stabilized video warp borders | **Google Streets (Zoom 20)** + raw unwarped `.webm` frame capture + 1-to-1 photo alignment |

---

<div class="page-break"></div>

# PART 3: VIVA & TECHNICAL JUDGE Q&A BANK

---

## A. Practical & Product Judge Questions

1. **Q: Why does a city engineer need a PDF work order instead of just a map?**
   **A:** Field repair contractors don't carry laptops — they work off printable or WhatsApp work orders. Our PDF gives them the exact road photo, exact bitumen kg to load onto the vehicle, IRC repair method, and a clickable Google Maps link straight to the pothole.

2. **Q: How is RoadSense better than existing commercial solutions?**
   **A:** Commercial laser-LiDAR survey vans cost ₹1.5 to 3 Crore and require specialist crews. RoadSense runs on a **₹15,000 smartphone** mounted on existing municipal scooters or garbage trucks — **over 99% cheaper** — enabling weekly citywide monitoring.

3. **Q: Perfect roads don't exist in India — doesn't your app flag every minor bump?**
   **A:** No. Our self-calibrating trimmed baseline learns normal Indian asphalt texture so ordinary roads stay **Green**. Only statistically significant shocks (`Z >= 1.1` sustained shake or `Z >= 2.5` impact) are flagged, and Severe is reserved for genuine structural damage.

4. **Q: What about privacy since you are recording public streets?**
   **A:** Our pipeline includes an on-device privacy anonymizer (`anonymize_privacy_regions`) that blurs faces and vehicle license plates before saving evidence photos.

5. **Q: Why did you choose 10-meter segments on the map when a pothole is smaller than 10 meters?**
   **A:** A 10m stretch of a bad Indian street often has 3 to 4 potholes or continuous crumbling asphalt. Coloring 10m segments gives a clear corridor-level view on the map, while each severe zone links directly to an exact GPS pin and photo in the Evidence Gallery and PDF.

---

## B. Technical & ML Judge Questions

6. **Q: What dataset did you use? Did you test on real Indian roads or just online images?**
   **A:** Three layers: (1) a 6,704-image Roboflow pothole dataset (`5,872 train / 555 val / 277 test`) for base transfer learning, (2) 55 custom Bengaluru tree-shadow hard negatives to reduce false alarms, and (3) 4 real Bengaluru scooter rides (`3.5 km`) with synchronized video, GPS, and IMU for end-to-end field testing.

7. **Q: Why use BOTH YOLOv8 and YOLO11-Seg instead of just YOLO11-Seg?**
   **A:** On our 100-frame Bengaluru benchmark, YOLO11-Seg alone was 3.4× slower (`1,438 ms/frame`) and hallucinated giant road-sized blobs **67%** of the time. Using YOLOv8 as a fast Stage-1 gatekeeper and only accepting YOLO11-Seg polygons when both overlap (`IoU >= 0.20`) dropped giant false alarms to **0%** and ran **3.3× faster**.

8. **Q: How do you separate a pothole from a speedbreaker?**
   **A:** Using the pitch gyroscope (`gyro_y`). A speedbreaker pitches the vehicle smoothly upward then downward (`|gyro_y| > 40 deg/s`), while a pothole causes a sharp vertical drop without sustained hump pitch. Speedbreakers are tagged separately under `IRC:99-2018`.

9. **Q: What if a phone or dashcam does not provide accelerometer (`accel_z`) data?**
   **A:** Our **Visual-IMU fallback** extracts Lucas-Kanade optical-flow vertical camera shake (`dy`) from the raw video using a 1.0-second rolling median compared against the full-ride baseline. That's how Rides `one`, `two`, and `Three` still generate accurate roughness maps.

10. **Q: How do you avoid counting the same pothole 10 times across frames or rides?**
    **A:** Two-stage deduplication: within a single ride, temporal tracking + 12m spatial clustering collapses repeated frames; across multiple rides, **Haversine DBSCAN (`eps = 8m`)** merges overlapping GPS pins into one canonical hazard.

11. **Q: How do you calculate bitumen weight and repair cost?**
    **A:** Inverse Perspective Mapping (IPM) projects pixel area onto the ground plane, computes parabolic cavity volume (`0.5 × Area × Depth`), multiplies by compacted cold-mix bitumen density (`2.35 kg/L`), caps to realistic pothole bounds (`1–14 kg`), and applies CPWD unit rates.

12. **Q: Can this run directly on a phone without a laptop server?**
    **A:** Yes — we already exported an **INT8 quantized ONNX model of 10.96 MB** (74% smaller than the 43.1 MB FP32 model), ready for direct on-device edge inference.

---

## C. Honest Fallback Template (If You Truly Don't Know an Answer)
> *"I haven't tested that specific edge case yet — our current field validation focused on daytime Bengaluru neighborhood streets across 4 rides. The next step I would take to verify that is to collect a small labeled sample for that condition and benchmark it the same way we did for tree shadows."*
