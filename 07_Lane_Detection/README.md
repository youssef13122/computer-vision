# Lane Detection using Hough Line Transform

Detects highway/road lane markings from a vehicle perspective using Gaussian filtering, Canny edge detection, Region of Interest (ROI) masking, and the Probabilistic Hough Line Transform.

![Detected Lanes Result](lanes_detected.jpg)

## Result
Successfully detected **218 lane segments** along the road curve in `road.jpg` and saved the annotated visualization to `lanes_detected.jpg`.

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/07_Lane_Detection
pip install -r requirements.txt

## What I learned
Applying a Region of Interest (ROI) polygon isolates the road surface and eliminates distracting tree, sky, and horizon edge detections. Using `reshape(-1)` when unpacking `HoughLinesP` output ensures compatibility across different OpenCV versions.

## Built with
Python • OpenCV • NumPy • Matplotlib
