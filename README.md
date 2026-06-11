# Photogrammetry Studio (CPU-Optimized)

A lightweight, robust photogrammetry pipeline and 3D point cloud visualizer tailored for local execution on Windows without requiring a dedicated NVIDIA GPU.

## Prerequisites

1.  **Python 3.13** (Ensure it is added to your system `PATH`).
2.  **COLMAP 3.9+** (Must be installed and added to your system `PATH` so the pipeline can access the `colmap` command).

## Setup Instructions

**1. Clone or Download the Repository**
Open your terminal (PowerShell or Command Prompt) and navigate to the project folder.

**2. Create a Virtual Environment**
It is highly recommended to isolate the project dependencies.
```cmd
python -m venv venv
```

**3. Activate the Environment**
```cmd
venv\Scripts\activate
```

**4. Install Dependencies**
```cmd
pip install -r requirements.txt
```
*(This will install PySide6, PyVista, OpenCV, NumPy, and other required libraries).*

## Running the Pipeline

### Step 1: Prepare Your Images
Place your overlapping photos (JPEG/PNG) into the `data/images/` directory.

### Step 2: Run the Reconstruction Pipeline
The pipeline will automatically run Feature Extraction, Exhaustive Matching, and Sparse Reconstruction using CPU-only flags to prevent crashing on systems without CUDA.

```cmd
python main.py
```
*Note: Depending on your CPU and the number of images, this can take anywhere from a few minutes to several hours. The pipeline supports resuming if interrupted!*

### Step 3: View the 3D Model
Once reconstruction is complete, launch the Studio Viewer to inspect your 3D point cloud:

```cmd
python -c "from src.visualization import visualize_point_cloud; visualize_point_cloud('data/output/sparse_model.ply')"
```

## Studio Viewer Features

*   **Architectural Mode:** The viewer automatically strips away distant noise and centers/rotates the building so it stands upright.
*   **Terrain Navigation:** Rotate around the model without it flipping upside down. Left-click to rotate, scroll wheel to zoom.
*   **High-Res Screenshots:** Click the "Capture High-Res Screenshot" button. You will receive a popup notification, and the image will be saved to `data/screenshots/`.
*   **Dynamic Density Control:** Use the sidebar sliders to control point size and real-time voxel density for smoother inspection.
