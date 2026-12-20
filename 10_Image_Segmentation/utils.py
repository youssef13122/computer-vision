import cv2
import numpy as np

def segment_image(image, k=5):
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    pixel_values = np.float32(image_rgb.reshape((-1, 3)))

    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 100, 0.2)
    _, labels, centers = cv2.kmeans(pixel_values, k, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS)

    centers = np.uint8(centers)
    segmented_image = centers[labels.flatten()].reshape(image_rgb.shape)

    label_colors = np.array([
        [255, 0, 0], [0, 255, 0], [0, 0, 255], [255, 255, 0], [255, 0, 255]
    ], dtype=np.uint8)
    segmentation_map = label_colors[labels.flatten() % len(label_colors)].reshape(image_rgb.shape)

    return (
        cv2.cvtColor(segmented_image, cv2.COLOR_RGB2BGR),
        cv2.cvtColor(segmentation_map, cv2.COLOR_RGB2BGR),
    )
