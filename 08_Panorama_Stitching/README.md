# Image Stitching & Panorama Creation

Stitches overlapping landscape photographs into a seamless panoramic image using feature detection, matching, homography estimation, and warping via OpenCV's Stitcher API.

![Stitched Panorama Result](panorama_result.jpg)

## Result
Successfully registered and stitched `left_crop.jpg` and `right_crop.jpg` into a seamless wide-angle panorama (`panorama_result.jpg`, **1151×863 px**).

## How to run
git clone https://github.com/youssef13122/computer-vision.git
cd computer-vision/08_Panorama_Stitching
pip install -r requirements.txt

## What I learned
Stitching requires sufficient overlapping regions with distinct keypoints so OpenCV's Stitcher can compute a reliable homography matrix and blend the warped frames without visible seams.

## Built with
Python • OpenCV • Matplotlib
