# Automatic Document & ID Scanner

Turns a tilted photo of a document or ID card taken at an angle into a flat, rectified, shadow-free scan using classical computer vision techniques (Canny edges, contour detection, homography warping, and adaptive thresholding).

![Scanned Result](scanned_doc.jpg)

## Result
Successfully detected all 4 document corners automatically, rectified perspective distortion, and generated a clean binary scanned output (`scanned_doc.jpg`) from `documment.jpg`.

## How to run
```bash
git clone [https://github.com/youssef13122/computer-vision.git](https://github.com/youssef13122/computer-vision.git)
cd computer-vision/01_Document_Scanner
pip install -r requirements.txt
# Open document_scanner.ipynb in Google Colab, upload documment.jpg, and run all cells.
