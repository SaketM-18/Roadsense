# RoadSense: A Multi-Modal Pavement Distress Perception Architecture via Dual-Wavelet Cross-Attention Fusion, Foveated Vision, and Quarter-Car State-Space Dynamics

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
$$\text{Mask}(x, y) = \sigma\left( \sum_{i=1}^{32} c_i \cdot \text{Prototype}_i(x, y) \right)$$

The loss function optimizes Complete IoU (CIoU) box loss, Varifocal classification loss, Distribution Focal Loss (DFL), and binary cross-entropy polygon segmentation mask loss:
$$\mathcal{L}_{\text{Total}} = \lambda_{\text{box}} \mathcal{L}_{\text{CIoU}} + \lambda_{\text{cls}} \mathcal{L}_{\text{VFL}} + \lambda_{\text{dfl}} \mathcal{L}_{\text{DFL}} + \lambda_{\text{seg}} \mathcal{L}_{\text{BCE}}$$

### B. Foveated SAHI Perspective Corridor Tiling
Dynamically crops a high-resolution telephoto slice centered strictly along the calibrated vehicle roadway trajectory corridor, merged via Non-Maximum Suppression with distance-weighted IoU, extending detection range beyond 25 meters.

---

## V. Suspension State-Space Dynamics & Wavelet Shocklets
### A. Quarter-Car 2-DOF Mechanical Model
The governing equations for sprung mass $m_s$ and unsprung mass $m_u$ are:
$$m_s \ddot{z}_s + c_s (\dot{z}_s - \dot{z}_u) + k_s (z_s - z_u) = 0$$
$$m_u \ddot{z}_u - c_s (\dot{z}_s - \dot{z}_u) - k_s (z_s - z_u) + k_t (z_u - z_r) = 0$$

An on-the-fly Recursive Least Squares (RLS) filter fits an AR-2 model:
$$\ddot{z}_s[k] = c_1 \ddot{z}_s[k-1] + c_2 \ddot{z}_s[k-2] + e[k]$$
extracting natural frequency $f_n = 5.0\text{ Hz}$ and damping ratio $\zeta = 0.571$. Inverse state-space filtering deconvolves $\ddot{z}_s$ to reconstruct true road elevation $z_r(t)$ and dynamic International Roughness Index (IRI).

### B. Dual Morlet-Ricker Wavelet Shocklet Filterbanks
$$\psi_{\text{Morlet}}(t) = \pi^{-1/4} \exp(j \omega_0 t) \exp(-t^2/2)$$
$$\psi_{\text{Ricker}}(t) = \frac{2}{\sqrt{3}\pi^{1/4}} (1 - t^2) \exp(-t^2/2)$$

---

## VI. Cross-Attention Fusion & Stacked Meta-Learning
Visual embeddings $F_{\text{vis}} \in \mathbb{R}^{N_v \times d}$ and IMU shocklet tokens $F_{\text{imu}} \in \mathbb{R}^{T \times d}$ ($d=64$) interact via multi-head cross-attention:
$$\text{Attention}(Q, K, V) = \text{Softmax}\left( \frac{Q K^T}{\sqrt{d_k}} \right) V$$
where $Q = F_{\text{vis}} W_Q$ and $K, V = F_{\text{imu}} W_{K, V}$. The network is optimized using Binary Focal Loss with Logits:
$$\mathcal{L}_{\text{Focal}} = -\alpha_t (1 - p_t)^\gamma \log(p_t), \quad (\gamma=2.0, \alpha=0.75)$$

The Stacked Meta-Learner combines predictions via regularized logistic regression:
$$P = \sigma\left( 3.719 P_{\text{Trans}} + 1.375 P_{\text{GBDT}} - 0.037 \Delta z_{\text{SSM}} + 2.068 \right)$$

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
