# Docker Setup for Section 3: Clinical Integration

This guide helps you set up Orthanc PACS using Docker for testing the clinical workflow.

## Prerequisites

1. **Install Docker Desktop for Mac**
   - Download: https://www.docker.com/products/docker-desktop
   - Install and start Docker Desktop
   - Verify installation:
     ```bash
     docker --version
     ```

## Quick Start: Orthanc PACS

### 1. Pull and Run Orthanc

```bash
# Pull the Orthanc image with plugins
docker pull jodogne/orthanc-plugins

# Run Orthanc with PACS enabled
docker run -p 4242:4242 -p 8042:8042 --name orthanc-pacs \
  -e ORTHANC_USERNAME=orthanc \
  -e ORTHANC_PASSWORD=orthanc \
  jodogne/orthanc-plugins
```

**Ports:**
- `4242`: DICOM protocol port (for sending/receiving DICOM)
- `8042`: HTTP port (Web UI and REST API)

### 2. Verify Orthanc is Running

**Web Interface:**
```
http://localhost:8042
Username: orthanc
Password: orthanc
```

**Test DICOM Connection:**
```bash
# Install DCMTK tools (if not already installed)
brew install dcmtk

# Test DICOM echo
echoscu 127.0.0.1 4242 -v
```

### 3. Using Orthanc

**Upload DICOM Files:**
1. Open http://localhost:8042 in browser
2. Click "Upload" button
3. Select DICOM files to upload

**REST API:**
```bash
# List studies
curl http://localhost:8042/studies

# Get system info
curl http://localhost:8042/system
```

## Simplified Workflow (Without Full PACS)

Since Section 3 with full DICOM/PACS setup is complex, we've created a **simplified inference pipeline** that works with NIFTI files directly.

### Run Inference on Test Volumes

```bash
cd section3/src
source ../../.venv/bin/activate

# Single volume
python inference_simple.py --input ../../data/TrainingSet/imagesTr/hippocampus_001.nii.gz

# Multiple volumes (directory)
python inference_simple.py --input ../../data/TrainingSet/imagesTr/ --output-dir ../out
```

### Outputs Generated

For each volume, you get:
- **Segmentation mask** (`*_seg.nii.gz`): 3D mask with anterior/posterior labels
- **JSON report** (`*_report.json`): Volume measurements and interpretation
- **Summary** (`inference_summary.json`): Batch processing summary

### Example Report

```json
{
  "patient_info": {
    "study": "hippocampus_001.nii",
    "timestamp": "2025-12-11T11:01:02"
  },
  "measurements": {
    "total_volume_mm3": 3390.0,
    "anterior_volume_mm3": 1678.0,
    "posterior_volume_mm3": 1712.0
  },
  "interpretation": "Volume is within normal range.",
  "model_info": {
    "name": "Hippocampus Segmentation U-Net",
    "version": "1.0",
    "trained_on": "Medical Decathlon Hippocampus Dataset"
  }
}
```

## Full DICOM Workflow (Advanced)

For the complete PACS workflow as described in the project requirements:

### 1. Start Orthanc (as above)

```bash
docker start orthanc-pacs
```

### 2. Send Test DICOM to Orthanc

```bash
cd section3/src/deploy_scripts

# Edit send_volume.sh to point to your DICOM files
bash send_volume.sh
```

### 3. Process with AI

```bash
cd section3/src

# Monitor Orthanc for new studies and process them
python inference_dcm.py
```

### 4. View in OHIF

```bash
cd section3/src/Viewers

# Install dependencies (first time only)
yarn install

# Start OHIF viewer
yarn dev
```

Access OHIF at: http://localhost:3000

## Troubleshooting

### Docker Issues

**Problem:** "Cannot connect to Docker daemon"
```bash
# Make sure Docker Desktop is running
open -a Docker
```

**Problem:** "Port already in use"
```bash
# Stop existing container
docker stop orthanc-pacs
docker rm orthanc-pacs

# Or use different ports
docker run -p 4243:4242 -p 8043:8042 --name orthanc-pacs2 jodogne/orthanc-plugins
```

### Orthanc Issues

**Problem:** "Orthanc not accepting DICOM"
```bash
# Check Orthanc logs
docker logs orthanc-pacs

# Restart Orthanc
docker restart orthanc-pacs
```

### OHIF Issues

**Problem:** "Cannot connect to Orthanc"
- Check that Orthanc is running on port 8042
- Check OHIF configuration in `platform/app/public/config/default.js`
- Enable CORS in Orthanc if needed

## Clean Up

```bash
# Stop and remove Orthanc container
docker stop orthanc-pacs
docker rm orthanc-pacs

# Remove image (optional)
docker rmi jodogne/orthanc-plugins
```

## Alternative: Use Udacity Workspace

For the full DICOM/PACS workflow with OHIF viewer, the **Udacity workspace** is the easiest option as it comes pre-configured with:
- Orthanc PACS (already running)
- OHIF Viewer (pre-installed)
- Launch scripts (`launch_orthanc.sh`, `launch_OHIF.sh`)

You can complete Section 3 in the workspace and then bring the trained model (`model.pth`) and validation plan back to your local machine.

## Summary

- ✅ **Simplified approach (Recommended):** Use `inference_simple.py` with NIFTI files
- 🐳 **Docker approach:** Run Orthanc in Docker for basic DICOM testing  
- 🎓 **Udacity workspace:** Full PACS/OHIF integration (easiest for complete workflow)

Choose the approach that best fits your goals and technical setup!

