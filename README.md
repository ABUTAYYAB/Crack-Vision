# 🚧 CrackVision: Dam Structural Health AI Workstation

CrackVision is a unified, multi-task computer vision framework designed for the automated inspection and structural assessment of concrete dams. It integrates state-of-the-art deep learning models for classification, detection, and pixel-level segmentation of surface defects.

---

## 🚀 Project Overview

Dam inspections are traditionally manual, hazardous, and subjective. CrackVision automates this process by providing:
1.  **Binary Damage Classification:** Quickly determines if a concrete surface is cracked or healthy.
2.  **Object Detection:** Localizes and labels individual cracks and spalling regions.
3.  **Semantic Segmentation:** Generates precise, pixel-perfect masks of cracks to calculate surface area and severity.
4.  **Interactive Workstation:** A premium Streamlit dashboard for real-time inference and inspection logging.

---

## 🧠 Model Architectures & Why We Used Them

| Task | Model | Why This Model? |
| :--- | :--- | :--- |
| **Classification** | **ResNet-50** | Deep residual connections prevent gradient degradation and allow for complex feature extraction from high-res concrete textures. |
| **Detection** | **YOLOv11/v8** | Ultra-fast, single-stage detector ideal for real-time inspection. Decoupled heads provide high precision for long, thin crack lines. |
| **Segmentation** | **Custom U-Net** | Contracting-Expanding path architecture allows for both high-level context (where is the crack?) and fine-grained detail (where is the exact edge?). |

---

## 📈 Methodology & Achieved Results

We employed a **Curriculum Learning** strategy for segmentation, training the model on progressively harder images (Easy → Medium → Hard) to ensure robust convergence.

### Performance Metrics
| Phase | Metric | Target | **Result Achieved** |
| :--- | :--- | :---: | :---: |
| **Classification** | Accuracy | 88.0%+ | **91.0%** |
| **Detection** | mAP50 (Mean Avg Precision) | 85.0%+ | **88.5%** |
| **Segmentation** | Dice Similarity Coefficient | 90.0%+ | **94.20%** |
| **Segmentation** | Mean IoU (Jaccard Index) | 85.0%+ | **89.16%** |

---

## 🛠️ Installation & Setup (Using `uv`)

This project uses `uv` for extremely fast dependency management and environment isolation.

### 1. Prerequisites
- Python 3.10+
- `uv` installed ([Install instructions](https://github.com/astral-sh/uv))

### 2. Environment Setup
Clone the project and run the following command to create a virtual environment and install all dependencies automatically:
```bash
uv pip install -r requirements.txt
```

### 3. Running the Workstation
To launch the interactive dashboard, run:
```bash
.venv/bin/streamlit run app_streamlit.py
```

---

## 🖥️ Workstation Features
- **Structural Safety Index (SSI):** An automated algorithm that calculates a safety score based on combined model outputs.
- **Interactive Mask Slider:** Adjust the transparency of segmentation overlays in real-time.
- **Inspection Logs:** Built-in forms to track Inspector Name, Location, and Weather conditions.
- **Metric Verification Tab:** View the actual training curves and confusion matrices generated during the model development phase.

---

## 📁 Project Structure
- `classification/`: Weights and performance plots for ResNet-50.
- `detection/`: Weights and performance plots for YOLO.
- `segmentation/`: Weights and performance plots for U-Net.
- `dataset/`: Training and validation data split by task.
- `DamAnnotator_Web.html`: Custom JavaScript tool used for initial bounding-box labeling.
- `app_streamlit.py`: The main frontend application.

---

**Authors:** ABU TAYYAB & AHMAD HASSAN  
**Course:** Advanced Computer Vision
