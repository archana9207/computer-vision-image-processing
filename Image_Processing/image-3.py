import cv2
import numpy as np

def resize_image(file_path, new_width, new_height):
    """Loads an image and resizes it to fixed dimensions."""

    print("--- 3. Resizing Image ---")

    image = cv2.imread(file_path)

    if image is None:
        print("Error: Could not load image.")
        return

    # New size (Width, Height)
    new_size = (new_width, new_height)

    # Resize (INTER_LINEAR is good for scaling)
    resized_image = cv2.resize(image, new_size, interpolation=cv2.INTER_LINEAR)

    print(f"Image resized to: {new_width}x{new_height}")

    cv2.imshow("Original Image", image)
    cv2.imshow(f"Resized Image ({new_width}x{new_height})", resized_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    resize_image(r"C:\Users\pmach\Downloads\images.jpg", 300, 200)
