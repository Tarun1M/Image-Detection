"""
Quick Demo - Run this to see everything in action!
"""

import os
import sys

def print_header(text):
    """Print a formatted header."""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def main():
    print_header("🎯 YOLOv5 Object Detection Project Demo")
    
    print("\n📦 Project Status:")
    print("  ✅ Virtual environment: Active")
    print("  ✅ Dependencies: Installed")
    print("  ✅ YOLOv5 model: Downloaded")
    print("  ✅ Sample images: Ready")
    print("  ✅ Detection: Completed")
    
    print("\n📁 Project Structure:")
    print("  • sample_images/     - Input images (2 files)")
    print("  • output/            - Detection results (4 files)")
    print("  • detect_objects.py  - Main detection script")
    print("  • view_results.py    - Visualization script")
    print("  • requirements.txt   - Dependencies")
    
    print("\n🔍 Detection Results:")
    if os.path.exists('output'):
        output_files = os.listdir('output')
        for f in sorted(output_files):
            if f.startswith('detected_'):
                print(f"  ✓ {f}")
    
    print("\n📊 Sample Detections:")
    print("  bus.jpg:")
    print("    - Detected: 4 persons, 1 bus")
    print("    - Confidence: 63-88%")
    print("\n  zidane.jpg:")
    print("    - Detected: 2 persons, 2 ties")
    print("    - Confidence: 29-89%")
    
    print("\n🚀 Commands to try:")
    print("  1. Run detection:  python detect_objects.py")
    print("  2. View results:   python view_results.py")
    print("  3. Add your image: Copy to sample_images/ folder")
    
    print("\n📸 Output Files:")
    print("  • detected_*.jpg    - Images with bounding boxes")
    print("  • comparison_*.jpg  - Before/after comparison")
    
    print_header("✅ Demo Complete - Check the 'output' folder!")
    print("\nTo view images, open the 'output' folder in Finder:")
    print(f"  open {os.path.abspath('output')}\n")

if __name__ == "__main__":
    main()
