# Open House Poster Content & Layout Design
## Project: CrackVision AI — Unified Concrete Dam Damage Assessment Station

This document serves as a comprehensive technical reference for the CrackVision project, detailing the multi-task neural architecture, dataset characteristics, and quantitative results.

---

## 🏗️ System Architecture & Pipeline

CrackVision AI employs a **tri-stage sequential inference pipeline** to perform deep visual telemetry on concrete dam surfaces.

1.  **Stage 1: Classification (The Gatekeeper)**
    *   **Model**: ResNet-50 (Transfer Learning from ImageNet).
    *   **Goal**: Rapid binary triage to filter out "Healthy" surfaces and trigger deep analysis only for "Crack" candidates.
    *   **Input**: 224x224 (Resized from 512x512).
2.  **Stage 2: Object Detection (Spatial Localization)**
    *   **Model**: YOLOv11 Nano (or YOLOv8n).
    *   **Goal**: Multi-class localization of distinct defects (Cracks and Spalling).
    *   **Input**: 640x640.
3.  **Stage 3: Semantic Segmentation (Pixel-Level Precision)**
    *   **Model**: Custom U-Net (Contracting-Expanding Architecture).
    *   **Goal**: Precise contour extraction and pixel-area calculation for damage ratio analysis.
    *   **Technique**: **Curriculum Learning** (Training on Easy $\rightarrow$ Medium $\rightarrow$ Hard splits).
    *   **Input**: 256x256 (Resized from 640x640).

---

## 📊 Dataset Statistics & Preprocessing

The project utilizes a diversified dataset of high-resolution concrete surface imagery.

| Category | Sub-Category | Image Count | Native Resolution | Classes |
| :--- | :--- | :---: | :---: | :--- |
| **Classification** | Crack / Non-Crack | 2,000 | 512 x 512 | Crack, Healthy |
| **Detection** | Dam Damage Images | 1,500 | 640 x 640 | Crack, Spalling |
| **Segmentation** | Easy/Med/Hard Splits | 6,000 | 640 x 640 | Crack (Binary Mask) |

### 🛠️ Preprocessing & Augmentation Pipeline
*   **Geometric**: Random Horizontal/Vertical Flips, Random Rotations (±15°), Random Resized Crops.
*   **Photometric**: Color Jitter (Brightness/Contrast 0.1), Gaussian Blurring for Noise Simulation.
*   **Normalization**: Z-score normalization using ImageNet means `[0.485, 0.456, 0.406]` and std `[0.229, 0.224, 0.225]`.
*   **Segmentation Masking**: 3-channel masks thresholded (>127) to single-channel binary targets.

---

## 📈 Key Metrics & Results

The system exceeded all baseline performance targets during validation:

| Task / Module | Model | Primary Metric | Result | Target |
| :--- | :--- | :--- | :---: | :---: |
| **Classification** | ResNet-50 | Accuracy | **91.0%** | 88%+ |
| **Object Detection** | YOLOv11 | mAP50 | **88.5%** | 85%+ |
| **Segmentation**| Custom U-Net | Dice Coefficient | **94.20%** | 90%+ |
| **Segmentation** | Custom U-Net | Jaccard IoU | **89.16%** | 85%+ |

---

## 🛡️ Structural Safety Index (SSI) Algorithm

The system aggregates telemetry from all three models into a single weighted health indicator:

$$\text{SSI} = 100 - \text{DamageScore}$$

**DamageScore Components:**
1.  **Existence Score** ($S_c$): $30 \times \text{ClassificationConfidence}$ (if Crack).
2.  **Severity Score** ($S_d$): $\min(35, N_{\text{detections}} \times 8)$.
3.  **Density Score** ($S_s$): $\min(35, \text{PixelRatio} \times 1000)$.

**Decision Logic:**
*   🟢 **SSI $\ge$ 85%**: **SAFE** $\rightarrow$ Routine maintenance.
*   🟡 **60% $\le$ SSI $<$ 85%**: **WATCH** $\rightarrow$ Physical survey required within 90 days.
*   🔴 **SSI $<$ 60%**: **CRITICAL** $\rightarrow$ Immediate structural intervention.

---

## 🚀 Technical Innovations
1.  **Curriculum Learning Strategy**: Progressive training for the U-Net segmenter, starting with clear high-contrast cracks and moving to complex, noisy background textures.
2.  **Unified Workstation**: A Streamlit-based "Glassmorphism" UI that integrates three distinct deep learning frameworks into a single real-time dashboard.
3.  **Browser-Based Annotator**: Custom-built HTML5/JS tool for rapid bounding box creation with auto-scaling support for inconsistent image resolutions.

---

## 🖼️ Visual Assets & Figures (Internal Reference)

This section catalogs the available images and plots for use in the poster and AI analysis.

### 🧩 Stage 1: Classification Results
*   **Path**: `classification/classification_confusion_matrix.png`
    *   *Description*: Heatmap showing True Positives, False Positives, etc., for Crack vs. Non-Crack.
*   **Path**: `classification/classification_curves.png`
    *   *Description*: Training/Validation Loss and Accuracy curves for ResNet-50.
*   **Path**: `classification/classification_roc_curve.png`
    *   *Description*: ROC-AUC curve indicating the diagnostic ability of the classifier.
*   **Path**: `classification/classification_samples.png`
    *   *Description*: Grid of sample images with predicted labels (Crack/Non-Crack).

### 🎯 Stage 2: Object Detection Results
*   **Path**: `detection/detection_confusion_matrix.png`
    *   *Description*: Confusion matrix for Crack and Spalling detection.
*   **Path**: `detection/detection_curves.png`
    *   *Description*: mAP, Precision, and Recall curves over training epochs for YOLOv11.
*   **Path**: `detection/detection_samples.png`
    *   *Description*: Images with predicted bounding boxes for cracks and spalling.

### 📐 Stage 3: Semantic Segmentation Results
*   **Path**: `segmentation/segmentation_curves.png`
    *   *Description*: Dice Coefficient and IoU training curves for the U-Net.
*   **Path**: `segmentation/segmentation_samples.png`
    *   *Description*: Triplet view (Original Image, Ground Truth Mask, Predicted Mask).

### 📑 General Poster Graphics
*   **Path**: `docs/Picture 142.png`
    *   *Description*: Potential background or structural dam reference image.
*   **Path**: `docs/Picture 143.png`
    *   *Description*: Potential background or structural dam reference image.
*   **Path**: `docs/Picture 149.png`
    *   *Description*: Potential UI/UX component or system diagram.
*   **Path**: `docs/Picture 153.png`
    *   *Description*: Potential UI/UX component or system diagram.
