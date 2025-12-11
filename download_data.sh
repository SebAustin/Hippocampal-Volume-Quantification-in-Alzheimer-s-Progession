#!/bin/bash
# download_data.sh - Download Medical Decathlon Hippocampus Dataset

echo "=========================================="
echo "Medical Decathlon Hippocampus Dataset"
echo "Download Script"
echo "=========================================="
echo ""

# Configuration
DATA_DIR="./data/TrainingSet"
TEMP_DIR="/tmp/hippocampus_download"

# Create directories
mkdir -p "$DATA_DIR"
mkdir -p "$TEMP_DIR"

echo "Downloading dataset..."
echo "This may take a few minutes (dataset is ~40 MB compressed)"
echo ""

# Check if gdown is installed
if ! command -v gdown &> /dev/null; then
    echo "Installing gdown for Google Drive downloads..."
    pip install -q gdown
fi

# Download from Medical Decathlon (Google Drive)
echo "Downloading Task04_Hippocampus.tar..."
cd "$TEMP_DIR"

# Medical Decathlon Google Drive file ID
FILE_ID="1RzPB1_bqzQhlWvU-YGvZzhx2omcDh38C"

gdown "$FILE_ID" -O Task04_Hippocampus.tar

if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Download failed!"
    echo ""
    echo "Manual download instructions:"
    echo "1. Visit: http://medicaldecathlon.com/"
    echo "2. Download Task 4 - Hippocampus"
    echo "3. Extract to: $DATA_DIR"
    exit 1
fi

# Extract
echo ""
echo "Extracting dataset..."
tar -xf Task04_Hippocampus.tar

if [ ! -d "Task04_Hippocampus" ]; then
    echo "❌ Extraction failed!"
    exit 1
fi

# Copy to project directory
echo "Copying files to project..."
cd Task04_Hippocampus

cp -r imagesTr "$(cd ../.. && pwd)/data/TrainingSet/"
cp -r labelsTr "$(cd ../.. && pwd)/data/TrainingSet/"

if [ -d "imagesTs" ]; then
    cp -r imagesTs "$(cd ../.. && pwd)/data/TestVolumes/"
fi

# Cleanup
echo "Cleaning up temporary files..."
cd ..
rm -rf "$TEMP_DIR"

# Verify
echo ""
echo "=========================================="
echo "✅ Download Complete!"
echo "=========================================="
echo ""

PROJECT_DIR="$(cd ../.. && pwd)"
IMAGE_COUNT=$(ls -1 "$PROJECT_DIR/data/TrainingSet/imagesTr" | wc -l)
LABEL_COUNT=$(ls -1 "$PROJECT_DIR/data/TrainingSet/labelsTr" | wc -l)

echo "Dataset location: $PROJECT_DIR/data/TrainingSet"
echo "Image files: $IMAGE_COUNT"
echo "Label files: $LABEL_COUNT"
echo ""
echo "You can now run the EDA notebook!"
echo "=========================================="

