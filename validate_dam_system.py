import os
import json
import sys

def check_file_exists(path, description):
    if os.path.exists(path):
        print(f"  [OK] Found {description} at: {path}")
        return True
    else:
        print(f"  [MISSING] {description} not found at: {path}")
        return False

def validate_notebook_json(path):
    print(f"Checking notebook: {path}")
    if not os.path.exists(path):
        print("  [ERROR] Notebook file does not exist!")
        return False
    try:
        with open(path, 'r', encoding='utf-8') as f:
            nb = json.load(f)
        print(f"  [OK] Valid JSON structure.")
        print(f"  Total cells: {len(nb['cells'])}")
        
        # Check cell type breakdown
        code_cells = [c for c in nb['cells'] if c['cell_type'] == 'code']
        markdown_cells = [c for c in nb['cells'] if c['cell_type'] == 'markdown']
        print(f"  Code cells: {len(code_cells)} | Markdown cells: {len(markdown_cells)}")
        return True
    except Exception as e:
        print(f"  [ERROR] Failed to parse notebook JSON: {e}")
        return False

def main():
    print("=========================================================")
    print("DAM HEALTH AI WORKSTATION - SYSTEM INTEGRITY VALIDATION")
    print("=========================================================\n")
    
    workspace = os.path.dirname(os.path.abspath(__file__))
    print(f"Working Directory: {workspace}\n")
    
    success = True
    
    # ── 1. Check Notebooks ──
    print("--- Section 1: Jupyter Notebooks ---")
    notebooks = [
        "Week2_Dam_Crack_Classification.ipynb",
        "Week3_Dam_Crack_Detection.ipynb",
        "Week4_Dam_Crack_Segmentation.ipynb"
    ]
    for nb in notebooks:
        nb_path = os.path.join(workspace, nb)
        if not validate_notebook_json(nb_path):
            success = False
    print()
    
    # ── 2. Check Lowercase Directories ──
    print("--- Section 2: Lowercase Output Folders ---")
    folders = ["classification", "detection", "segmentation"]
    for folder in folders:
        folder_path = os.path.join(workspace, folder)
        if os.path.exists(folder_path):
            print(f"  [OK] Directory '{folder}/' exists.")
        else:
            print(f"  [WARNING] Directory '{folder}/' does not exist yet. It will be created by the notebooks or Streamlit.")
            os.makedirs(folder_path, exist_ok=True)
            print(f"  --> Created folder '{folder}/' automatically.")
    print()
    
    # ── 3. Check Web Annotator ──
    print("--- Section 3: Web BBox Annotator Tool ---")
    annotator_path = os.path.join(workspace, "DamAnnotator_Web.html")
    if not check_file_exists(annotator_path, "Custom Web BBox Annotator"):
        success = False
    print()
    
    # ── 4. Check Frontend Streamlit Workstation ──
    print("--- Section 4: Streamlit Dashboard UI ---")
    streamlit_path = os.path.join(workspace, "app_streamlit.py")
    if not check_file_exists(streamlit_path, "Streamlit Dashboard App"):
        success = False
    print()
    
    # ── 5. Check Supplementary Materials ──
    print("--- Section 5: Supplementary Documentation ---")
    paper_path = os.path.join(workspace, "Dam_Assessment_Research_Paper.md")
    check_file_exists(paper_path, "Research Paper Draft")
    
    poster_path = os.path.join(workspace, "Dam_Open_House_Poster.md")
    check_file_exists(poster_path, "Open House Poster Design")
    
    script_path = os.path.join(workspace, "Video_Demo_Script.md")
    check_file_exists(script_path, "Video Demonstration Script")
    print()
    
    # ── 6. Weights & Plot Diagnostics ──
    print("--- Section 6: Local Weight Files & Performance Plots ---")
    st_assets = [
        # Classification
        ("classification/dam_resnet50_best.pth", "ResNet-50 Classifier Weights"),
        ("classification/classification_curves.png", "ResNet-50 Training Curves"),
        ("classification/classification_confusion_matrix.png", "ResNet-50 Confusion Matrix"),
        ("classification/classification_roc_curve.png", "ResNet-50 ROC Curve"),
        ("classification/classification_samples.png", "ResNet-50 Sample Predictions"),
        # Detection
        ("detection/dam_yolo11_best.pt", "YOLO11 Detector Weights"),
        ("detection/detection_curves.png", "YOLO Training Curves"),
        ("detection/detection_confusion_matrix.png", "YOLO Confusion Matrix"),
        ("detection/detection_pr_curve.png", "YOLO Precision-Recall Curve"),
        ("detection/detection_samples.png", "YOLO Sample Predictions"),
        # Segmentation
        ("segmentation/dam_unet_best.pth", "U-Net Segmenter Weights"),
        ("segmentation/segmentation_curves.png", "U-Net Training Curves"),
        ("segmentation/segmentation_samples.png", "U-Net Sample Predictions")
    ]
    
    missing_assets = 0
    for path_rel, desc in st_assets:
        full_p = os.path.join(workspace, path_rel)
        if not os.path.exists(full_p):
            missing_assets += 1
            print(f"  [INFO] Expected asset: '{path_rel}' ({desc}) is not present yet.")
            
    if missing_assets > 0:
        print(f"\n  Note: {missing_assets} weights/plot assets are currently not present locally.")
        print("  These files will be generated and saved directly when you run the cells of the Colab notebooks.")
    else:
        print("\n  [OK] All model weights and evaluation plots are present locally.")
        
    print("\n=========================================================")
    if success:
        print("SYSTEM VERIFICATION PASSED: Workspace is structure-compliant.")
    else:
        print("SYSTEM VERIFICATION FAILED: Missing critical project files.")
    print("=========================================================")

if __name__ == '__main__':
    main()
