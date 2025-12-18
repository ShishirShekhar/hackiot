import cv2
from ultralytics import YOLO
import cvzone
import math
import urllib.request


class VideoCapture(object):
    def __init__(self, capture):
        self.cap = cv2.VideoCapture(capture)
        self.cap.set(3, 720)
        self.cap.set(4, 720)

    def __del__(self):
        self.cap.release()

    def run(self, img):
        model = YOLO("./models/best.pt")

        while True:
            results = model(img, stream=True)

            for r in results:
                boxes = r.boxes
                for box in boxes:
                    x1, y1, x2, y2 = box.xyxy[0]
                    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)

                    w, h = x2 - x1, y2 - y1
                    cvzone.cornerRect(img, (x1, y1, w, h))

                    conf = math.ceil((box.conf[0] * 100)) / 100

                    # if conf > 0.7:
                    #     data = urllib.request.urlopen(
                    #         f"https://api.thingspeak.com/update?api_key=NFJLNYIWBM4MOW5K&field1={conf}"
                    #     )
                    cvzone.putTextRect(img, f"{conf}", (max(0, x1), max(35, y1)))

            return img

    def get_frame(self):
        _, img = self.cap.read()
        img = self.run(img)

        _, jpeg = cv2.imencode(".jpg", img)
        return jpeg.tobytes()
