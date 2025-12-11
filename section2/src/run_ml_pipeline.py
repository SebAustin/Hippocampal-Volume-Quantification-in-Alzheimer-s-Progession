"""
Main script to run the machine learning pipeline for hippocampus segmentation.

This script:
1. Loads and splits the dataset into train/validation/test sets
2. Initializes the U-Net model
3. Trains the model with validation
4. Saves the trained model
5. Runs inference on the test set
6. Generates evaluation metrics
"""

import os
import json
import torch
import numpy as np
from torch.utils.data import DataLoader
import torch.nn as nn
import torch.optim as optim
from torch.utils.tensorboard import SummaryWriter

from data_prep.HippocampusDatasetLoader import HippocampusDataset
from networks.RecursiveUNet import UNet
from experiments.UNetExperiment import UNetExperiment
from inference.UNetInferenceAgent import UNetInferenceAgent
from utils.volume_stats import Dice3d, Jaccard3d


class Config:
    """
    Configuration class for the ML pipeline.
    
    TASK: Adjust these parameters as needed for your experiments.
    """
    # Data paths
    # TASK: Update these paths based on your environment
    data_root = "/data/TrainingSet"
    test_data_root = "/data/TestVolumes"
    output_dir = "../out"
    
    # Model parameters
    n_classes = 3  # background, anterior hippocampus, posterior hippocampus
    learning_rate = 1e-4
    batch_size = 1  # 3D volumes are large, often use batch_size=1
    num_epochs = 10  # TASK: Increase for better results (e.g., 50-100)
    
    # Data split ratios
    train_ratio = 0.7
    val_ratio = 0.15
    test_ratio = 0.15
    
    # Model architecture
    # TASK: Experiment with different architecture parameters
    unet_depth = 4
    unet_filters = 64
    
    # Training
    device = "cuda" if torch.cuda.is_available() else "cpu"
    save_frequency = 5  # Save model every N epochs
    
    # Tensorboard
    log_dir = "runs/hippocampus_segmentation"
    
    # Random seed for reproducibility
    random_seed = 42


def split_dataset(dataset, train_ratio=0.7, val_ratio=0.15, test_ratio=0.15, seed=42):
    """
    Split dataset into train, validation, and test sets.
    
    Args:
        dataset: The full dataset
        train_ratio: Proportion for training
        val_ratio: Proportion for validation
        test_ratio: Proportion for testing
        seed: Random seed for reproducibility
    
    Returns:
        tuple: (train_dataset, val_dataset, test_dataset)
    """
    # TASK: Implement dataset splitting
    # Hint: Use torch.utils.data.random_split with a generator for reproducibility
    # <YOUR CODE HERE>
    
    pass


def create_data_loaders(train_dataset, val_dataset, test_dataset, batch_size=1):
    """
    Create data loaders for train, validation, and test sets.
    
    Args:
        train_dataset: Training dataset
        val_dataset: Validation dataset
        test_dataset: Test dataset
        batch_size: Batch size for data loaders
    
    Returns:
        tuple: (train_loader, val_loader, test_loader)
    """
    # TASK: Create DataLoader objects
    # Hint: Consider using shuffle=True for training, shuffle=False for val/test
    # <YOUR CODE HERE>
    
    pass


def train_model(config):
    """
    Main training function.
    
    Args:
        config: Configuration object
    """
    print(f"Using device: {config.device}")
    print(f"Output directory: {config.output_dir}")
    
    # Create output directory
    os.makedirs(config.output_dir, exist_ok=True)
    
    # TASK: Set random seeds for reproducibility
    # Hint: Set seeds for numpy, torch, and torch.cuda
    # <YOUR CODE HERE>
    
    # TASK: Load the full dataset
    # Hint: Use the HippocampusDataset class from data_prep
    print("Loading dataset...")
    # <YOUR CODE HERE>
    
    # TASK: Split the dataset
    print("Splitting dataset...")
    # <YOUR CODE HERE>
    
    # TASK: Create data loaders
    print("Creating data loaders...")
    # <YOUR CODE HERE>
    
    print(f"Train samples: {len(train_dataset)}")
    print(f"Val samples: {len(val_dataset)}")
    print(f"Test samples: {len(test_dataset)}")
    
    # TASK: Initialize the model
    print("\nInitializing model...")
    # Hint: Use the UNet class from networks
    # <YOUR CODE HERE>
    
    # TASK: Create optimizer and loss function
    # Hint: Consider using Adam optimizer and appropriate loss for segmentation
    # Common losses: CrossEntropyLoss, Dice Loss, or combination
    # <YOUR CODE HERE>
    
    # TASK: Initialize Tensorboard writer
    # <YOUR CODE HERE>
    
    # TASK: Create the experiment object
    # Hint: Use UNetExperiment class which handles training loop
    # <YOUR CODE HERE>
    
    # TASK: Run training
    print("\nStarting training...")
    # <YOUR CODE HERE>
    
    # TASK: Save the final model
    model_path = os.path.join(config.output_dir, "model.pth")
    print(f"\nSaving model to {model_path}")
    # <YOUR CODE HERE>
    
    print("Training complete!")
    
    return model, test_loader


def evaluate_model(model, test_loader, config):
    """
    Evaluate the model on the test set.
    
    Args:
        model: Trained model
        test_loader: Test data loader
        config: Configuration object
    
    Returns:
        dict: Evaluation metrics
    """
    print("\nEvaluating model on test set...")
    
    # TASK: Create inference agent
    # Hint: Use UNetInferenceAgent class
    # <YOUR CODE HERE>
    
    # TASK: Run inference on test set and calculate metrics
    # Calculate Dice and Jaccard scores
    # <YOUR CODE HERE>
    
    # TASK: Compute average metrics
    results = {
        "dice_mean": 0.0,  # TASK: Calculate
        "dice_std": 0.0,   # TASK: Calculate
        "jaccard_mean": 0.0,  # TASK: Calculate
        "jaccard_std": 0.0,   # TASK: Calculate
        # TASK: Add more metrics if desired
    }
    
    # Print results
    print("\n" + "="*50)
    print("TEST SET RESULTS")
    print("="*50)
    print(f"Dice Score:    {results['dice_mean']:.4f} ± {results['dice_std']:.4f}")
    print(f"Jaccard Score: {results['jaccard_mean']:.4f} ± {results['jaccard_std']:.4f}")
    print("="*50)
    
    # TASK: Save results to JSON file
    results_path = os.path.join(config.output_dir, "results.json")
    print(f"\nSaving results to {results_path}")
    # <YOUR CODE HERE>
    
    return results


def main():
    """
    Main function to run the entire pipeline.
    """
    print("="*60)
    print("Hippocampus Segmentation Training Pipeline")
    print("="*60)
    
    # Load configuration
    config = Config()
    
    # TASK: Train the model
    # <YOUR CODE HERE>
    
    # TASK: Evaluate the model
    # <YOUR CODE HERE>
    
    print("\nPipeline complete!")
    print(f"Check Tensorboard logs at: {config.log_dir}")
    print(f"To view: tensorboard --logdir {config.log_dir} --bind_all")


if __name__ == "__main__":
    main()


