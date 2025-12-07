import cv2
import numpy as np
from cryptography.fernet import Fernet

# Generate encryption key
def generate_key():
    return Fernet.generate_key()

# Encrypt a message using Fernet
def encrypt_message(message, key):
    fernet = Fernet(key)
    return fernet.encrypt(message.encode())

# Decrypt a message using Fernet
def decrypt_message(encrypted_message, key):
    fernet = Fernet(key)
    return fernet.decrypt(encrypted_message).decode()

# Hide encrypted message inside an image
def hide_message_in_image(image_path, secret_message, key):
    # Encrypt message
    encrypted_message = encrypt_message(secret_message, key)
    binary_secret = ''.join(format(byte, '08b') for byte in encrypted_message)
    message_length = len(binary_secret)

    # Load image
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError("Image file not found or invalid image format.")

    flat_img = img.flatten()

    # Ensure image has enough pixels
    if message_length > len(flat_img):
        raise ValueError("Message is too long for the selected image!")

    # Embed message bits safely
    for i in range(message_length):
        flat_img[i] = (flat_img[i] & 254) | int(binary_secret[i])  # Safe masking

    # Reshape image back
    stego_img = flat_img.reshape(img.shape)
    return stego_img

# Reveal and decrypt message from stego image
def reveal_message_from_image(image_path, key, message_length=4096):
    fernet = Fernet(key)
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError("Image file not found or invalid image format.")

    flat_img = img.flatten()

    # Extract bits
    bits = [str(flat_img[i] & 1) for i in range(message_length)]
    binary_data = ''.join(bits)
    all_bytes = [binary_data[i:i + 8] for i in range(0, len(binary_data), 8)]
    decoded_bytes = bytes(int(b, 2) for b in all_bytes)

    try:
        decrypted_message = fernet.decrypt(decoded_bytes).decode()
    except Exception:
        decrypted_message = "Decryption failed. Possibly wrong key or corrupted image."

    return decrypted_message
