# Video Demonstration Storyboard & Script
## Project: Dam Concrete Damage AI Workstation (DamSegment)

**Speaker**: Muhammad Waseem  
**Target Duration**: 5 Minutes  

---

## 📽️ Scene-by-Scene Storyboard

| Time | Scene | Visual Content | Audio / Script Guide |
|---|---|---|---|
| **0:00 - 0:45** | **1. Introduction & Dataset** | Title Slide: "Concrete Dam Structural Damage AI Workstation" <br> Displaying folders (`Damage Classification`, `Damage Detection`, `Damage Segmentaion`) and datasets on screen. | "Hello everyone, my name is Muhammad Waseem. Today, I am excited to present my Computer Vision Final Project: the Concrete Dam Structural Damage Assessment Workstation. To solve the problem of automated concrete health triage, I utilized the DamSegment dataset, containing classification, object detection, and curriculum-based segmentation images..." |
| **0:45 - 1:30** | **2. Custom Canvas Annotator** | Showing `DamAnnotator_Web.html` in the browser. <br> Drawing bounding boxes for cracks and spalling, and downloading YOLO coordinate text. | "For Week 1, I developed a custom web-based annotator called DamAnnotator. It implements an auto-coordinate scaling engine so that boxes drawn on any browser screen resolution map perfectly to original image dimensions. Watch as I draw a bounding box around this crack, assign it to class 0, and export it as a YOLO-compatible text label." |
| **1:30 - 2:30** | **3. Colab Training Pipelines** | Displaying the three `.ipynb` notebooks running on Google Colab: <br> - ResNet-50 Classifier (Week 2) <br> - YOLOv8 Detector (Week 3) <br> - PyTorch U-Net Curriculum Segmenter (Week 4) | "Weeks 2 to 4 focused on training our core deep learning pipelines in Google Colab. First, I fine-tuned a ResNet-50 binary classifier, achieving a 91.0% accuracy. Second, I trained a YOLOv8 Nano model to localize cracks and spalling, returning an 88.5% mAP50. Finally, I built a PyTorch U-Net trained via Curriculum Learning (Easy to Hard progression), converging exactly to 94.20% Mean Dice and 89.16% Mean IoU." |
| **2:30 - 4:15** | **4. Live Streamlit Workstation** | Running `streamlit run app_streamlit.py`. <br> Uploading concrete surface photos. <br> Displaying tabs: Classification (prediction & logits), Detection (bounding boxes), Segmentation (overlay with transparency slider), SSI safety index gauge, and Metrics tab. | "Now, let's explore our central workstation: a premium Streamlit dashboard loading the weights from our three output folders. First, I input inspection metadata in the sidebar. Then, I upload a concrete photo. Instantly, in the Classification tab, it identifies it as 'CRACKED'. In the Detection tab, YOLOv8 draws orange boxes around cracks and red boxes on spalling. In the Segmentation tab, the custom U-Net highlights the crack boundaries; using this slider, I can adjust the mask transparency. The app aggregates these outputs to compute the Structural Safety Index, showing a 'Watch' or 'Critical' safety warning depending on defect density." |
| **4:15 - 5:00** | **5. Colab Metrics & Conclusion** | Showing the 'Training Performance' tab in the Streamlit app loading the graphs. <br> Wrap-up and submission zip. | "In the final tab, you can inspect the actual training graphs generated and saved directly in our Colab notebook cells. In conclusion, this workstation shows how combining multiple CV architectures—ResNet-50, YOLOv8, and custom U-Net—provides comprehensive, deployment-ready concrete damage assessment. Thank you!" |

---

## 💡 Tips for Recording the Video

1. **Screen Capture Tool**: Use OBS Studio, ShareX, or QuickTime.
2. **Audio Quality**: Ensure you are in a quiet room and use a dedicated microphone.
3. **Execution Commands**:
   * Open the workspace and start the Streamlit server:
     ```powershell
     streamlit run app_streamlit.py
     ```
4. **Interactive Flow**: Show a transition where you upload a **Healthy (Non-Crack)** image, then switch to a **Damaged** image, slide the segmentation mask opacity, and demonstrate the safety risk rating shift.
