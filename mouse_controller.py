import pyautogui
import time

pyautogui.FAILSAFE = False

screen_w, screen_h = pyautogui.size()

last_click_time = 0
CLICK_DELAY = 0.4  # detik

def move_mouse(x, y, cam_w, cam_h):
    screen_x = int((x / cam_w) * screen_w)
    screen_y = int((y / cam_h) * screen_h)

    pyautogui.moveTo(screen_x, screen_y, duration=0.01)

def click():
    global last_click_time
    now = time.time()

    if now - last_click_time > CLICK_DELAY:
        pyautogui.click()
        last_click_time = now

def drag(start=True):
    if start:
        pyautogui.mouseDown()
    else:
        pyautogui.mouseUp()

def scroll(amount):
    pyautogui.scroll(amount)
