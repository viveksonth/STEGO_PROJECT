import streamlit as st
import cv2
import numpy as np
from utils.stego_functions import generate_key, hide_message_in_image, reveal_message_from_image

st.title(" Image Steganography and Cryptography Tool")

menu = st.sidebar.radio("Select Option", ["Encrypt & Hide", "Decrypt & Reveal"])

if menu == "Encrypt & Hide":
    st.header(" Encrypt and Hide a Secret Message")
    uploaded_file = st.file_uploader("Upload an image", type=["png", "jpg", "jpeg"])
    secret_message = st.text_area("Enter your secret message")

    if st.button("Encrypt & Hide"):
        if uploaded_file and secret_message:
            key = generate_key()
            with open("temp_input.png", "wb") as f:
                f.write(uploaded_file.read())

            # Perform hiding
            stego_img = hide_message_in_image("temp_input.png", secret_message, key)
            output_path = "stego_output.png"
            cv2.imwrite(output_path, stego_img)

            st.success("✅ Message successfully hidden inside image!")
            st.download_button("Download Stego Image", open(output_path, "rb"), file_name="encrypted_image.png")
            st.code(key.decode(), language="text")
        else:
            st.warning("Please upload an image and enter a message.")

elif menu == "Decrypt & Reveal":
    st.header("🔍 Reveal and Decrypt Message")
    uploaded_stego = st.file_uploader("Upload stego image", type=["png", "jpg", "jpeg"])
    decryption_key = st.text_input("Enter your decryption key")

    if st.button("Reveal Message"):
        if uploaded_stego and decryption_key:
            with open("temp_stego.png", "wb") as f:
                f.write(uploaded_stego.read())

            message = reveal_message_from_image("temp_stego.png", decryption_key.encode())
            st.success("Decrypted Message:")
            st.write(message)
        else:
            st.warning("Please upload a stego image and provide the correct key.")
