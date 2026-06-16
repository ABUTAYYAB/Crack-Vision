# 🚧 CrackVision: Dam Structural Health AI Workstation
**Detailed Project Report**

**Authors:** ABU TAYYAB & AHMAD HASSAN  
**Course:** Advanced Computer Vision  
**Date:** June 2026

---

## 1. Executive Summary
CrackVision is an integrated computer vision framework designed for the automated inspection and structural health monitoring of concrete dams. By combining deep learning architectures for classification, detection, and segmentation, the system provides a unified pipeline to identify, localize, and quantify surface defects such as cracks and spalling. The project culminates in a premium Streamlit-based workstation that calculates a **Structural Safety Index (SSI)**, offering engineers a data-driven tool for infrastructure assessment.

---

## 2. Project Context & Objectives
Dam inspections are traditionally labor-intensive, hazardous, and prone to subjective interpretation. The primary objective of CrackVision is to modernize this process through:
*   **Automation:** Reducing the need for manual inspection in dangerous areas.
*   **Precision:** Utilizing state-of-the-art neural networks to achieve high-fidelity defect identification.
*   **Quantification:** Moving beyond "binary" assessments to pixel-level measurements of damage.
*   **Decision Support:** Providing an intuitive dashboard with safety metrics to prioritize maintenance.

---

## 3. Data Description
The project utilizes a multi-stage dataset approach tailored to each computer vision task:

### 3.1. Damage Classification Dataset
*   **Goal:** Binary identification of concrete surfaces as "Crack" or "Non-Crack".
*   **Structure:** Balanced sets of high-resolution images of healthy concrete and cracked surfaces.

### 3.2. Damage Detection Dataset
*   **Goal:** Localization of specific defect types using bounding boxes.
*   **Classes:** `Crack` and `Spalling`.
*   **Annotation:** Yolo-format text files containing normalized coordinates.

### 3.3. Damage Segmentation Dataset (Curriculum Learning)
*   **Goal:** Pixel-perfect mapping of defects.
*   **Structure:** Categorized into three difficulty levels:
    *   **Easy:** High-contrast, large cracks.
    *   **Medium:** Finer cracks with varied lighting.
    *   **Hard:** Low-contrast fissures and complex textures.
*   **Curriculum Strategy:** Rather than training on all images at once, the network was trained progressively:
    1.  **Phase 1:** Easy images only (4 epochs) to establish a baseline.
    2.  **Phase 2:** Easy + Medium images (4 epochs) to introduce moderate complexity.
    3.  **Phase 3:** Easy + Medium + Hard images (6 epochs) for final convergence on high-noise textures.
*   **Data Preparation:** A custom HTML5/JS tool, **DamAnnotator**, was developed for rapid bounding box creation with auto-scaling support for varying image resolutions.

---

## 4. Technical Methodology

### 4.1. Phase 1: Binary Classification (ResNet-50)
*   **Architecture:** ResNet-50 (Residual Network) with 50 layers.
*   **Rationale:** Skip-connections allow for training deep networks without gradient degradation.
*   **Training Details:** Fine-tuned from ImageNet weights, using Adam optimizer (lr=1e-4) and Cosine Annealing learning rate scheduling.

### 4.2. Phase 2: Object Detection (YOLOv11/v8)
*   **Architecture:** YOLO (You Only Look Once) - specifically YOLOv11/v8 Nano.
*   **Rationale:** Single-stage detector optimized for real-time speed.
*   **Loss Function:** Utilizes a joint loss consisting of Complete IoU (CIoU) for box regression and Distribution Focal Loss (DFL) for classification boundaries.

### 4.3. Phase 3: Semantic Segmentation (Custom U-Net)
*   **Architecture:** Encoder-Decoder U-Net with four double-convolution blocks.
*   **Loss Function:** A hybrid loss combining Binary Cross Entropy (BCE) and Dice Loss:
    $$\mathcal{L}_{\text{hybrid}} = \mathcal{L}_{\text{BCE}} + 1.2 \times \mathcal{L}_{\text{Dice}}$$
*   **Optimization:** This combination handles the severe class imbalance inherent in crack imagery (where the crack often occupies <1% of the total pixels).

---

## 5. Results & Evaluation

The system achieved industry-leading performance across all three pillars:

| Task | Metric | Value |
| :--- | :--- | :--- |
| **Classification** | Accuracy | **91.0%** |
| **Detection** | mAP@50 | **88.5%** |
| **Segmentation** | Dice Similarity Coefficient | **94.20%** |
| **Segmentation** | Mean IoU | **89.16%** |

### Visualization Assets
Training curves and confusion matrices are stored in:
*   `classification/`: `classification_curves.png`, `classification_confusion_matrix.png`, `classification_roc_curve.png`.
*   `detection/`: `detection_curves.png`, `detection_confusion_matrix.png`, `detection_pr_curve.png`.
*   `segmentation/`: `segmentation_curves.png`.

---

## 6. System Integration: The CrackVision Workstation

The frontend is a high-performance **Streamlit Workstation** (`app_streamlit.py`) designed for real-world field use.

### 6.1. Multi-Task Pipeline
When an image is uploaded:
1.  **ResNet-50** determines if the image contains damage.
2.  **YOLOv11** localizes cracks and spalling.
3.  **U-Net** generates a pixel mask and calculates the "Damage Density" (ratio of damaged pixels to total pixels).

### 6.2. Structural Safety Index (SSI) Algorithm
The system calculates a safety score out of 100% based on weighted inputs from all models:
*   **Base:** 100% (Healthy).
*   **Deduction 1:** Up to 30 points based on classification confidence.
*   **Deduction 2:** Up to 35 points based on the number of detected objects (YOLO).
*   **Deduction 3:** Up to 35 points based on damage density (U-Net).

**Status Thresholds:**
*   **SAFE (SSI ≥ 85%):** Routine monitoring recommended.
*   **WATCH (60% ≤ SSI < 85%):** Detailed inspection required.
*   **CRITICAL (SSI < 60%):** Immediate repair/intervention needed.

---

## 7. Installation & Setup

### Prerequisites
*   Python 3.10+
*   `uv` for dependency management (Recommended)

### Setup
```bash
# Clone the repository
git clone <repo-url>
cd CrackVision

# Install dependencies
uv pip install -r requirements.txt
```

### Usage
```bash
# Run the workstation
streamlit run app_streamlit.py
```

---

## 8. Future Directions
*   **3D Reconstruction:** Integrating Photogrammetry to map 2D defects onto 3D dam models.
*   **Temporal Analysis:** Tracking crack growth over time by comparing historical inspection logs.
*   **Edge Deployment:** Optimizing models for deployment on inspection drones using TensorRT or ONNX.

---

## 9. Conclusion
CrackVision demonstrates the power of unified multi-task learning in civil engineering. By providing a scalable, objective, and precise method for dam inspection, the project contributes significantly to the safety and longevity of critical water infrastructure.
