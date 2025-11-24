"""
YOLOv5 Object Detection Script
This script uses YOLOv5 to detect objects in sample images.
"""

import torch
from ultralytics import YOLO
import cv2
import os
from pathlib import Path
import matplotlib.pyplot as plt

def create_directories():
    """Create necessary directories for the project."""
    os.makedirs('sample_images', exist_ok=True)
    os.makedirs('output', exist_ok=True)
    print("✓ Created directories: sample_images/ and output/")

def download_sample_images():
    """Download sample images for testing."""
    import urllib.request
    
    # Use Ultralytics sample images (reliable URLs)
    sample_images = {
        'bus.jpg': 'https://ultralytics.com/images/bus.jpg',
        'zidane.jpg': 'https://ultralytics.com/images/zidane.jpg',
    }
    
    print("\n📥 Downloading sample images...")
    for filename, url in sample_images.items():
        filepath = os.path.join('sample_images', filename)
        if not os.path.exists(filepath):
            try:
                urllib.request.urlretrieve(url, filepath)
                print(f"  ✓ Downloaded: {filename}")
            except Exception as e:
                print(f"  ✗ Failed to download {filename}: {e}")
        else:
            print(f"  ✓ Already exists: {filename}")

def load_model():
    """Load YOLOv5 pre-trained model."""
    print("\n🔄 Loading YOLOv5 model...")
    # Using YOLOv5 small model (faster, good for demo)
    model = YOLO('yolov5s.pt')
    print("✓ Model loaded successfully!")
    return model

def detect_objects(model, image_path):
    """
    Detect objects in an image using YOLOv5.
    
    Args:
        model: YOLOv5 model
        image_path: Path to the input image
    
    Returns:
        Results object with detections
    """
    print(f"\n🔍 Processing: {os.path.basename(image_path)}")
    
    # Run inference
    results = model(image_path)
    
    return results

def save_results(results, image_path, output_dir='output'):
    """
    Save detection results with bounding boxes.
    
    Args:
        results: Detection results from YOLOv5
        image_path: Original image path
        output_dir: Directory to save output
    """
    # Get the original image name
    image_name = os.path.basename(image_path)
    output_path = os.path.join(output_dir, f'detected_{image_name}')
    
    # Save the annotated image
    results[0].save(output_path)
    
    # Print detection information
    detections = results[0].boxes
    if len(detections) > 0:
        print(f"  ✓ Detected {len(detections)} object(s)")
        
        # Print detected classes
        for detection in detections:
            class_id = int(detection.cls[0])
            confidence = float(detection.conf[0])
            class_name = results[0].names[class_id]
            print(f"    - {class_name}: {confidence:.2f}")
    else:
        print("  ℹ No objects detected")
    
    print(f"  ✓ Saved result to: {output_path}")

def main():
    """Main function to run object detection."""
    print("=" * 60)
    print("🎯 YOLOv5 Object Detection Project")
    print("=" * 60)
    
    # Step 1: Create directories
    create_directories()
    
    # Step 2: Download sample images
    download_sample_images()
    
    # Step 3: Load YOLOv5 model
    model = load_model()
    
    # Step 4: Process all images in sample_images folder
    sample_images_dir = 'sample_images'
    image_files = [f for f in os.listdir(sample_images_dir) 
                   if f.endswith(('.jpg', '.jpeg', '.png'))]
    
    if not image_files:
        print("\n⚠️  No images found in sample_images folder!")
        return
    
    print(f"\n📊 Found {len(image_files)} image(s) to process")
    print("=" * 60)
    
    # Process each image
    for image_file in image_files:
        image_path = os.path.join(sample_images_dir, image_file)
        
        # Detect objects
        results = detect_objects(model, image_path)
        
        # Save results
        save_results(results, image_path)
    
    print("\n" + "=" * 60)
    print("✅ Detection complete! Check the 'output' folder for results.")
    print("=" * 60)

if __name__ == "__main__":
    main()
