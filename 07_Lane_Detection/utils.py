import cv2
import numpy as np

def detect_lanes(image, low_thresh=50, high_thresh=150):
    output = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blurred, low_thresh, high_thresh)
    
    height, width = edges.shape
    mask = np.zeros_like(edges)
    polygon = np.array([[
        (int(width * 0.05), height),
        (int(width * 0.40), int(height * 0.45)),
        (int(width * 0.60), int(height * 0.45)),
        (width, height)
    ]], np.int32)
    cv2.fillPoly(mask, polygon, 255)
    cropped_edges = cv2.bitwise_and(edges, mask)
    
    lines = cv2.HoughLinesP(cropped_edges, rho=1, theta=np.pi/180, threshold=40,
                            minLineLength=40, maxLineGap=60)
    
    line_count = 0
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line.reshape(-1)
            cv2.line(output, (x1, y1), (x2, y2), (0, 255, 0), 4)
            line_count += 1
                
    cv2.putText(output, f"Lane Lines: {line_count}", (30, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.3, (0, 255, 0), 3)
    return output, line_count
