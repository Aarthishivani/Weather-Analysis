import cv2
import numpy as np
def detect_weather(frame):
    sky_region = frame[0:int(frame.shape[0] / 2), :]
    hsv = cv2.cvtColor(sky_region, cv2.COLOR_BGR2HSV)
    lower_blue = np.array([90, 50, 70])
    upper_blue = np.array([130, 255, 255])
    blue_mask = cv2.inRange(hsv, lower_blue, upper_blue)
    lower_gray = np.array([0, 0, 80])
    upper_gray = np.array([180, 50, 200])
    gray_mask = cv2.inRange(hsv, lower_gray, upper_gray)
    total_pixels = sky_region.shape[0] * sky_region.shape[1]
    blue_ratio = np.sum(blue_mask) / 255 / total_pixels
    gray_ratio = np.sum(gray_mask) / 255 / total_pixels
    print(f"Blue Ratio: {blue_ratio:.2f}, Gray Ratio: {gray_ratio:.2f}")
    if blue_ratio > 0.3:
        return "Sunny"
    elif gray_ratio > 0.3:
        return "Cloudy"
    elif gray_ratio < 0.1 and blue_ratio < 0.1:
        return "Rainy or Dark"
    else:
        return "Uncertain"
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    weather = detect_weather(frame)
    overlay = frame.copy()
    cv2.rectangle(overlay, (5, 5), (350, 50), (0, 0, 0), -1)
    alpha = 0.5
    cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)
    cv2.putText(frame, f"Weather: {weather}", (10, 35),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2, cv2.LINE_AA)
    cv2.imshow("Real-Time Weather Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()

