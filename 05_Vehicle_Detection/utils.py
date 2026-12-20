import cv2
import os
import urllib.request

def load_vehicle_cascade(cascade_file="haarcascade_car.xml"):
    if not os.path.exists(cascade_file):
        url = "https://raw.githubusercontent.com/andrewssobral/vehicle_detection_haarcascades/master/cars.xml"
        urllib.request.urlretrieve(url, cascade_file)
    return cv2.CascadeClassifier(cascade_file)

def detect_vehicles(image, car_cascade, scale_factor=1.15, min_neighbors=3, min_size=(30, 30)):
    output = image.copy()
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    cars = car_cascade.detectMultiScale(gray, scaleFactor=scale_factor, minNeighbors=min_neighbors, minSize=min_size)

    for (x, y, w, h) in cars:
        cv2.rectangle(output, (x, y), (x + w, y + h), (0, 255, 0), 3)
        cv2.putText(output, "Car", (x, y - 8),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.putText(output, f"Vehicles Detected: {len(cars)}", (30, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 0), 4)
    return output, len(cars)
