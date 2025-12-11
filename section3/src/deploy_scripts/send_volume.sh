#!/bin/bash
# send_volume.sh
# 
# This script simulates an MRI scanner sending a DICOM study to the PACS.
# It uses DCMTK's storescu utility to send DICOM files to Orthanc.
#
# Usage: ./send_volume.sh [volume_directory]
#
# In Udacity workspace, you need to copy the commands and run them in the terminal
# (shell scripts don't execute directly in the workspace environment)

# Configuration
PACS_HOST="127.0.0.1"
PACS_PORT="4242"
PACS_AET="ORTHANC"
CALLING_AET="MRISCANNER"

# Default test volume
# TASK: Update this path to point to your test volumes
TEST_VOLUME_DIR="/data/TestVolumes"

# Use provided directory or default
VOLUME_DIR="${1:-$TEST_VOLUME_DIR}"

echo "============================================"
echo "Simulating MRI Scanner Sending DICOM Study"
echo "============================================"
echo ""
echo "Configuration:"
echo "  PACS Host: $PACS_HOST"
echo "  PACS Port: $PACS_PORT"
echo "  Volume Directory: $VOLUME_DIR"
echo ""

# Check if volume directory exists
if [ ! -d "$VOLUME_DIR" ]; then
    echo "ERROR: Volume directory not found: $VOLUME_DIR"
    exit 1
fi

# Check if dcmtk tools are available
if ! command -v storescu &> /dev/null; then
    echo "ERROR: storescu (DCMTK) not found"
    echo "Please install DCMTK tools"
    exit 1
fi

# Check if Orthanc is running
echo "Checking if PACS is reachable..."
if ! echoscu "$PACS_HOST" "$PACS_PORT" -aec "$PACS_AET" &> /dev/null; then
    echo "WARNING: Could not reach PACS at $PACS_HOST:$PACS_PORT"
    echo "Make sure Orthanc is running:"
    echo "  bash launch_orthanc.sh"
    echo ""
    echo "Continuing anyway..."
fi

# TASK: Send DICOM files to PACS
# Use storescu to send all DICOM files in the directory

echo "Sending DICOM study to PACS..."
echo ""

# Send the entire directory recursively
storescu -aec "$PACS_AET" -aet "$CALLING_AET" "$PACS_HOST" "$PACS_PORT" -r "$VOLUME_DIR"

# Check result
if [ $? -eq 0 ]; then
    echo ""
    echo "============================================"
    echo "✓ Successfully sent study to PACS"
    echo "============================================"
    echo ""
    echo "Next steps:"
    echo "1. Run the AI inference:"
    echo "   python inference_dcm.py"
    echo ""
    echo "2. View results in OHIF viewer:"
    echo "   http://localhost:3000"
    echo "   (or http://localhost:3005 in Udacity workspace)"
    echo ""
else
    echo ""
    echo "============================================"
    echo "✗ Failed to send study to PACS"
    echo "============================================"
    exit 1
fi


