# YOLOv5 Object Detection Project

A simple object detection project using YOLOv5 for detecting objects in images. This project demonstrates real-time object detection using a pre-trained YOLOv5 model.

## 🎯 Features

- **Pre-trained YOLOv5 Model**: Uses YOLOv5 small model for fast inference
- **Automatic Sample Download**: Downloads sample images automatically
- **Object Detection**: Detects 80 different object classes (people, vehicles, animals, etc.)
- **Visual Output**: Saves annotated images with bounding boxes and labels
- **Comparison Viewer**: Creates before/after comparison images

## 📋 Requirements

- Python 3.10+
- Virtual environment (already created)
- Dependencies listed in `requirements.txt`

## 🚀 Quick Start

### 1. The virtual environment is already set up!

### 2. Install dependencies (already done):
```bash
source .venv/bin/activate  # Activate virtual environment
pip install -r requirements.txt
```

### 3. Run object detection:
```bash
python detect_objects.py
```

### 4. View comparison results:
```bash
python view_results.py
```

## 📁 Project Structure

```
yolo_project/
├── .venv/                      # Virtual environment
├── detect_objects.py          # Main detection script
├── view_results.py            # Visualization script
├── download_samples.py        # Sample image downloader
├── sample_images/             # Input images
│   ├── bus.jpg               # Sample: bus with people
│   └── zidane.jpg            # Sample: soccer players
├── output/                    # Detection results
│   ├── detected_bus.jpg      # Annotated bus image
│   ├── detected_zidane.jpg   # Annotated soccer image
│   ├── comparison_bus.jpg    # Before/after comparison
│   └── comparison_zidane.jpg # Before/after comparison
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## 🔍 How It Works

1. **Model Loading**: The script loads the pre-trained YOLOv5su model
2. **Image Processing**: Processes each image in the `sample_images/` folder
3. **Object Detection**: Identifies objects and their locations
4. **Result Saving**: Saves annotated images with bounding boxes to `output/`
5. **Confidence Scores**: Displays confidence scores for each detection

## 📊 Detection Results

The script detects objects from 80 classes including:
- **People**: person
- **Vehicles**: car, bus, truck, bicycle, motorcycle
- **Animals**: dog, cat, bird, horse, etc.
- **Objects**: chair, bottle, laptop, phone, etc.

## 🖼️ Sample Output

After running the detection script, you'll find:
- `output/detected_*.jpg` - Images with bounding boxes and labels
- `output/comparison_*.jpg` - Side-by-side original vs detected

## 💡 Usage Examples

### Detect objects in default samples:
```bash
python detect_objects.py
```

### Add your own images:
1. Place your images in `sample_images/` folder
2. Run: `python detect_objects.py`
3. Check results in `output/` folder

### View detection results:
```bash
python view_results.py
```

## 🛠️ Technical Details

- **Model**: YOLOv5su (Ultralytics updated version)
- **Framework**: PyTorch + Ultralytics
- **Input**: JPEG/PNG images
- **Output**: Annotated images with bounding boxes
- **Classes**: 80 COCO dataset classes
- **Performance**: ~70-80ms per image on CPU

## 📝 Assignment Notes

This is a simple educational project demonstrating:
✅ YOLOv5 integration
✅ Object detection on real images
✅ Pre-trained model usage
✅ Result visualization
✅ Clean project structure

## 🎓 Learning Outcomes

- Understanding object detection with YOLO
- Working with pre-trained models
- Image processing with OpenCV
- Python project organization
- Virtual environment management

## 📄 License

This is an educational project for assignment purposes.
