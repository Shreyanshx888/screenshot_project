import time
import pyautogui # type: ignore


def screenshot():
    
    time.sleep(5)
    timestamp = time.strftime("%Y-%m-%d_%H%M%S") 
    img = pyautogui.screenshot()
    img.save(f'screenshot_{timestamp}.png')
    img.show()
screenshot()