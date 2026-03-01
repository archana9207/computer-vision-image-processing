import cv2
import numpy as np

def crop_image(file_path):
    """Loads an image and crops out the top-left quadrant."""

    print("--- 5. Cropping Image ---")

    image = cv2.imread(file_path)

    if image is None:
        print("Error loading image.")
        return

    height, width, channels = image.shape
    print(f"Original Dimensions: {width}x{height}")

    # Crop region (top-left quarter)
    crop_start_y = 0
    crop_end_y = height // 2
    crop_start_x = 0
    crop_end_x = width // 2

    # NumPy slicing → image[rows, cols]
    cropped_image = image[crop_start_y:crop_end_y, crop_start_x:crop_end_x]

    print(f"Cropped region dimensions: {crop_end_x}x{crop_end_y}")

    cv2.imshow("Original Image", image)
    cv2.imshow("Cropped Image (Top-Left Quarter)", cropped_image)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


if __name__ == "__main__":
    crop_image(r"C:\Users\pmach\Downloads\images.jpg") 
