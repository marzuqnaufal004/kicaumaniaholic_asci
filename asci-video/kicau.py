import cv2
import time
import sys
import os

VIDEO_PATH = "kicau.mp4"

ASCII_CHARS = " .:-=+*#%@"

def clear():
    os.system("cls")

def type_text(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def intro():
    clear()

    type_text("Initializing system...", 0.04)
    time.sleep(0.5)

    type_text("Accessing database...", 0.04)
    time.sleep(0.5)

    type_text("Decrypting files...", 0.04)
    time.sleep(0.5)

    type_text("Access granted ✔", 0.05)
    time.sleep(1)

    print("\nLaunching KICAUMANIA MODE...\n")
    time.sleep(1)

def frame_to_ascii(frame, width=120):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    h, w = gray.shape
    new_height = int((h / w) * width * 0.55)

    resized = cv2.resize(gray, (width, new_height))

    ascii_str = ""
    for row in resized:
        for pixel in row:
            index = int(pixel / 255 * (len(ASCII_CHARS) - 1))
            ascii_str += ASCII_CHARS[index]
        ascii_str += "\n"

    return ascii_str

intro()

cap = cv2.VideoCapture(VIDEO_PATH)

print("\033[2J")  # clear sekali

while True:
    ret, frame = cap.read()
    if not ret:
        break

    ascii_frame = frame_to_ascii(frame)

    print("\033[H" + ascii_frame, end="")

    time.sleep(0.05)

cap.release()