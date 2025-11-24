"""
Quick script to download sample images for testing.
Run this if you want to manually download images before running detection.
"""

import urllib.request
import os

def download_samples():
    """Download sample images for object detection."""
    os.makedirs('sample_images', exist_ok=True)
    
    # Sample images from free sources
    sample_images = {
        'street.jpg': 'https://images.pexels.com/photos/2199293/pexels-photo-2199293.jpeg?auto=compress&cs=tinysrgb&w=640',
        'people.jpg': 'https://images.pexels.com/photos/1367269/pexels-photo-1367269.jpeg?auto=compress&cs=tinysrgb&w=640',
        'traffic.jpg': 'https://images.pexels.com/photos/210182/pexels-photo-210182.jpeg?auto=compress&cs=tinysrgb&w=640',
    }
    
    print("Downloading sample images...")
    for filename, url in sample_images.items():
        filepath = os.path.join('sample_images', filename)
        if not os.path.exists(filepath):
            try:
                print(f"Downloading {filename}...")
                urllib.request.urlretrieve(url, filepath)
                print(f"✓ {filename} downloaded")
            except Exception as e:
                print(f"✗ Failed to download {filename}: {e}")
        else:
            print(f"✓ {filename} already exists")
    
    print("\nDone! Sample images are ready in 'sample_images/' folder")

if __name__ == "__main__":
    download_samples()
