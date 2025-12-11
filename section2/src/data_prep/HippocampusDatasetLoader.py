"""
PyTorch Dataset class for loading hippocampus MRI volumes.

This module loads NIFTI files (images and segmentation masks) and prepares them
for training a 3D segmentation model.
"""

import os
import numpy as np
import nibabel as nib
import torch
from torch.utils.data import Dataset


class HippocampusDataset(Dataset):
    """
    PyTorch Dataset for hippocampus segmentation.
    
    This dataset loads 3D MRI volumes and their corresponding segmentation masks.
    The segmentation has 3 classes:
        - 0: Background
        - 1: Anterior hippocampus
        - 2: Posterior hippocampus
    """
    
    def __init__(self, root_dir, transform=None, normalize=True):
        """
        Initialize the dataset.
        
        Args:
            root_dir: Root directory containing imagesTr and labelsTr folders
            transform: Optional transform to be applied to the data
            normalize: Whether to normalize the image intensities
        """
        self.root_dir = root_dir
        self.transform = transform
        self.normalize = normalize
        
        # TASK: Define paths to image and label directories
        # Hint: Images are in imagesTr/, labels are in labelsTr/
        # <YOUR CODE HERE>
        self.image_dir = os.path.join(root_dir, "imagesTr")
        self.label_dir = os.path.join(root_dir, "labelsTr")
        
        # TASK: Get list of image and label files
        # Hint: Filter for .nii.gz files and sort them
        # <YOUR CODE HERE>
        self.image_files = sorted([f for f in os.listdir(self.image_dir) if f.endswith('.nii.gz')])
        self.label_files = sorted([f for f in os.listdir(self.label_dir) if f.endswith('.nii.gz')])
        
        # Verify that we have matching image and label files
        assert len(self.image_files) == len(self.label_files), \
            f"Mismatch: {len(self.image_files)} images vs {len(self.label_files)} labels"
        
        print(f"Loaded {len(self.image_files)} volumes from {root_dir}")
    
    def __len__(self):
        """
        Return the total number of samples in the dataset.
        
        Returns:
            int: Number of samples
        """
        # TASK: Implement this method
        # <YOUR CODE HERE>
        return len(self.image_files)
    
    def __getitem__(self, idx):
        """
        Load and return a sample from the dataset.
        
        Args:
            idx: Index of the sample to load
        
        Returns:
            dict: Dictionary containing:
                - 'image': 3D image volume (C, D, H, W) tensor
                - 'label': 3D segmentation mask (D, H, W) tensor
                - 'filename': Name of the file
        """
        # TASK: Load the image and label NIFTI files
        # Hint: Use nibabel to load .nii.gz files
        # <YOUR CODE HERE>
        
        # Get filenames
        img_name = self.image_files[idx]
        lbl_name = self.label_files[idx]
        
        # Load NIFTI files
        # TASK: Load image and label using nibabel
        img_path = os.path.join(self.image_dir, img_name)
        lbl_path = os.path.join(self.label_dir, lbl_name)
        img_nifti = nib.load(img_path)
        lbl_nifti = nib.load(lbl_path)
        
        # TASK: Extract numpy arrays from NIFTI objects
        # Hint: Use .get_fdata() method
        image = img_nifti.get_fdata().astype(np.float32)
        label = lbl_nifti.get_fdata().astype(np.int64)
        
        # TASK: Normalize the image if requested
        if self.normalize:
            # Hint: Common normalization: (image - mean) / std
            # Z-score normalization
            mean = np.mean(image)
            std = np.std(image)
            if std > 0:
                image = (image - mean) / std
        
        # TASK: Convert to tensors
        # Hint: PyTorch expects (C, D, H, W) format for 3D volumes
        # Add channel dimension to image
        image = torch.from_numpy(image).unsqueeze(0)  # Add channel dimension: (D, H, W) -> (1, D, H, W)
        label = torch.from_numpy(label)  # Keep as (D, H, W)
        
        # TASK: Apply transforms if any
        if self.transform:
            # Transform would be applied here if implemented
            pass
        
        # TASK: Return dictionary with image, label, and metadata
        sample = {
            'image': image,
            'label': label,
            'filename': img_name
        }
        
        return sample
    
    def get_voxel_spacing(self, idx):
        """
        Get the voxel spacing for a specific volume.
        
        This is useful for calculating physical volumes in mm³.
        
        Args:
            idx: Index of the volume
        
        Returns:
            tuple: (x_spacing, y_spacing, z_spacing) in mm
        """
        # TASK: Load the NIFTI file and extract voxel spacing
        # Hint: Use header.get_zooms()
        # <YOUR CODE HERE>
        img_path = os.path.join(self.image_dir, self.image_files[idx])
        img_nifti = nib.load(img_path)
        spacing = img_nifti.header.get_zooms()
        return tuple(spacing[:3])


def load_nifti_volume(filepath):
    """
    Load a NIFTI volume and return as numpy array.
    
    Args:
        filepath: Path to .nii or .nii.gz file
    
    Returns:
        numpy.ndarray: Volume data
    """
    # TASK: Implement NIFTI loading
    # <YOUR CODE HERE>
    
    pass


def normalize_volume(volume, method='zscore'):
    """
    Normalize a 3D volume.
    
    Args:
        volume: numpy array of volume data
        method: Normalization method ('zscore', 'minmax', or 'custom')
    
    Returns:
        numpy.ndarray: Normalized volume
    """
    # TASK: Implement normalization methods
    # <YOUR CODE HERE>
    
    if method == 'zscore':
        # Z-score normalization: (x - mean) / std
        # <YOUR CODE HERE>
        pass
    
    elif method == 'minmax':
        # Min-max scaling: (x - min) / (max - min)
        # <YOUR CODE HERE>
        pass
    
    elif method == 'custom':
        # TASK: Implement a custom normalization if desired
        # For example, clip to certain percentiles then normalize
        # <YOUR CODE HERE>
        pass
    
    return volume


# Optional: Data augmentation transforms
class RandomFlip3D:
    """
    Randomly flip the volume along one or more axes.
    
    This is a simple data augmentation for 3D medical images.
    """
    
    def __init__(self, p=0.5):
        """
        Args:
            p: Probability of applying the flip
        """
        self.p = p
    
    def __call__(self, sample):
        """
        Apply random flip to the sample.
        
        Args:
            sample: Dictionary with 'image' and 'label' tensors
        
        Returns:
            dict: Transformed sample
        """
        # TASK: Implement random flipping
        # Hint: Use np.random.rand() and np.flip()
        # Make sure to flip both image and label the same way
        # <YOUR CODE HERE>
        
        return sample


class RandomRotation3D:
    """
    Randomly rotate the volume by 90, 180, or 270 degrees.
    
    This is another data augmentation technique.
    """
    
    def __init__(self, p=0.5):
        """
        Args:
            p: Probability of applying rotation
        """
        self.p = p
    
    def __call__(self, sample):
        """
        Apply random rotation to the sample.
        
        Args:
            sample: Dictionary with 'image' and 'label' tensors
        
        Returns:
            dict: Transformed sample
        """
        # TASK: Implement random rotation
        # Hint: Use np.rot90() with random k parameter
        # <YOUR CODE HERE>
        
        return sample


# Test the dataset loading
if __name__ == "__main__":
    """
    Test script to verify dataset loading works correctly.
    """
    print("Testing HippocampusDataset...")
    
    # TASK: Create a dataset instance
    # <YOUR CODE HERE>
    
    # TASK: Load a sample and print its properties
    # <YOUR CODE HERE>
    
    print("Dataset test complete!")


