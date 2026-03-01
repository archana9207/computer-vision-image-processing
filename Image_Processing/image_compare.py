import cv2
import matplotlib.pyplot as plt

def compare_color_to_grayscale(image_path):
    """
    Loads a color image, converts it to grayscale, and displays both side-by-side.
    """
    # Read the image
    bgr_image = cv2.imread(image_path)

    if bgr_image is None:
        print(f"Error: Could not read image from {image_path}")
        return

    # Convert BGR to RGB
    rgb_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2RGB)

    # Convert to grayscale
    gray_image = cv2.cvtColor(bgr_image, cv2.COLOR_BGR2GRAY)

    # Display images
    fig, axes = plt.subplots(1, 2, figsize=(10, 5))

    axes[0].imshow(rgb_image)
    axes[0].set_title("Original Color Image")
    axes[0].axis("off")

    axes[1].imshow(gray_image, cmap="gray")
    axes[1].set_title("Grayscale Image")
    axes[1].axis("off")

    plt.tight_layout()
    plt.show()


# ✅ Correct way to pass Windows path
compare_color_to_grayscale(
    r"C:\Users\pmach\Downloads\images.jpg"
)
