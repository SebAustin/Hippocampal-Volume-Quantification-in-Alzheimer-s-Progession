"""
DICOM inference pipeline for hippocampus segmentation.

This script:
1. Monitors a directory for incoming DICOM studies
2. Filters for the appropriate MRI series (HippoCrop)
3. Converts DICOM to format suitable for model inference
4. Runs segmentation model
5. Calculates hippocampal volume
6. Generates DICOM Structured Report
7. Sends report back to PACS

This represents the deployment of the AI model in a clinical workflow.
"""

import os
import sys
import numpy as np
import pydicom
from datetime import datetime
import json
from pathlib import Path

# Add parent directory to path to import model modules
sys.path.append(os.path.join(os.path.dirname(__file__), '../../section2/src'))

# Import model components (after training in Section 2)
# from networks.RecursiveUNet import UNet
# from inference.UNetInferenceAgent import UNetInferenceAgent

from utils.utils import load_series, dcm_to_numpy, get_series_for_inference


class Config:
    """
    Configuration for DICOM inference pipeline.
    """
    # Paths
    # TASK: Update these paths for your environment
    model_path = "../../section2/out/model.pth"  # Path to trained model
    study_dir = "/data/TestVolumes"  # Directory where DCMTK storescp saves studies
    output_dir = "../out"
    
    # DICOM settings
    pacs_host = "127.0.0.1"  # Orthanc server
    pacs_port = 4242  # DICOM port
    pacs_aet = "HIPPOCAMPUSAI"  # Our AI application entity title
    orthanc_url = "http://localhost:8042"  # Orthanc DicomWeb endpoint
    
    # Model settings
    n_classes = 3
    device = "cpu"  # Usually CPU in deployment, unless GPU available
    
    # Volume calculation
    # Normal hippocampus volume range (for reference)
    normal_volume_range = (2500, 4500)  # mm³ (approximate)


def find_dicom_studies(study_dir):
    """
    Find all DICOM studies in the directory.
    
    Args:
        study_dir: Root directory containing studies
    
    Returns:
        list: List of study directories
    """
    # TASK: Scan directory for DICOM studies
    # Each study is typically organized as StudyInstanceUID/SeriesInstanceUID/files
    # <YOUR CODE HERE>
    
    pass


def get_series_for_inference(study_path):
    """
    Identify the correct series for hippocampus segmentation.
    
    The series should be the HippoCrop T2 MRI sequence.
    
    Args:
        study_path: Path to study directory
    
    Returns:
        str: Path to the series directory, or None if not found
    """
    # TASK: Implement series filtering logic
    # 1. Scan all series in the study
    # 2. Read DICOM headers to identify series
    # 3. Look for SeriesDescription containing "HippoCrop" or similar
    # 4. Return path to the appropriate series
    # <YOUR CODE HERE>
    
    # Example logic:
    # for series_dir in os.listdir(study_path):
    #     series_path = os.path.join(study_path, series_dir)
    #     if os.path.isdir(series_path):
    #         # Read first DICOM file in series
    #         dicom_files = [f for f in os.listdir(series_path) if f.endswith('.dcm')]
    #         if dicom_files:
    #             sample_dcm = pydicom.dcmread(os.path.join(series_path, dicom_files[0]))
    #             
    #             # Check series description
    #             if hasattr(sample_dcm, 'SeriesDescription'):
    #                 if 'HippoCrop' in sample_dcm.SeriesDescription:
    #                     return series_path
    
    pass


def load_dicom_series_as_volume(series_path):
    """
    Load a DICOM series and convert to 3D numpy volume.
    
    Args:
        series_path: Path to directory containing DICOM files
    
    Returns:
        tuple: (volume_array, voxel_spacing, metadata_dict)
    """
    # TASK: Load DICOM series
    # 1. Read all DICOM files in the directory
    # 2. Sort by slice location or instance number
    # 3. Stack into 3D volume
    # 4. Extract voxel spacing
    # 5. Return volume and metadata
    # <YOUR CODE HERE>
    
    # Get all DICOM files
    # dicom_files = sorted([f for f in os.listdir(series_path) if f.endswith('.dcm')])
    
    # Read and sort slices
    # slices = []
    # for f in dicom_files:
    #     dcm = pydicom.dcmread(os.path.join(series_path, f))
    #     slices.append(dcm)
    
    # Sort by slice location
    # slices.sort(key=lambda s: float(s.ImagePositionPatient[2]))
    
    # Stack into volume
    # volume = np.stack([s.pixel_array for s in slices])
    
    # Get voxel spacing
    # pixel_spacing = slices[0].PixelSpacing  # [row_spacing, col_spacing]
    # slice_thickness = slices[0].SliceThickness
    # voxel_spacing = (float(pixel_spacing[0]), float(pixel_spacing[1]), float(slice_thickness))
    
    # Extract metadata
    # metadata = {
    #     'StudyInstanceUID': slices[0].StudyInstanceUID,
    #     'SeriesInstanceUID': slices[0].SeriesInstanceUID,
    #     'PatientID': slices[0].PatientID if hasattr(slices[0], 'PatientID') else 'Unknown',
    #     'StudyDate': slices[0].StudyDate if hasattr(slices[0], 'StudyDate') else '',
    #     'SeriesDescription': slices[0].SeriesDescription if hasattr(slices[0], 'SeriesDescription') else ''
    # }
    
    # return volume, voxel_spacing, metadata
    
    pass


def preprocess_for_inference(volume):
    """
    Preprocess volume for model inference.
    
    Args:
        volume: Raw DICOM volume
    
    Returns:
        numpy.ndarray: Preprocessed volume
    """
    # TASK: Preprocess the volume
    # Apply same preprocessing as used during training
    # <YOUR CODE HERE>
    
    # Normalize
    # volume = (volume - np.mean(volume)) / np.std(volume)
    
    # return volume
    
    pass


def run_inference(volume, model_path, device='cpu'):
    """
    Run hippocampus segmentation inference.
    
    Args:
        volume: Preprocessed volume
        model_path: Path to trained model
        device: Device to run on
    
    Returns:
        numpy.ndarray: Segmentation mask
    """
    # TASK: Load model and run inference
    # <YOUR CODE HERE>
    
    # Load model
    # model = UNet(n_channels=1, n_classes=3)
    # checkpoint = torch.load(model_path, map_location=device)
    # model.load_state_dict(checkpoint['model_state_dict'] if 'model_state_dict' in checkpoint else checkpoint)
    # model.eval()
    
    # Create inference agent
    # agent = UNetInferenceAgent(model, device=device)
    
    # Run inference
    # segmentation = agent.single_volume_inference(volume)
    
    # return segmentation
    
    pass


def calculate_hippocampus_volume(segmentation, voxel_spacing):
    """
    Calculate hippocampal volume from segmentation.
    
    Args:
        segmentation: Segmentation mask (D, H, W)
        voxel_spacing: Tuple of (x, y, z) spacing in mm
    
    Returns:
        dict: Volume measurements
    """
    # TASK: Calculate volumes
    # <YOUR CODE HERE>
    
    voxel_volume = np.prod(voxel_spacing)
    
    # Calculate volume for each class
    # anterior_volume = np.sum(segmentation == 1) * voxel_volume
    # posterior_volume = np.sum(segmentation == 2) * voxel_volume
    # total_volume = anterior_volume + posterior_volume
    
    volumes = {
        'anterior_mm3': 0.0,  # TASK: Fill in
        'posterior_mm3': 0.0,  # TASK: Fill in
        'total_mm3': 0.0,  # TASK: Fill in
    }
    
    # <YOUR CODE HERE>
    
    return volumes


def create_dicom_report(volumes, metadata, output_path):
    """
    Create a DICOM Structured Report with volume measurements.
    
    Args:
        volumes: Dictionary with volume measurements
        metadata: Study metadata
        output_path: Path to save report
    
    Returns:
        str: Path to created report
    """
    # TASK: Create DICOM SR
    # This is a simplified version. Full DICOM SR is more complex.
    # <YOUR CODE HERE>
    
    # Create basic DICOM dataset
    ds = pydicom.Dataset()
    
    # TASK: Set required DICOM tags
    # Patient information
    # ds.PatientID = metadata.get('PatientID', 'Unknown')
    # ds.PatientName = metadata.get('PatientID', 'Unknown')
    
    # Study information
    # ds.StudyInstanceUID = metadata.get('StudyInstanceUID', pydicom.uid.generate_uid())
    # ds.StudyDate = metadata.get('StudyDate', datetime.now().strftime('%Y%m%d'))
    # ds.StudyTime = datetime.now().strftime('%H%M%S')
    
    # Series information
    # ds.SeriesInstanceUID = pydicom.uid.generate_uid()
    # ds.SeriesNumber = "999"  # Series number for AI report
    # ds.SeriesDescription = "AI Hippocampus Volume Report"
    
    # Modality and SOP Class
    # ds.Modality = "SR"  # Structured Report
    # ds.SOPClassUID = "1.2.840.10008.5.1.4.1.1.88.11"  # Basic Text SR
    # ds.SOPInstanceUID = pydicom.uid.generate_uid()
    
    # Content - embed volume measurements as text
    # report_text = f"""
    # HIPPOCAMPUS VOLUME REPORT
    # Generated by AI System
    # Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    # 
    # MEASUREMENTS:
    # Anterior Hippocampus: {volumes['anterior_mm3']:.2f} mm³
    # Posterior Hippocampus: {volumes['posterior_mm3']:.2f} mm³
    # Total Hippocampus: {volumes['total_mm3']:.2f} mm³
    # 
    # Reference Range: 2500-4500 mm³ (approximate normal)
    # """
    
    # For simplified report, store as private tag or in a text field
    # ds.add_new([0x0009, 0x1001], 'LT', report_text)
    
    # Save
    # ds.save_as(output_path, write_like_original=False)
    
    # return output_path
    
    pass


def send_to_pacs(dicom_file, host, port, aet="HIPPOCAMPUSAI"):
    """
    Send DICOM file to PACS using storescu.
    
    Args:
        dicom_file: Path to DICOM file to send
        host: PACS host
        port: PACS port
        aet: Application Entity Title
    
    Returns:
        bool: True if successful, False otherwise
    """
    # TASK: Send DICOM file using DCMTK storescu
    # <YOUR CODE HERE>
    
    # import subprocess
    # 
    # cmd = [
    #     "storescu",
    #     "-aec", "ORTHANC",  # Called AET (PACS)
    #     "-aet", aet,  # Calling AET (us)
    #     host,
    #     str(port),
    #     dicom_file
    # ]
    # 
    # try:
    #     result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    #     if result.returncode == 0:
    #         print(f"Successfully sent report to PACS")
    #         return True
    #     else:
    #         print(f"Error sending to PACS: {result.stderr}")
    #         return False
    # except Exception as e:
    #     print(f"Exception sending to PACS: {e}")
    #     return False
    
    pass


def process_study(study_path, config):
    """
    Process a single study: inference + report generation.
    
    Args:
        study_path: Path to study directory
        config: Configuration object
    
    Returns:
        bool: True if successful
    """
    print(f"\nProcessing study: {study_path}")
    
    try:
        # TASK: Implement full pipeline
        # 1. Find appropriate series
        print("1. Finding HippoCrop series...")
        # series_path = get_series_for_inference(study_path)
        # if not series_path:
        #     print("  ERROR: Could not find HippoCrop series")
        #     return False
        # print(f"  Found series: {series_path}")
        
        # 2. Load DICOM volume
        print("2. Loading DICOM series...")
        # volume, voxel_spacing, metadata = load_dicom_series_as_volume(series_path)
        # print(f"  Loaded volume: {volume.shape}, spacing: {voxel_spacing}")
        
        # 3. Preprocess
        print("3. Preprocessing...")
        # volume_preprocessed = preprocess_for_inference(volume)
        
        # 4. Run inference
        print("4. Running segmentation model...")
        # segmentation = run_inference(volume_preprocessed, config.model_path, config.device)
        # print(f"  Segmentation complete: {segmentation.shape}")
        
        # 5. Calculate volume
        print("5. Calculating volumes...")
        # volumes = calculate_hippocampus_volume(segmentation, voxel_spacing)
        # print(f"  Total hippocampus volume: {volumes['total_mm3']:.2f} mm³")
        # print(f"  Anterior: {volumes['anterior_mm3']:.2f} mm³")
        # print(f"  Posterior: {volumes['posterior_mm3']:.2f} mm³")
        
        # 6. Create report
        print("6. Creating DICOM report...")
        # os.makedirs(config.output_dir, exist_ok=True)
        # report_path = os.path.join(config.output_dir, "report.dcm")
        # create_dicom_report(volumes, metadata, report_path)
        # print(f"  Report saved: {report_path}")
        
        # 7. Send to PACS
        print("7. Sending report to PACS...")
        # success = send_to_pacs(report_path, config.pacs_host, config.pacs_port, config.pacs_aet)
        # if success:
        #     print("  Report successfully sent to PACS")
        # else:
        #     print("  Failed to send report to PACS")
        
        print("\nProcessing complete!")
        # return success
        
        # <YOUR CODE HERE>
        
    except Exception as e:
        print(f"ERROR processing study: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """
    Main function to run DICOM inference pipeline.
    """
    print("="*60)
    print("HIPPOCAMPUS AI - DICOM Inference Pipeline")
    print("="*60)
    
    config = Config()
    
    # TASK: Check if model exists
    if not os.path.exists(config.model_path):
        print(f"ERROR: Model not found at {config.model_path}")
        print("Please train the model in Section 2 first.")
        return
    
    # TASK: Find studies to process
    print(f"\nScanning for studies in: {config.study_dir}")
    studies = find_dicom_studies(config.study_dir)
    
    if not studies:
        print("No studies found to process.")
        print(f"Run send_volume.sh to simulate sending a study to PACS.")
        return
    
    print(f"Found {len(studies)} study(ies) to process\n")
    
    # Process each study
    for study in studies:
        success = process_study(study, config)
        if success:
            print(f"✓ Study processed successfully")
        else:
            print(f"✗ Study processing failed")
    
    print("\n" + "="*60)
    print("Pipeline complete!")
    print("Check OHIF viewer to see the results:")
    print("http://localhost:3000 (or :3005 in Udacity workspace)")
    print("="*60)


if __name__ == "__main__":
    main()


