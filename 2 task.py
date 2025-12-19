from PIL import Image
import os

GALLERY_PATH = r"C:\Users\priya\Pictures"

def encrypt_decrypt_image(input_path, output_name, key):
    img = Image.open(input_path)

    # convert image if needed
    if img.mode not in ("RGB", "RGBA"):
        img = img.convert("RGB")

    pixels = img.load()
    width, height = img.size

    for x in range(width):
        for y in range(height):
            pixel = pixels[x, y]

            if img.mode == "RGB":
                r, g, b = pixel
                pixels[x, y] = (
                    (r + key) % 256,
                    (g + key) % 256,
                    (b + key) % 256
                )

            elif img.mode == "RGBA":
                r, g, b, a = pixel
                pixels[x, y] = (
                    (r + key) % 256,
                    (g + key) % 256,
                    (b + key) % 256,
                    a  # keep transparency unchanged
                )

    output_path = os.path.join(GALLERY_PATH, output_name)
    img.save(output_path)
    print(f"Saved in Gallery 📸 → {output_path}")


print("1. Encrypt Image")
print("2. Decrypt Image")

choice = int(input("Enter your choice (1 or 2): "))
input_image = input("Enter FULL image path: ")
output_image = input("Enter output image name: ")
key = int(input("Enter secret key (number): "))

if choice == 1:
    encrypt_decrypt_image(input_image, output_image, key)
    print("Image Encrypted 🔐")

elif choice == 2:
    encrypt_decrypt_image(input_image, output_image, -key)
    print("Image Decrypted 🔓")

else:
    print("Invalid choice")
