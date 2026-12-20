# Color-Based Image Segmentation using K-Means Clustering

Segments foreground elements (colorful hot air balloons) from background regions (sky, valley, vegetation, and river) using unsupervised K-Means clustering in RGB color space.

![Segmentation Result](segmented_balloons.jpg)

## Result
Successfully clustered `balloons.jpg` into **5 color segments (K=5)** and saved the segmented image (`segmented_balloons.jpg`) along with the color-coded label map (`segmentation_map.jpg`).

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/10_Image_Segmentation
pip install -r requirements.txt

## What I learned
K-Means clustering groups pixels into K representative cluster centers based on Euclidean distance in color space, offering an effective way to quantize colors and separate visually distinct regions.

## Built with
Python • OpenCV • NumPy • Matplotlib
