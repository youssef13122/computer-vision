# Harris Corner Detection

Detects significant corners and keypoints in architectural structures using the classical Harris Corner Detection algorithm in OpenCV.

![Detected Corners Result](corners_detected.jpg)

## Result
Successfully detected corner features across the building facade in `building.jpg` and saved the output to `corners_detected.jpg`.

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/06_Corner_Detection
pip install -r requirements.txt

## What I learned
Harris corner detection identifies regions with significant intensity changes in all directions by analyzing eigenvalues of the local gradient structure matrix (second-moment matrix). Tuning `k` (0.04-0.06) and the response threshold ratio ensures stable corner localization along window frames, masonry, and architectural edges without capturing continuous edge contours.

## Built with
Python • OpenCV • NumPy • Matplotlib
