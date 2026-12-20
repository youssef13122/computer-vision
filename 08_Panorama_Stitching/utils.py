import cv2

def stitch_images(image_list):
    stitcher = cv2.Stitcher.create()
    status, panorama = stitcher.stitch(image_list)
    if status == cv2.Stitcher_OK:
        return panorama, True
    return None, False
