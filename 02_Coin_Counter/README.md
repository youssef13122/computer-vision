# Automatic Coin Counter

Detects and counts metallic coins in a flat-lay image using classical computer vision techniques (Gaussian blurring and Hough Circle Transform).

![Detected Coins Result](coins_detected.jpg)

## Result
Successfully detected and labeled 43 coins in `coins (2).jpg` and generated `coins_detected.jpg`.

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/02_Coin_Counter
pip install -r requirements.txt

## What I learned
Tuning HoughCircles parameters (param1, param2, minDist, minRadius, maxRadius) is critical for avoiding false positives and catching every coin reliably. Preprocessing with Gaussian blur stabilizes gradient-based circle detection.

## Built with
Python • OpenCV • NumPy • Matplotlib
