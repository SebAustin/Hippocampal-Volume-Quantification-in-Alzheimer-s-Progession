"""
Utility functions for DICOM processing and conversion.

This module provides helper functions for:
- DICOM file operations
- DICOM to numpy conversion
- Series identification and filtering
- DICOM report creation
"""

import numpy as np
import pydicom
import os
from datetime import datetime
from pathlib import Path


def load_series(series_path):
    """
    Load all DICOM files from a series directory.
    
    Args:
        series_path: Path to directory containing DICOM files
    
    Returns:
        list: List of pydicom Dataset objects, sorted by instance number
    """
    # TASK: Load and sort DICOM files
    # <YOUR CODE HERE>
    
    # Get all DICOM files
    # dicom_files = []
    # for f in os.listdir(series_path):
    #     if f.endswith('.dcm'):
    #         filepath = os.path.join(series_path, f)
    #         try:
    #             ds = pydicom.dcmread(filepath)
    #             dicom_files.append(ds)
    #         except Exception as e:
    #             print(f"Warning: Could not read {f}: {e}")
    
    # Sort by instance number or slice location
    # dicom_files.sort(key=lambda x: int(x.InstanceNumber) if hasattr(x, 'InstanceNumber') else 0)
    
    # return dicom_files
    
    pass


def dcm_to_numpy(dicom_series):
    """
    Convert DICOM series to numpy volume.
    
    Args:
        dicom_series: List of pydicom Dataset objects
    
    Returns:
        tuple: (volume_array, voxel_spacing, metadata)
    """
    # TASK: Convert DICOM series to numpy array
    # <YOUR CODE HERE>
    
    # Stack slices
    # slices = [ds.pixel_array for ds in dicom_series]
    # volume = np.stack(slices, axis=0)
    
    # Get voxel spacing
    # pixel_spacing = dicom_series[0].PixelSpacing
    # slice_thickness = dicom_series[0].SliceThickness if hasattr(dicom_series[0], 'SliceThickness') else 1.0
    # voxel_spacing = (float(pixel_spacing[0]), float(pixel_spacing[1]), float(slice_thickness))
    
    # Extract metadata
    # metadata = {
    #     'PatientID': str(dicom_series[0].PatientID) if hasattr(dicom_series[0], 'PatientID') else 'Unknown',
    #     'StudyInstanceUID': str(dicom_series[0].StudyInstanceUID),
    #     'SeriesInstanceUID': str(dicom_series[0].SeriesInstanceUID),
    #     'StudyDate': str(dicom_series[0].StudyDate) if hasattr(dicom_series[0], 'StudyDate') else '',
    #     'SeriesDescription': str(dicom_series[0].SeriesDescription) if hasattr(dicom_series[0], 'SeriesDescription') else '',
    #     'Modality': str(dicom_series[0].Modality) if hasattr(dicom_series[0], 'Modality') else 'MR'
    # }
    
    # return volume, voxel_spacing, metadata
    
    pass


def get_series_for_inference(study_path, target_description="HippoCrop"):
    """
    Find the correct series for hippocampus segmentation.
    
    Args:
        study_path: Path to study directory
        target_description: String to match in SeriesDescription
    
    Returns:
        str: Path to the series directory, or None if not found
    """
    # TASK: Search for appropriate series
    # <YOUR CODE HERE>
    
    # Iterate through series in the study
    # for item in os.listdir(study_path):
    #     series_path = os.path.join(study_path, item)
    #     
    #     if os.path.isdir(series_path):
    #         # Check if directory contains DICOM files
    #         dicom_files = [f for f in os.listdir(series_path) if f.endswith('.dcm')]
    #         
    #         if dicom_files:
    #             # Read first DICOM file to check series description
    #             try:
    #                 ds = pydicom.dcmread(os.path.join(series_path, dicom_files[0]))
    #                 
    #                 if hasattr(ds, 'SeriesDescription'):
    #                     if target_description.lower() in ds.SeriesDescription.lower():
    #                         return series_path
    #             except Exception as e:
    #                 print(f"Warning: Could not read DICOM from {series_path}: {e}")
    
    # return None
    
    pass


def create_dicom_sr(volumes, original_dicom, output_path):
    """
    Create a DICOM Structured Report with hippocampus volume measurements.
    
    Args:
        volumes: Dictionary with volume measurements
        original_dicom: Original DICOM dataset (for copying metadata)
        output_path: Path to save the report
    
    Returns:
        str: Path to saved report
    """
    # TASK: Create DICOM Structured Report
    # <YOUR CODE HERE>
    
    # Create new DICOM dataset
    # ds = pydicom.Dataset()
    
    # Copy patient and study information from original
    # ds.PatientID = getattr(original_dicom, 'PatientID', 'Unknown')
    # ds.PatientName = getattr(original_dicom, 'PatientName', 'Unknown')
    # ds.PatientBirthDate = getattr(original_dicom, 'PatientBirthDate', '')
    # ds.PatientSex = getattr(original_dicom, 'PatientSex', '')
    
    # ds.StudyInstanceUID = getattr(original_dicom, 'StudyInstanceUID', pydicom.uid.generate_uid())
    # ds.StudyDate = getattr(original_dicom, 'StudyDate', datetime.now().strftime('%Y%m%d'))
    # ds.StudyTime = getattr(original_dicom, 'StudyTime', datetime.now().strftime('%H%M%S'))
    # ds.AccessionNumber = getattr(original_dicom, 'AccessionNumber', '')
    
    # Create new series for AI report
    # ds.SeriesInstanceUID = pydicom.uid.generate_uid()
    # ds.SeriesNumber = "999"
    # ds.SeriesDescription = "AI Hippocampus Volume Report"
    # ds.SeriesDate = datetime.now().strftime('%Y%m%d')
    # ds.SeriesTime = datetime.now().strftime('%H%M%S')
    
    # Set modality and SOP class
    # ds.Modality = "SR"
    # ds.SOPClassUID = "1.2.840.10008.5.1.4.1.1.88.11"  # Basic Text SR
    # ds.SOPInstanceUID = pydicom.uid.generate_uid()
    # ds.InstanceNumber = "1"
    
    # Create report content
    # report_text = f"""
    # HIPPOCAMPUS VOLUMETRY REPORT
    # 
    # Study Date: {ds.StudyDate}
    # Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    # 
    # AUTOMATED MEASUREMENTS:
    # 
    # Anterior Hippocampus Volume:  {volumes['anterior_mm3']:.2f} mm³
    # Posterior Hippocampus Volume: {volumes['posterior_mm3']:.2f} mm³
    # Total Hippocampus Volume:     {volumes['total_mm3']:.2f} mm³
    # 
    # REFERENCE RANGE:
    # Normal hippocampus volume: approximately 2500-4500 mm³
    # (Note: Reference range varies with age, sex, and hemisphere)
    # 
    # This report was generated by an automated AI system.
    # Clinical correlation is recommended.
    # """
    
    # Store report as text
    # # Option 1: Use TextValue (for proper SR)
    # # ds.TextValue = report_text
    # 
    # # Option 2: Use private tag (simpler)
    # ds.add_new([0x0009, 0x1001], 'LT', report_text)
    
    # Add some required DICOM attributes
    # ds.SpecificCharacterSet = 'ISO_IR 100'
    # ds.InstanceCreationDate = datetime.now().strftime('%Y%m%d')
    # ds.InstanceCreationTime = datetime.now().strftime('%H%M%S')
    
    # Save
    # ds.save_as(output_path, write_like_original=False)
    # print(f"DICOM SR saved to: {output_path}")
    
    # return output_path
    
    pass


def get_dicom_tag(dicom_dataset, tag_name, default=''):
    """
    Safely get a DICOM tag value.
    
    Args:
        dicom_dataset: pydicom Dataset
        tag_name: Name of the tag (e.g., 'PatientID')
        default: Default value if tag not present
    
    Returns:
        Tag value or default
    """
    # TASK: Implement safe tag retrieval
    # <YOUR CODE HERE>
    
    # return str(getattr(dicom_dataset, tag_name, default))
    
    pass


def validate_dicom_series(dicom_series):
    """
    Validate that a DICOM series is suitable for processing.
    
    Args:
        dicom_series: List of pydicom Dataset objects
    
    Returns:
        tuple: (is_valid, error_message)
    """
    # TASK: Implement validation checks
    # <YOUR CODE HERE>
    
    # Check if series is empty
    # if not dicom_series:
    #     return False, "Empty series"
    
    # Check if all slices have same dimensions
    # first_shape = dicom_series[0].pixel_array.shape
    # for ds in dicom_series[1:]:
    #     if ds.pixel_array.shape != first_shape:
    #         return False, "Inconsistent slice dimensions"
    
    # Check if series has reasonable number of slices
    # if len(dicom_series) < 5:
    #     return False, f"Too few slices ({len(dicom_series)})"
    
    # Check modality
    # if hasattr(dicom_series[0], 'Modality'):
    #     if dicom_series[0].Modality not in ['MR', 'CT']:
    #         return False, f"Unexpected modality: {dicom_series[0].Modality}"
    
    # return True, ""
    
    pass


def print_dicom_info(dicom_dataset):
    """
    Print useful information from a DICOM dataset.
    
    Args:
        dicom_dataset: pydicom Dataset
    """
    # TASK: Print useful DICOM information
    # <YOUR CODE HERE>
    
    # print("DICOM Information:")
    # print(f"  Patient ID: {get_dicom_tag(dicom_dataset, 'PatientID')}")
    # print(f"  Study Date: {get_dicom_tag(dicom_dataset, 'StudyDate')}")
    # print(f"  Modality: {get_dicom_tag(dicom_dataset, 'Modality')}")
    # print(f"  Series Description: {get_dicom_tag(dicom_dataset, 'SeriesDescription')}")
    # print(f"  Study Instance UID: {get_dicom_tag(dicom_dataset, 'StudyInstanceUID')}")
    # print(f"  Series Instance UID: {get_dicom_tag(dicom_dataset, 'SeriesInstanceUID')}")
    
    # if hasattr(dicom_dataset, 'pixel_array'):
    #     print(f"  Image Shape: {dicom_dataset.pixel_array.shape}")
    # if hasattr(dicom_dataset, 'PixelSpacing'):
    #     print(f"  Pixel Spacing: {dicom_dataset.PixelSpacing}")
    # if hasattr(dicom_dataset, 'SliceThickness'):
    #     print(f"  Slice Thickness: {dicom_dataset.SliceThickness}")
    
    pass


def anonymize_dicom(dicom_dataset):
    """
    Anonymize a DICOM dataset by removing patient information.
    
    Args:
        dicom_dataset: pydicom Dataset to anonymize (modified in place)
    
    Returns:
        pydicom.Dataset: Anonymized dataset
    """
    # TASK: Remove identifying information
    # <YOUR CODE HERE>
    
    # Replace patient identifying tags
    # dicom_dataset.PatientName = "ANONYMOUS"
    # dicom_dataset.PatientID = "ANON000"
    # if hasattr(dicom_dataset, 'PatientBirthDate'):
    #     dicom_dataset.PatientBirthDate = ""
    # if hasattr(dicom_dataset, 'PatientAddress'):
    #     del dicom_dataset.PatientAddress
    
    # return dicom_dataset
    
    pass


def find_all_studies(root_dir):
    """
    Recursively find all DICOM studies in a directory tree.
    
    Args:
        root_dir: Root directory to search
    
    Returns:
        list: List of study directory paths
    """
    # TASK: Find study directories
    # <YOUR CODE HERE>
    
    # studies = []
    # 
    # for root, dirs, files in os.walk(root_dir):
    #     # Check if directory contains DICOM files
    #     dcm_files = [f for f in files if f.endswith('.dcm')]
    #     
    #     if dcm_files:
    #         # This might be a series directory
    #         # Get parent as study directory
    #         study_dir = os.path.dirname(root)
    #         if study_dir not in studies:
    #             studies.append(study_dir)
    # 
    # return studies
    
    pass


# Test utilities
if __name__ == "__main__":
    """
    Test DICOM utilities.
    """
    print("Testing DICOM utilities...")
    
    # TASK: Add test code
    # <YOUR CODE HERE>
    
    print("DICOM utilities test complete!")


