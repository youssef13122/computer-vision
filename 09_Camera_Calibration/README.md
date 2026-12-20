# Camera Calibration & Pattern Detection

Detects sub-pixel inner corners of a checkerboard calibration target to support camera intrinsic estimation and distortion correction.

![Calibration Pattern Result](calibration_detected.jpg)

## Result
Successfully detected the checkerboard inner corners with sub-pixel precision in `checkerboard.jpg` and saved the annotated output to `calibration_detected.jpg`.

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/09_Camera_Calibration
pip install -r requirements.txt

## What I learned
Camera calibration relies on accurately extracting internal corner intersections from a planar checkerboard. Combining `findChessboardCorners` with `cornerSubPix` achieves sub-pixel localization accuracy required for estimating camera intrinsics and distortion parameters.

## Built with
Python • OpenCV • NumPy • Matplotlib
