import cv2
import numpy as np

def detect_harris_corners(image, block_size=2, ksize=3, k=0.04, threshold_ratio=0.01):
    output = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = np.float32(gray)
    
    dst = cv2.cornerHarris(gray, blockSize=block_size, ksize=ksize, k=k)
    dst = cv2.dilate(dst, None)
    
    threshold = threshold_ratio * dst.max()
    output[dst > threshold] = [0, 0, 255]
    corner_count = np.sum(dst > threshold)
    
    return output, corner_count
