import cv2
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

class HandDetector:
    def __init__(self, max_hands=2):
        options = vision.HandLandmarkerOptions(
            base_options=BaseOptions(
                model_asset_path="hand_landmarker.task"
            ),
            running_mode=vision.RunningMode.VIDEO,
            num_hands=max_hands
        )

        self.detector = vision.HandLandmarker.create_from_options(options)

    def find_hands(self, frame, timestamp):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(
            image_format=mp.ImageFormat.SRGB,
            data=rgb
        )
        result = self.detector.detect_for_video(mp_image, timestamp)
        return frame, result
