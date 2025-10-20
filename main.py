import pyautogui as pag
import os as operating
import time as chrono
from pynput import keyboard as kb

scr_w, scr_h = pag.size()
mid_x = (scr_w - 640) // 2
mid_y = (scr_h - 640) // 2
capture_area = (mid_x, mid_y, 640, 640)

out_dir = operating.path.join(operating.path.expanduser('~'), 'Desktop', 'SS')
if not operating.path.exists(out_dir):
    operating.makedirs(out_dir)

_terminate = False

def _key_event(k):
    global _terminate
    try:
        if k == kb.Key.tab:
            print("Tab key pressed. Exiting...")
            _terminate = True
            return False
    except AttributeError:
        pass

key_listener = kb.Listener(on_press=_key_event)
key_listener.start()

while not _terminate:
    stamp = chrono.strftime("%Y%m%d%H%M%S")
    out_file = operating.path.join(out_dir, f"SS_{stamp}.png")
    img = pag.screenshot(region=capture_area)
    img.save(out_file)
    chrono.sleep(2)

key_listener.join()
