import cv2
import numpy as np

def detect_coins(image, dp=1.2, min_dist=45, param1=65, param2=30, min_radius=20, max_radius=90):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred = cv2.GaussianBlur(gray, (11, 11), 2)
    circles = cv2.HoughCircles(
        blurred,
        cv2.HOUGH_GRADIENT,
        dp=dp,
        minDist=min_dist,
        param1=param1,
        param2=param2,
        minRadius=min_radius,
        maxRadius=max_radius
    )
    if circles is not None:
        return np.uint16(np.around(circles))[0, :]
    return []

def draw_coins(image, circles):
    output = image.copy()
    for i, (x, y, r) in enumerate(circles, start=1):
        cv2.circle(output, (x, y), r, (0, 255, 0), 3)
        cv2.circle(output, (x, y), 3, (0, 0, 255), -1)
        cv2.putText(output, str(i), (x - 12, y + 6),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 0, 0), 2)
    cv2.putText(output, f"Total Coins Detected: {len(circles)}", (30, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 255, 0), 3)
    return output
