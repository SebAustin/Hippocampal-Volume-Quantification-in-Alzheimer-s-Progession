"""
U-Net architecture for 3D medical image segmentation.

This implementation provides a 3D U-Net for hippocampus segmentation.
The architecture follows the classic U-Net design with encoder (contracting path)
and decoder (expanding path) with skip connections.

Reference: Ronneberger et al. "U-Net: Convolutional Networks for Biomedical Image Segmentation"
"""

import torch
import torch.nn as nn
import torch.nn.functional as F


class DoubleConv3D(nn.Module):
    """
    Double convolution block: Conv3D -> BatchNorm -> ReLU -> Conv3D -> BatchNorm -> ReLU
    
    This is a basic building block used in U-Net.
    """
    
    def __init__(self, in_channels, out_channels):
        """
        Initialize the double convolution block.
        
        Args:
            in_channels: Number of input channels
            out_channels: Number of output channels
        """
        super(DoubleConv3D, self).__init__()
        
        # TASK: Implement the double convolution block
        # Use: Conv3d -> BatchNorm3d -> ReLU -> Conv3d -> BatchNorm3d -> ReLU
        # Common parameters: kernel_size=3, padding=1
        # <YOUR CODE HERE>
        
        self.conv = nn.Sequential(
            nn.Conv3d(in_channels, out_channels, kernel_size=3, padding=1),
            nn.BatchNorm3d(out_channels),
            nn.ReLU(inplace=True),
            nn.Conv3d(out_channels, out_channels, kernel_size=3, padding=1),
            nn.BatchNorm3d(out_channels),
            nn.ReLU(inplace=True)
        )
    
    def forward(self, x):
        """
        Forward pass.
        
        Args:
            x: Input tensor
        
        Returns:
            torch.Tensor: Output after double convolution
        """
        # TASK: Implement forward pass
        # <YOUR CODE HERE>
        return self.conv(x)


class Down(nn.Module):
    """
    Downsampling block: MaxPool3D -> DoubleConv3D
    
    This reduces spatial dimensions while increasing feature channels.
    """
    
    def __init__(self, in_channels, out_channels):
        """
        Initialize the downsampling block.
        
        Args:
            in_channels: Number of input channels
            out_channels: Number of output channels
        """
        super(Down, self).__init__()
        
        # TASK: Implement downsampling block
        # Use MaxPool3d followed by DoubleConv3D
        # <YOUR CODE HERE>
        
        self.pool_conv = nn.Sequential(
            nn.MaxPool3d(2),
            DoubleConv3D(in_channels, out_channels)
        )
    
    def forward(self, x):
        """
        Forward pass.
        
        Args:
            x: Input tensor
        
        Returns:
            torch.Tensor: Downsampled output
        """
        # TASK: Implement forward pass
        # <YOUR CODE HERE>
        return self.pool_conv(x)


class Up(nn.Module):
    """
    Upsampling block: Upsample -> Conv3D -> Concatenate with skip connection -> DoubleConv3D
    
    This increases spatial dimensions while reducing feature channels.
    """
    
    def __init__(self, in_channels, out_channels, bilinear=True):
        """
        Initialize the upsampling block.
        
        Args:
            in_channels: Number of input channels
            out_channels: Number of output channels
            bilinear: Use bilinear upsampling (True) or transposed conv (False)
        """
        super(Up, self).__init__()
        
        # TASK: Implement upsampling
        # Option 1: Use nn.Upsample with mode='trilinear' for 3D
        # Option 2: Use nn.ConvTranspose3d
        # <YOUR CODE HERE>
        
        if bilinear:
            # Bilinear upsampling (actually trilinear for 3D)
            self.up = nn.Upsample(scale_factor=2, mode='trilinear', align_corners=True)
            self.conv = DoubleConv3D(in_channels, out_channels)
        else:
            # Transposed convolution
            self.up = nn.ConvTranspose3d(in_channels // 2, in_channels // 2, kernel_size=2, stride=2)
            self.conv = DoubleConv3D(in_channels, out_channels)
    
    def forward(self, x1, x2):
        """
        Forward pass with skip connection.
        
        Args:
            x1: Input from previous layer (to be upsampled)
            x2: Skip connection from encoder path
        
        Returns:
            torch.Tensor: Output after upsampling and concatenation
        """
        # TASK: Implement forward pass
        # 1. Upsample x1
        # 2. Concatenate with x2 along channel dimension
        # 3. Apply double convolution
        # <YOUR CODE HERE>
        
        # Upsample x1
        x1 = self.up(x1)
        
        # Handle potential size mismatches
        diffZ = x2.size()[2] - x1.size()[2]
        diffY = x2.size()[3] - x1.size()[3]
        diffX = x2.size()[4] - x1.size()[4]
        x1 = F.pad(x1, [diffX // 2, diffX - diffX // 2,
                        diffY // 2, diffY - diffY // 2,
                        diffZ // 2, diffZ - diffZ // 2])
        
        # Concatenate
        x = torch.cat([x2, x1], dim=1)
        
        # Apply convolution
        return self.conv(x)


class OutConv(nn.Module):
    """
    Output convolution block: 1x1x1 Conv3D to produce final segmentation.
    """
    
    def __init__(self, in_channels, out_channels):
        """
        Initialize the output convolution.
        
        Args:
            in_channels: Number of input channels
            out_channels: Number of output channels (num_classes)
        """
        super(OutConv, self).__init__()
        
        # TASK: Implement 1x1x1 convolution for final output
        # <YOUR CODE HERE>
        self.conv = nn.Conv3d(in_channels, out_channels, kernel_size=1)
    
    def forward(self, x):
        """
        Forward pass.
        
        Args:
            x: Input tensor
        
        Returns:
            torch.Tensor: Output segmentation logits
        """
        return self.conv(x)


class UNet(nn.Module):
    """
    3D U-Net model for volumetric segmentation.
    
    Architecture:
        Encoder (contracting path): Repeatedly apply Down blocks
        Bottleneck: Convolution at the lowest resolution
        Decoder (expanding path): Repeatedly apply Up blocks with skip connections
        Output: 1x1x1 convolution to produce class predictions
    """
    
    def __init__(self, n_channels=1, n_classes=3, base_filters=64, depth=4, bilinear=True):
        """
        Initialize U-Net model.
        
        Args:
            n_channels: Number of input channels (1 for grayscale)
            n_classes: Number of output classes (3 for background, anterior, posterior)
            base_filters: Number of filters in first layer (doubles each layer)
            depth: Depth of the U-Net (number of downsampling/upsampling steps)
            bilinear: Use bilinear upsampling (True) or transposed conv (False)
        """
        super(UNet, self).__init__()
        
        self.n_channels = n_channels
        self.n_classes = n_classes
        self.bilinear = bilinear
        
        # TASK: Implement U-Net architecture
        
        # Initial convolution
        self.inc = DoubleConv3D(n_channels, base_filters)
        
        # Encoder (downsampling path) - using 3 levels to reduce memory
        self.down1 = Down(base_filters, base_filters * 2)
        self.down2 = Down(base_filters * 2, base_filters * 4)
        self.down3 = Down(base_filters * 4, base_filters * 8)
        
        # Decoder (upsampling path)
        # Note: Channels are doubled due to skip connections
        self.up1 = Up(base_filters * 12, base_filters * 4, bilinear)  # 8 + 4 from skip
        self.up2 = Up(base_filters * 6, base_filters * 2, bilinear)   # 4 + 2 from skip
        self.up3 = Up(base_filters * 3, base_filters, bilinear)        # 2 + 1 from skip
        
        # Output convolution
        self.outc = OutConv(base_filters, n_classes)
    
    def forward(self, x):
        """
        Forward pass through U-Net.
        
        Args:
            x: Input tensor of shape (B, C, D, H, W)
        
        Returns:
            torch.Tensor: Output segmentation logits of shape (B, n_classes, D, H, W)
        """
        # TASK: Implement forward pass
        
        # Initial convolution
        x1 = self.inc(x)
        
        # Encoder
        x2 = self.down1(x1)
        x3 = self.down2(x2)
        x4 = self.down3(x3)
        
        # Decoder with skip connections
        x = self.up1(x4, x3)
        x = self.up2(x, x2)
        x = self.up3(x, x1)
        
        # Output
        logits = self.outc(x)
        
        return logits
    
    def use_checkpointing(self):
        """
        Enable gradient checkpointing to reduce memory usage during training.
        
        This is useful for large 3D volumes that might not fit in GPU memory.
        """
        # TASK: Implement gradient checkpointing if needed
        # This is optional but can be useful for memory-constrained environments
        # <YOUR CODE HERE>
        pass


def count_parameters(model):
    """
    Count the number of trainable parameters in the model.
    
    Args:
        model: PyTorch model
    
    Returns:
        int: Number of trainable parameters
    """
    return sum(p.numel() for p in model.parameters() if p.requires_grad)


# Test the model
if __name__ == "__main__":
    """
    Test script to verify U-Net construction and forward pass.
    """
    print("Testing U-Net model...")
    
    # TASK: Create a model instance
    # model = UNet(n_channels=1, n_classes=3, base_filters=64)
    # <YOUR CODE HERE>
    
    # TASK: Print model summary
    # print(model)
    # print(f"Number of parameters: {count_parameters(model):,}")
    # <YOUR CODE HERE>
    
    # TASK: Test forward pass with dummy input
    # Create a dummy input tensor (B=1, C=1, D=64, H=64, W=64)
    # x = torch.randn(1, 1, 64, 64, 64)
    # output = model(x)
    # print(f"Input shape: {x.shape}")
    # print(f"Output shape: {output.shape}")
    # <YOUR CODE HERE>
    
    print("Model test complete!")


