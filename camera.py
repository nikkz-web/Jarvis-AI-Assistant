import cv2
import os
import datetime

def open_camera():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        cv2.imshow("Jarvis Camera", frame)

        if cv2.waitKey(1) == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

    return "Camera closed."


def take_photo():
    cap = cv2.VideoCapture(0)

    ret, frame = cap.read()

    if ret:
        if not os.path.exists("photos"):
            os.makedirs("photos")

        filename = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

        path = f"photos/{filename}.jpg"

        cv2.imwrite(path, frame)

        cap.release()

        return f"Photo saved at {path}"

    cap.release()

    return "Failed to capture photo."