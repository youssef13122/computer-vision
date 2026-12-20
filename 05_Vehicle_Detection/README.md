# Vehicle Detection (Haar Cascades)

Detects and counts vehicles in a highway scene using OpenCV and a pre-trained Haar Cascade classifier (`haarcascade_car.xml`).

![Detected Vehicles Result](cars_detected.jpg)

## Result
Successfully detected and annotated **17 vehicles** in `cars.jpg` and generated `cars_detected.jpg`.

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/05_Vehicle_Detection
pip install -r requirements.txt

## What I learned
Tuning `scaleFactor`, `minNeighbors`, and `minSize` in `detectMultiScale` is critical for balancing detection accuracy against false positives on distant highway cars. Using the full `opencv-python` build is also necessary for `CascadeClassifier` support.

## Built with
Python • OpenCV • Matplotlib
