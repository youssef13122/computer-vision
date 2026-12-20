# Color Detection & Masking (HSV Space)

Detects and isolates objects of a specific color (Red) in an image using HSV color space segmentation, morphological noise filtering, and contour bounding boxes.

![Detected Colors Result](colors_detected.jpg)

## Result
Successfully detected and segmented **26 red objects** in `colors.jpg` (including strawberries, apples, peppers, a toy car, and tomatoes) and generated the annotated output (`colors_detected.jpg`).

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/04_Color_Detection
pip install -r requirements.txt

## What I learned
HSV (Hue, Saturation, Value) is much more robust than RGB for color segmentation because it separates chromaticity from lighting/brightness. Handling red requires wrapping across the HSV boundary (0-10 and 170-180), and morphological operations (opening and dilation) effectively eliminate tiny background artifacts.

## Built with
Python • OpenCV • NumPy • Matplotlib
