# Automatic Document & ID Scanner

Turns a tilted photo of a document or ID card taken at an angle into a flat, rectified, shadow-free scan using classical computer vision techniques (Canny edges, contour detection, homography warping, and adaptive thresholding).

![Scanned Result](scanned_doc.jpg)

## Result
Successfully detected all 4 document corners automatically, rectified perspective distortion, and generated a clean binary scanned output (`scanned_doc.jpg`) from `documment.jpg`.

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/01_Document_Scanner
pip install -r requirements.txt

## What I learned
Working on this pipeline showed how sensitive Canny edge detection and contour approximation are to background contrast and lighting. Implementing the 4-point perspective transform (homography) made the geometry behind rectification click in practice.

## Built with
Python • OpenCV • NumPy • Matplotlib
