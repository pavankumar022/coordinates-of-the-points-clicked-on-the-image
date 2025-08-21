import cv2

# Define custom colors (BGR format for OpenCV)
DARK_BROWN = (42, 42, 165)   # (B, G, R)
RED = (0, 0, 255)
BLACKISH_WHITE = (220, 220, 220)  
YELLOW = (0, 255, 255)

# Store original image for reset
original_img = None
img = None

def click_event(event, x, y, flags, params):
    global img, original_img
    
    if event == cv2.EVENT_LBUTTONDOWN:
        # Left click → show coordinates
        print(f"Coordinates: {x}, {y}")
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(img, f"{x},{y}", (x, y), font, 0.7, DARK_BROWN, 2)
        cv2.circle(img, (x, y), 5, RED, -1)  # Draw circle
        cv2.imshow('image', img)

    elif event == cv2.EVENT_RBUTTONDOWN:
        # Right click → show RGB values
        b, g, r = img[y, x]
        print(f"Color at ({x},{y}): R={r}, G={g}, B={b}")
        font = cv2.FONT_HERSHEY_SIMPLEX
        cv2.putText(img, f"{r},{g},{b}", (x, y), font, 0.7, YELLOW, 2)
        cv2.circle(img, (x, y), 5, BLACKISH_WHITE, -1)  # Draw circle
        cv2.imshow('image', img)

    elif event == cv2.EVENT_MBUTTONDOWN:
        # Middle click → reset to original
        img = original_img.copy()
        print("Image reset!")
        cv2.imshow('image', img)


if __name__ == "__main__":
    # Load image
    img_path = 'volleyball.jpg'
    img = cv2.imread(img_path, 1)

    if img is None:
        print(f"Error: Could not load image '{img_path}'")
        exit()

    # Keep a copy for reset
    original_img = img.copy()

    cv2.imshow('image', img)
    cv2.setMouseCallback('image', click_event)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
