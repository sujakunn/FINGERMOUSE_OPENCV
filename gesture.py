import pyautogui

class GestureController:
    # CLICK (jepit ibu jari + telunjuk)
    if distance((ix, iy), (tx, ty)) < 25:
        click()

    # DRAG (kepal: semua jari turun)
    if index_tip.y > hand[6].y and middle_tip.y > hand[10].y:
        if not dragging:
            drag(True)
            dragging = True
    else:
        if dragging:
            drag(False)
            dragging = False

