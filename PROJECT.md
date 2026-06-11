# Photogrammetry Studio: Architecture & Stack

## Project Overview
The **Photogrammetry Studio** is a specialized end-to-end pipeline designed to reconstruct 3D architectural models from 2D photographs. 

What makes this project unique is its **CPU-Optimized Architecture**. Photogrammetry is historically a GPU-bound task, requiring expensive NVIDIA CUDA hardware. This project was specifically engineered to bypass those hardware restrictions, allowing users with standard consumer laptops (like AMD Ryzen systems without dedicated graphics) to successfully generate and visualize robust 3D models locally.

---

## Technical Architecture

The project is divided into two primary subsystems: **Reconstruction** and **Visualization**.

### 1. The Reconstruction Pipeline (`src/reconstruction.py` & `main.py`)
This subsystem acts as an orchestration layer for the underlying mathematics.
*   **Engine:** `COLMAP` (State-of-the-art Structure-from-Motion library).
*   **Workflow:**
    *   **Feature Extraction:** Detects millions of unique points (SIFT features) across all provided images. Forced to run on CPU via `--FeatureExtraction.use_gpu 0`.
    *   **Exhaustive Matching:** Compares every image against every other image to find overlapping features. Designed with state-saving logic so the pipeline can be safely interrupted and resumed without losing hours of progress.
    *   **Sparse Mapping:** Calculates camera positions and triangulates the 2D matches into a 3D point cloud (`sparse_model.ply`).

### 2. The Studio Viewer (`src/visualization.py`)
We engineered a custom, professional-grade 3D viewer designed for stability and high performance on local machines.
*   **Core Graphics:** `PyVista` (A powerful pythonic interface to the Visualization Toolkit - VTK).
*   **GUI Framework:** `PySide6` (Qt for Python).
*   **Key Innovations:**
    *   **Mathematical Noise Filtering:** Automatically calculates the median center of the point cloud and uses NumPy percentile logic to strip away distant background noise, keeping the focus entirely on the main architectural structure.
    *   **Orientation Correction:** Adjusts the inverted Z-axis output from COLMAP, ensuring buildings stand upright upon load.
    *   **Dynamic LOD (Level of Detail):** Real-time sliders allow the user to sub-sample the point cloud density to maintain high frame rates on low-end hardware.

---

## Technology Stack

*   **Language:** Python 3.13
*   **Virtual Environment:** Standard `venv` for isolated dependency management.
*   **3D Engine / Core Library:** COLMAP 3.9+ CLI
*   **Graphics / Rendering:** PyVista, VTK
*   **User Interface:** PySide6 (Qt)
*   **Math & Data Processing:** NumPy, OpenCV (`cv2`)

---

## Future Roadmap
1.  **Dense Reconstruction:** Implementing the PatchMatch stereo pipeline to generate high-density meshes. (Will require integration with cloud-processing APIs or local NVIDIA hardware).
2.  **Automated Cropping:** Using AI bounding boxes (like YOLO) to automatically crop out sky and ground from the 2D images before passing them to COLMAP, drastically reducing CPU matching time.
