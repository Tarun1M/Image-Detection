"""
Simple script to view detection results
"""

import cv2
import matplotlib.pyplot as plt
import os
from pathlib import Path

def view_results():
    """Display original and detected images side by side."""
    output_dir = 'output'
    sample_dir = 'sample_images'
    
    # Get all detected images
    detected_images = [f for f in os.listdir(output_dir) if f.startswith('detected_')]
    
    if not detected_images:
        print("No detection results found in output folder!")
        return
    
    print(f"Found {len(detected_images)} detected image(s)")
    
    for detected_img in detected_images:
        # Get original image name
        original_name = detected_img.replace('detected_', '')
        original_path = os.path.join(sample_dir, original_name)
        detected_path = os.path.join(output_dir, detected_img)
        
        # Read images
        original = cv2.imread(original_path)
        detected = cv2.imread(detected_path)
        
        # Convert BGR to RGB for matplotlib
        original_rgb = cv2.cvtColor(original, cv2.COLOR_BGR2RGB)
        detected_rgb = cv2.cvtColor(detected, cv2.COLOR_BGR2RGB)
        
        # Create figure with subplots
        fig, axes = plt.subplots(1, 2, figsize=(15, 6))
        
        axes[0].imshow(original_rgb)
        axes[0].set_title('Original Image', fontsize=14, fontweight='bold')
        axes[0].axis('off')
        
        axes[1].imshow(detected_rgb)
        axes[1].set_title('YOLOv5 Detection Results', fontsize=14, fontweight='bold')
        axes[1].axis('off')
        
        plt.suptitle(f'Results for: {original_name}', fontsize=16, fontweight='bold')
        plt.tight_layout()
        
        # Save comparison
        comparison_path = os.path.join(output_dir, f'comparison_{original_name}')
        plt.savefig(comparison_path, dpi=150, bbox_inches='tight')
        print(f"✓ Saved comparison to: {comparison_path}")
        
        plt.close()
    
    print("\n✅ All comparisons saved to output folder!")

if __name__ == "__main__":
    view_results()
