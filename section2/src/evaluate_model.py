"""
Model Evaluation Script - Generate Test Results with Dice Scores

This script evaluates the trained U-Net model on the test set and generates
a results.json file with Dice coefficient scores as required by Udacity.

Usage:
    python evaluate_model.py
"""

import os
import json
import torch
import numpy as np
from torch.utils.data import DataLoader, Subset
from datetime import datetime
from tqdm import tqdm

# Import model components
from data_prep.HippocampusDatasetLoader import HippocampusDataset
from networks.RecursiveUNet import UNet


def dice_coefficient(pred, target, class_id=None):
    """
    Calculate Dice coefficient for binary segmentation.
    
    Args:
        pred: Predicted segmentation (numpy array)
        target: Ground truth segmentation (numpy array)
        class_id: If specified, calculate Dice for specific class only
    
    Returns:
        float: Dice coefficient (0-1, higher is better)
    """
    if class_id is not None:
        pred = (pred == class_id).astype(np.float32)
        target = (target == class_id).astype(np.float32)
    else:
        # For multi-class, consider any non-background as positive
        pred = (pred > 0).astype(np.float32)
        target = (target > 0).astype(np.float32)
    
    # Calculate intersection and sum
    intersection = np.sum(pred * target)
    pred_sum = np.sum(pred)
    target_sum = np.sum(target)
    
    # Avoid division by zero
    if pred_sum + target_sum == 0:
        return 1.0 if intersection == 0 else 0.0
    
    dice = (2.0 * intersection) / (pred_sum + target_sum)
    return float(dice)


def jaccard_index(pred, target, class_id=None):
    """
    Calculate Jaccard Index (IoU) for segmentation.
    
    Args:
        pred: Predicted segmentation (numpy array)
        target: Ground truth segmentation (numpy array)
        class_id: If specified, calculate IoU for specific class only
    
    Returns:
        float: Jaccard index (0-1, higher is better)
    """
    if class_id is not None:
        pred = (pred == class_id).astype(np.float32)
        target = (target == class_id).astype(np.float32)
    else:
        pred = (pred > 0).astype(np.float32)
        target = (target > 0).astype(np.float32)
    
    intersection = np.sum(pred * target)
    union = np.sum(pred) + np.sum(target) - intersection
    
    if union == 0:
        return 1.0 if intersection == 0 else 0.0
    
    return float(intersection / union)


def evaluate_model(model, test_loader, device='cpu'):
    """
    Evaluate model on test set and calculate metrics.
    
    Args:
        model: Trained U-Net model
        test_loader: DataLoader for test data
        device: Device to run on
    
    Returns:
        dict: Results dictionary with metrics
    """
    model.eval()
    
    # Metrics storage
    dice_scores_overall = []
    dice_scores_anterior = []
    dice_scores_posterior = []
    jaccard_scores = []
    
    print("Evaluating model on test set...")
    print(f"Test set size: {len(test_loader.dataset)}")
    
    with torch.no_grad():
        for batch_idx, batch in enumerate(tqdm(test_loader, desc="Evaluation")):
            images = batch['image'].to(device)
            labels = batch['label'].cpu().numpy()
            
            # Run inference
            outputs = model(images)
            predictions = torch.argmax(outputs, dim=1).cpu().numpy()
            
            # Calculate metrics for each sample in batch
            for pred, target in zip(predictions, labels):
                # Overall Dice (all hippocampus)
                dice_overall = dice_coefficient(pred, target)
                dice_scores_overall.append(dice_overall)
                
                # Anterior Dice (class 1)
                dice_ant = dice_coefficient(pred, target, class_id=1)
                dice_scores_anterior.append(dice_ant)
                
                # Posterior Dice (class 2)
                dice_post = dice_coefficient(pred, target, class_id=2)
                dice_scores_posterior.append(dice_post)
                
                # Jaccard Index
                jaccard = jaccard_index(pred, target)
                jaccard_scores.append(jaccard)
    
    # Calculate summary statistics
    results = {
        'test_set_size': len(dice_scores_overall),
        'dice_coefficient': {
            'overall': {
                'mean': float(np.mean(dice_scores_overall)),
                'std': float(np.std(dice_scores_overall)),
                'min': float(np.min(dice_scores_overall)),
                'max': float(np.max(dice_scores_overall)),
                'median': float(np.median(dice_scores_overall))
            },
            'anterior': {
                'mean': float(np.mean(dice_scores_anterior)),
                'std': float(np.std(dice_scores_anterior)),
                'min': float(np.min(dice_scores_anterior)),
                'max': float(np.max(dice_scores_anterior)),
                'median': float(np.median(dice_scores_anterior))
            },
            'posterior': {
                'mean': float(np.mean(dice_scores_posterior)),
                'std': float(np.std(dice_scores_posterior)),
                'min': float(np.min(dice_scores_posterior)),
                'max': float(np.max(dice_scores_posterior)),
                'median': float(np.median(dice_scores_posterior))
            }
        },
        'jaccard_index': {
            'mean': float(np.mean(jaccard_scores)),
            'std': float(np.std(jaccard_scores)),
            'min': float(np.min(jaccard_scores)),
            'max': float(np.max(jaccard_scores)),
            'median': float(np.median(jaccard_scores))
        },
        'evaluation_date': datetime.now().isoformat(),
        'model_info': {
            'model_file': '../out/model.pth',
            'architecture': '3D U-Net',
            'parameters': sum(p.numel() for p in model.parameters())
        }
    }
    
    return results


def main():
    print("="*60)
    print("Model Evaluation - Generate Test Results")
    print("="*60)
    print()
    
    # Configuration
    DATA_ROOT = "../../data/TrainingSet"
    MODEL_PATH = "../out/model.pth"
    OUTPUT_PATH = "../out/results.json"
    DEVICE = "cpu"  # Change to "cuda" if GPU available
    
    # Load dataset
    print("Loading dataset...")
    dataset = HippocampusDataset(DATA_ROOT, normalize=True)
    
    # Use same split as training (70/15/15)
    train_size = int(0.7 * len(dataset))
    val_size = int(0.15 * len(dataset))
    test_size = len(dataset) - train_size - val_size
    
    # Create test set using same random seed as training
    from torch.utils.data import random_split
    _, _, test_dataset = random_split(
        dataset, [train_size, val_size, test_size],
        generator=torch.Generator().manual_seed(42)
    )
    
    print(f"Test set size: {len(test_dataset)}")
    
    # Create test loader
    test_loader = DataLoader(test_dataset, batch_size=1, shuffle=False, num_workers=0)
    
    # Load model
    print(f"\nLoading model from: {MODEL_PATH}")
    model = UNet(n_channels=1, n_classes=3, base_filters=16)
    checkpoint = torch.load(MODEL_PATH, map_location=DEVICE)
    
    if 'model_state_dict' in checkpoint:
        model.load_state_dict(checkpoint['model_state_dict'])
    else:
        model.load_state_dict(checkpoint)
    
    model.to(DEVICE)
    model.eval()
    print("✓ Model loaded successfully")
    print()
    
    # Run evaluation
    results = evaluate_model(model, test_loader, device=DEVICE)
    
    # Print results
    print("\n" + "="*60)
    print("EVALUATION RESULTS")
    print("="*60)
    print(f"\nTest Set Size: {results['test_set_size']} volumes")
    print(f"\nDice Coefficient (Overall Hippocampus):")
    print(f"  Mean:   {results['dice_coefficient']['overall']['mean']:.4f}")
    print(f"  Std:    {results['dice_coefficient']['overall']['std']:.4f}")
    print(f"  Median: {results['dice_coefficient']['overall']['median']:.4f}")
    print(f"  Range:  [{results['dice_coefficient']['overall']['min']:.4f}, {results['dice_coefficient']['overall']['max']:.4f}]")
    
    print(f"\nDice Coefficient (Anterior):")
    print(f"  Mean:   {results['dice_coefficient']['anterior']['mean']:.4f}")
    
    print(f"\nDice Coefficient (Posterior):")
    print(f"  Mean:   {results['dice_coefficient']['posterior']['mean']:.4f}")
    
    print(f"\nJaccard Index (IoU):")
    print(f"  Mean:   {results['jaccard_index']['mean']:.4f}")
    print(f"  Std:    {results['jaccard_index']['std']:.4f}")
    
    # Save results
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n{'='*60}")
    print(f"✓ Results saved to: {OUTPUT_PATH}")
    print(f"{'='*60}")
    
    # Performance assessment
    mean_dice = results['dice_coefficient']['overall']['mean']
    if mean_dice >= 0.90:
        print("\n🎉 EXCELLENT! Dice score ≥ 0.90 (exceeds target)")
    elif mean_dice >= 0.85:
        print("\n✅ GOOD! Dice score ≥ 0.85 (meets target)")
    elif mean_dice >= 0.80:
        print("\n⚠️  ACCEPTABLE Dice score ≥ 0.80 (slightly below target)")
    else:
        print("\n❌ Dice score < 0.80 (consider retraining with more epochs)")


if __name__ == '__main__':
    main()

