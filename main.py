import cv2
import time
import pyautogui

from hand_detector import HandDetector
from mouse_controller import move_mouse, click, drag, scroll
from utils import Smoother, distance

pyautogui.FAILSAFE = False

cap = cv2.VideoCapture(0)
detector = HandDetector(max_hands=2)

cam_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
cam_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

smooth_x = Smoother()
smooth_y = Smoother()

dragging = False

print("Camera started... Press Q to quit")

MODE_MOUSE = "MOVE"

while True:
    ret, frame = cap.read()
    if not ret:
        break

    timestamp = int(time.time() * 1000)
    frame, result = detector.find_hands(frame, timestamp)
    
    if result and result.hand_landmarks:
        for hand in result.hand_landmarks:

            index_tip = hand[8]
            thumb_tip = hand[4]
            middle_tip = hand[12]

            ix, iy = int(index_tip.x * cam_w), int(index_tip.y * cam_h)
            tx, ty = int(thumb_tip.x * cam_w), int(thumb_tip.y * cam_h)

            sx = smooth_x.smooth(ix)
            sy = smooth_y.smooth(iy)

            move_mouse(sx, sy, cam_w, cam_h)

            # CLICK
            if distance((ix, iy), (tx, ty)) < 30:
                click()

            cv2.circle(frame, (sx, sy), 8, (0, 0, 255), -1)

    cv2.imshow("AI Virtual Mouse", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
