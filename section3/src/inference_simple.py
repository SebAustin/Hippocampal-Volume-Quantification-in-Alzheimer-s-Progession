"""
Simplified DICOM inference pipeline for hippocampus segmentation.

This is a streamlined version that works with your trained model from Section 2.
It processes NIFTI volumes and generates reports without requiring full DICOM/PACS setup.

Usage:
    python inference_simple.py --input /path/to/volume.nii.gz
"""

import os
import sys
import argparse
import numpy as np
import nibabel as nib
import torch
import json
from datetime import datetime
from pathlib import Path

# Add section2 to path to import model
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../section2/src'))

from networks.RecursiveUNet import UNet


class HippocampusInference:
    """
    Inference agent for hippocampus segmentation.
    """
    
    def __init__(self, model_path, device='cpu'):
        """
        Initialize the inference agent.
        
        Args:
            model_path: Path to trained model checkpoint
            device: Device to run inference on
        """
        self.device = device
        print(f"Loading model from: {model_path}")
        
        # Initialize model
        self.model = UNet(n_channels=1, n_classes=3, base_filters=16)
        
        # Load trained weights
        checkpoint = torch.load(model_path, map_location=device)
        if 'model_state_dict' in checkpoint:
            self.model.load_state_dict(checkpoint['model_state_dict'])
        else:
            self.model.load_state_dict(checkpoint)
        
        self.model.to(device)
        self.model.eval()
        print("✓ Model loaded successfully")
    
    def preprocess(self, volume):
        """
        Preprocess volume for inference.
        
        Args:
            volume: numpy array of shape (D, H, W)
        
        Returns:
            torch.Tensor: Preprocessed volume of shape (1, 1, D, H, W)
        """
        # Normalize
        if np.max(volume) > 0:
            volume = (volume - np.mean(volume)) / np.std(volume)
        
        # Convert to tensor and add batch + channel dimensions
        volume_tensor = torch.from_numpy(volume).float()
        volume_tensor = volume_tensor.unsqueeze(0).unsqueeze(0)  # (1, 1, D, H, W)
        
        return volume_tensor
    
    def predict(self, volume):
        """
        Run inference on a volume.
        
        Args:
            volume: numpy array of shape (D, H, W)
        
        Returns:
            numpy array: Predicted segmentation mask (D, H, W)
        """
        # Preprocess
        volume_tensor = self.preprocess(volume).to(self.device)
        
        # Inference
        with torch.no_grad():
            output = self.model(volume_tensor)
            
            # Get class predictions
            predictions = torch.argmax(output, dim=1)
            
            # Convert to numpy
            pred_mask = predictions.squeeze().cpu().numpy()
        
        return pred_mask
    
    def calculate_volume(self, segmentation, voxel_spacing):
        """
        Calculate hippocampal volume from segmentation.
        
        Args:
            segmentation: Predicted segmentation mask
            voxel_spacing: Tuple of (spacing_x, spacing_y, spacing_z) in mm
        
        Returns:
            dict: Volume measurements
        """
        # Calculate voxel volume in mm³
        voxel_volume = float(np.prod(voxel_spacing))
        
        # Count voxels for each class
        anterior_voxels = int(np.sum(segmentation == 1))
        posterior_voxels = int(np.sum(segmentation == 2))
        total_voxels = anterior_voxels + posterior_voxels
        
        # Calculate volumes in mm³
        anterior_volume = float(anterior_voxels * voxel_volume)
        posterior_volume = float(posterior_voxels * voxel_volume)
        total_volume = float(total_voxels * voxel_volume)
        
        return {
            'total_volume_mm3': total_volume,
            'anterior_volume_mm3': anterior_volume,
            'posterior_volume_mm3': posterior_volume,
            'voxel_count': total_voxels,
            'voxel_spacing_mm': [float(x) for x in voxel_spacing],
            'voxel_volume_mm3': voxel_volume
        }
    
    def process_volume(self, volume_path):
        """
        Process a NIFTI volume and generate predictions.
        
        Args:
            volume_path: Path to NIFTI file
        
        Returns:
            dict: Results including segmentation and volume measurements
        """
        print(f"\nProcessing: {volume_path}")
        
        # Load NIFTI
        nifti = nib.load(volume_path)
        volume = nifti.get_fdata()
        voxel_spacing = nifti.header.get_zooms()[:3]
        
        print(f"  Volume shape: {volume.shape}")
        print(f"  Voxel spacing: {voxel_spacing} mm")
        
        # Run inference
        print("  Running segmentation...")
        segmentation = self.predict(volume)
        
        # Calculate volume
        print("  Calculating volume...")
        volume_stats = self.calculate_volume(segmentation, voxel_spacing)
        
        print(f"  ✓ Total hippocampal volume: {volume_stats['total_volume_mm3']:.2f} mm³")
        print(f"    - Anterior: {volume_stats['anterior_volume_mm3']:.2f} mm³")
        print(f"    - Posterior: {volume_stats['posterior_volume_mm3']:.2f} mm³")
        
        return {
            'input_file': str(volume_path),
            'segmentation': segmentation,
            'volume_stats': volume_stats,
            'timestamp': datetime.now().isoformat()
        }


def generate_report(results, output_path):
    """
    Generate a JSON report from inference results.
    
    Args:
        results: Inference results dictionary
        output_path: Path to save report
    """
    # Create report
    report = {
        'patient_info': {
            'study': Path(results['input_file']).stem,
            'timestamp': results['timestamp']
        },
        'measurements': results['volume_stats'],
        'interpretation': interpret_volume(results['volume_stats']['total_volume_mm3']),
        'model_info': {
            'name': 'Hippocampus Segmentation U-Net',
            'version': '1.0',
            'trained_on': 'Medical Decathlon Hippocampus Dataset'
        }
    }
    
    # Save report
    with open(output_path, 'w') as f:
        json.dump(report, f, indent=2)
    
    print(f"\n✓ Report saved to: {output_path}")
    
    return report


def interpret_volume(volume_mm3):
    """
    Provide clinical interpretation of volume measurement.
    
    Args:
        volume_mm3: Total hippocampal volume in mm³
    
    Returns:
        str: Interpretation text
    """
    # These thresholds are approximate and for demonstration only
    # In real clinical use, should be adjusted based on age, sex, ICV, etc.
    
    if volume_mm3 < 2500:
        return "Volume is below normal range. May indicate atrophy. Clinical correlation recommended."
    elif volume_mm3 <= 4500:
        return "Volume is within normal range."
    else:
        return "Volume is above normal range. Clinical correlation recommended."


def save_segmentation(segmentation, original_nifti_path, output_path):
    """
    Save segmentation mask as NIFTI file.
    
    Args:
        segmentation: Segmentation mask
        original_nifti_path: Path to original NIFTI (for header info)
        output_path: Path to save segmentation
    """
    # Load original NIFTI to copy header
    original_nifti = nib.load(original_nifti_path)
    
    # Create new NIFTI with segmentation
    seg_nifti = nib.Nifti1Image(segmentation.astype(np.int16), 
                                 original_nifti.affine, 
                                 original_nifti.header)
    
    # Save
    nib.save(seg_nifti, output_path)
    print(f"✓ Segmentation saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description='Run hippocampus segmentation inference on NIFTI volumes'
    )
    parser.add_argument(
        '--input',
        type=str,
        required=True,
        help='Path to input NIFTI file or directory'
    )
    parser.add_argument(
        '--model',
        type=str,
        default='../../section2/out/model.pth',
        help='Path to trained model'
    )
    parser.add_argument(
        '--output-dir',
        type=str,
        default='../out',
        help='Output directory for results'
    )
    parser.add_argument(
        '--device',
        type=str,
        default='cpu',
        choices=['cpu', 'cuda', 'mps'],
        help='Device to run inference on'
    )
    
    args = parser.parse_args()
    
    print("="*60)
    print("Hippocampus Segmentation Inference Pipeline")
    print("="*60)
    
    # Create output directory
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Initialize inference agent
    agent = HippocampusInference(args.model, device=args.device)
    
    # Process input
    input_path = Path(args.input)
    
    if input_path.is_file():
        # Single file
        files_to_process = [input_path]
    elif input_path.is_dir():
        # Directory - process all NIFTI files
        files_to_process = list(input_path.glob('*.nii.gz')) + list(input_path.glob('*.nii'))
    else:
        raise ValueError(f"Input path does not exist: {input_path}")
    
    print(f"\nFound {len(files_to_process)} file(s) to process")
    
    # Process each file
    all_results = []
    for volume_path in files_to_process:
        try:
            # Run inference
            results = agent.process_volume(volume_path)
            
            # Save outputs
            basename = volume_path.stem.replace('.nii', '')
            
            # Save segmentation
            seg_path = output_dir / f"{basename}_seg.nii.gz"
            save_segmentation(results['segmentation'], volume_path, seg_path)
            
            # Generate report
            report_path = output_dir / f"{basename}_report.json"
            report = generate_report(results, report_path)
            
            all_results.append(report)
            
        except Exception as e:
            print(f"✗ Error processing {volume_path}: {e}")
            continue
    
    # Save summary
    summary_path = output_dir / "inference_summary.json"
    with open(summary_path, 'w') as f:
        json.dump({
            'num_processed': len(all_results),
            'timestamp': datetime.now().isoformat(),
            'results': all_results
        }, f, indent=2)
    
    print(f"\n{'='*60}")
    print(f"✓ Processed {len(all_results)} volume(s)")
    print(f"✓ Results saved to: {output_dir}")
    print(f"{'='*60}")


if __name__ == '__main__':
    main()

