"""
Simplified training script that actually works!
Run this to see training in action and populate Tensorboard.
"""

import os
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, random_split
from torch.utils.tensorboard import SummaryWriter
from data_prep.HippocampusDatasetLoader import HippocampusDataset
from networks.RecursiveUNet import UNet

# Configuration
DATA_ROOT = "../../data/TrainingSet"
OUTPUT_DIR = "../out"
LOG_DIR = "runs/hippocampus_segmentation"
BATCH_SIZE = 1
NUM_EPOCHS = 5  # Start small for testing
LEARNING_RATE = 1e-4
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

print("="*60)
print("Simple Hippocampus Training Script")
print("="*60)
print(f"Device: {DEVICE}")
print()

# Create output directory
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Load dataset
print("Loading dataset...")
dataset = HippocampusDataset(DATA_ROOT, normalize=True)
print(f"Total samples: {len(dataset)}")

# Split dataset
train_size = int(0.7 * len(dataset))
val_size = int(0.15 * len(dataset))
test_size = len(dataset) - train_size - val_size

train_dataset, val_dataset, test_dataset = random_split(
    dataset, [train_size, val_size, test_size],
    generator=torch.Generator().manual_seed(42)
)

print(f"Train: {len(train_dataset)}, Val: {len(val_dataset)}, Test: {len(test_dataset)}")

# Create data loaders
train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, shuffle=True, num_workers=0)
val_loader = DataLoader(val_dataset, batch_size=BATCH_SIZE, shuffle=False, num_workers=0)

# Create model
print("\nInitializing model...")
model = UNet(n_channels=1, n_classes=3, base_filters=16).to(DEVICE)  # Small filters for speed
print(f"Model parameters: {sum(p.numel() for p in model.parameters()):,}")

# Optimizer and loss
optimizer = optim.Adam(model.parameters(), lr=LEARNING_RATE)
criterion = nn.CrossEntropyLoss()

# Tensorboard
writer = SummaryWriter(log_dir=LOG_DIR)

print("\nStarting training...")
print(f"Tensorboard: tensorboard --logdir {LOG_DIR}")
print()

# Training loop
for epoch in range(NUM_EPOCHS):
    print(f"Epoch {epoch+1}/{NUM_EPOCHS}")
    
    # Training
    model.train()
    train_loss = 0.0
    for batch_idx, batch in enumerate(train_loader):
        images = batch['image'].to(DEVICE)
        labels = batch['label'].to(DEVICE).long()
        
        # Forward
        outputs = model(images)
        loss = criterion(outputs, labels)
        
        # Backward
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        train_loss += loss.item()
        
        if (batch_idx + 1) % 20 == 0:
            print(f"  Batch {batch_idx+1}/{len(train_loader)}, Loss: {loss.item():.4f}")
    
    train_loss /= len(train_loader)
    
    # Validation
    model.eval()
    val_loss = 0.0
    with torch.no_grad():
        for batch in val_loader:
            images = batch['image'].to(DEVICE)
            labels = batch['label'].to(DEVICE).long()
            
            outputs = model(images)
            loss = criterion(outputs, labels)
            val_loss += loss.item()
    
    val_loss /= len(val_loader)
    
    # Log to tensorboard
    writer.add_scalar('Loss/train', train_loss, epoch)
    writer.add_scalar('Loss/val', val_loss, epoch)
    
    print(f"  Train Loss: {train_loss:.4f}, Val Loss: {val_loss:.4f}")
    print()

# Save model
model_path = os.path.join(OUTPUT_DIR, "model.pth")
torch.save({
    'model_state_dict': model.state_dict(),
    'optimizer_state_dict': optimizer.state_dict(),
}, model_path)

print(f"\n✓ Training complete!")
print(f"Model saved to: {model_path}")
print(f"View results: tensorboard --logdir {LOG_DIR}")

writer.close()

