import cv2
import numpy as np

def load_and_display_image(file_path):
    """Loads an image, prints its dimensions, and displays it."""

    print("--- 1. Loading and Displaying ---")

    # Load the image
    image = cv2.imread(file_path)

    # Check if image loaded
    if image is None:
        print(f"Error: Could not load image from '{file_path}'. Check file path.")
        return

    # Get dimensions (Height, Width, Channels)
    height, width, channels = image.shape
    print("Image successfully loaded.")
    print(f"Dimensions (H, W, C): {height}, {width}, {channels}")

    # Show image
    cv2.imshow("Original Image", image)

    # Wait for key press
    cv2.waitKey(0)

    # Close windows
    cv2.destroyAllWindows()

if __name__ == "__main__":
    load_and_display_image(r"C:\Users\pmach\Downloads\images.jpg")  
