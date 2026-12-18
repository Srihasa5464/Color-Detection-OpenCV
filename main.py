
import cv2
import numpy as np
import os

# Load Image
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
image_path = os.path.join(BASE_DIR, "images", "sample.jpeg")

img = cv2.imread(image_path)

if img is None:
    print("Error: Image not found!")
    exit()

print("Image loaded successfully!")

# Resize Image
height, width = img.shape[:2]

max_width = 900
max_height = 600

scale = min(max_width / width, max_height / height, 1)

if scale < 1:
    img = cv2.resize(img, (int(width * scale), int(height * scale)))

# Convert to HSV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

selected_color = None
selected_hsv = None
color_name = "Click on a color"


# Color Name Function




def get_color_name(h, s, v):

    # Black
    if v < 45:
        return "Black"

    # White and Gray
    if s < 30:
        if v > 200:
            return "White"
        return "Gray"

    # Red
    if h < 8 or h >= 170:
        return "Red"

    # Orange
    elif h < 20:
        return "Orange"

    # Yellow
    elif h < 35:
        return "Yellow"

    # Green
    elif h < 85:
        return "Green"

    # Cyan
    elif h < 95:
        return "Cyan"

    # Blue - extended range
    elif h <= 130:
        return "Blue"

    # Purple
    elif h <= 137:
        return "Purple"

    # Violet
    elif h <= 155:
        return "Violet"

    # Pink
    else:
        return "Pink"




# Mouse Click Function
def detect_color(event, x, y, flags, param):

    global selected_color, selected_hsv, color_name

    if event == cv2.EVENT_LBUTTONDOWN:

        selected_color = img[y, x].copy()

        pixel = np.uint8([[selected_color]])

        selected_hsv = cv2.cvtColor(
            pixel, cv2.COLOR_BGR2HSV
        )[0][0]

        h, s, v = map(int, selected_hsv)

        color_name = get_color_name(h, s, v)

        b, g, r = map(int, selected_color)

        print("\nColor Name:", color_name)
        print("RGB:", (r, g, b))
        print("HEX: #{:02X}{:02X}{:02X}".format(r, g, b))


def nothing(x):
    pass


# Create Windows
cv2.namedWindow("Color Detection", cv2.WINDOW_NORMAL)
cv2.namedWindow("Detected Colors", cv2.WINDOW_NORMAL)
cv2.namedWindow("Mask", cv2.WINDOW_NORMAL)

cv2.createTrackbar(
    "Hue Tolerance",
    "Color Detection",
    10,
    30,
    nothing
)

cv2.setMouseCallback("Color Detection", detect_color)


# Main Loop
while True:

    output = img.copy()

    if selected_color is not None:

        h, s, v = map(int, selected_hsv)

        tolerance = cv2.getTrackbarPos(
            "Hue Tolerance", "Color Detection"
        )

        lower = np.array([
    max(0, h - tolerance),
    max(0, s - 40),
    max(0, v - 40)
])

        upper = np.array([
    min(179, h + tolerance),
    min(255, s + 40),
    min(255, v + 40)
        ])

        mask = cv2.inRange(hsv, lower, upper)

        result = cv2.bitwise_and(img, img, mask=mask)

        b, g, r = map(int, selected_color)

        hex_color = "#{:02X}{:02X}{:02X}".format(r, g, b)

        cv2.putText(
            output, "Color: " + color_name,
            (20, 35), cv2.FONT_HERSHEY_SIMPLEX,
            0.8, (255, 255, 255), 2
        )

        cv2.putText(
            output, f"RGB: ({r}, {g}, {b})",
            (20, 70), cv2.FONT_HERSHEY_SIMPLEX,
            0.65, (255, 255, 255), 2
        )

        cv2.putText(
            output, "HEX: " + hex_color,
            (20, 105), cv2.FONT_HERSHEY_SIMPLEX,
            0.65, (255, 255, 255), 2
        )

        cv2.rectangle(
            output, (20, 125), (100, 175),
            (b, g, r), -1
        )

        cv2.imshow("Detected Colors", result)
        cv2.imshow("Mask", mask)

    else:

        cv2.putText(
            output, "Click on any color in the image",
            (20, 35), cv2.FONT_HERSHEY_SIMPLEX,
            0.7, (255, 255, 255), 2
        )

    cv2.imshow("Color Detection", output)

    if cv2.waitKey(20) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
