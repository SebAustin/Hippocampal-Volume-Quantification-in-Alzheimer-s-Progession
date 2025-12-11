#!/bin/bash
# start_listener.sh
#
# This script starts a DICOM listener (storescp) that receives DICOM files
# routed from Orthanc to the AI module.
#
# The listener saves incoming files to a directory for processing by the AI module.
#
# Usage: ./start_listener.sh

# Configuration
LISTENER_PORT="4243"
LISTENER_AET="HIPPOCAMPUSAI"
OUTPUT_DIR="/tmp/hippocampus_ai_incoming"

# TASK: Update OUTPUT_DIR to where you want incoming studies saved
# Make sure this matches the directory that inference_dcm.py monitors

echo "============================================"
echo "Starting DICOM Listener for AI Module"
echo "============================================"
echo ""
echo "Configuration:"
echo "  AE Title: $LISTENER_AET"
echo "  Port: $LISTENER_PORT"
echo "  Output Directory: $OUTPUT_DIR"
echo ""

# Create output directory
mkdir -p "$OUTPUT_DIR"

# Check if DCMTK is available
if ! command -v storescp &> /dev/null; then
    echo "ERROR: storescp (DCMTK) not found"
    echo "Please install DCMTK tools"
    exit 1
fi

# Check if port is already in use
if netstat -an | grep ":$LISTENER_PORT" > /dev/null 2>&1; then
    echo "WARNING: Port $LISTENER_PORT is already in use"
    echo "A listener may already be running"
    echo ""
fi

echo "Starting DICOM listener..."
echo "Press Ctrl+C to stop"
echo ""

# TASK: Start DCMTK storescp listener
# Options:
#   -aet: Application Entity Title
#   -od: Output directory
#   --sort-on-study-uid: Organize by study UID
#   -v: Verbose mode

storescp -aet "$LISTENER_AET" \
         -od "$OUTPUT_DIR" \
         --sort-on-study-uid st \
         -v \
         "$LISTENER_PORT"

# Note: This will run in foreground. Use Ctrl+C to stop.
# To run in background, add & at the end and redirect output:
# storescp ... > listener.log 2>&1 &

echo ""
echo "Listener stopped."


