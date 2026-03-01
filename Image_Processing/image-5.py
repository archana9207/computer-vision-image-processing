import cv2
import numpy as np

def apply_grayscale_filter(file_path):
    """Loads a color image and converts it to grayscale."""

    print("--- 6. Applying Grayscale Filter ---")

    image = cv2.imread(file_path)

    if image is None:
        print("Error loading image.")
        return

    h, w, c = image.shape
    print(f"Original Shape: {w}x{h}, Channels: {c}")

    # Convert BGR → Grayscale
    grayscale_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    h_gray, w_gray = grayscale_image.shape
    print(f"Grayscale Shape: {w_gray}x{h_gray}, Channels: 1")

    cv2.imshow("1. Original Color Image", image)
    cv2.imshow("2. Grayscale Image", grayscale_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    apply_grayscale_filter(r"C:\Users\pmach\Downloads\images.jpg")
