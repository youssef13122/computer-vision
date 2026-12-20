# Face & Eye Detection (Haar Cascades)

Detects human faces and eyes in a photograph using OpenCV's pre-trained Haar Cascade classifiers with nested Region of Interest (ROI) detection.

![Detected Faces Result](faces_detected.jpg)

## Result
Successfully detected all 3 faces and their eyes in `faces.jpg` and generated the annotated output (`faces_detected.jpg`).

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/03_Face_Detection
pip install -r requirements.txt

## What I learned
Restricting eye detection to the detected face bounding box (ROI) significantly improves speed and reduces false positives. Ensuring the full `opencv-python` build is active is also essential for accessing `CascadeClassifier`.

## Built with
Python • OpenCV • Matplotlib
