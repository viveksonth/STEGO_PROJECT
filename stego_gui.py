import tkinter as tk
from tkinter import filedialog, messagebox
from utils.encryption import encrypt_message, decrypt_message
from utils.stego_functions import hide_message_in_image, reveal_message_from_image

# Create the main window
root = tk.Tk()
root.title("🖼️ Image Steganography Tool")
root.geometry("500x400")

# Label
tk.Label(root, text="Image Steganography with Encryption", font=("Arial", 16, "bold")).pack(pady=20)

# --- Hide Message Section ---
def hide_message():
    message = message_entry.get("1.0", "end-1c")
    if not message:
        messagebox.showerror("Error", "Please enter a message to hide!")
        return

    image_path = filedialog.askopenfilename(title="Select Image", filetypes=[("PNG files", "*.png")])
    if not image_path:
        return

    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Please enter a password for encryption!")
        return

    try:
        encrypted_text = encrypt_message(message, password)
        output_path = filedialog.asksaveasfilename(defaultextension=".png", title="Save Stego Image")
        if output_path:
            hide_message_in_image(image_path, encrypted_text, output_path)
            messagebox.showinfo("Success", f"Message hidden and image saved at:\n{output_path}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

# --- Reveal Message Section ---
def reveal_message():
    image_path = filedialog.askopenfilename(title="Select Stego Image", filetypes=[("PNG files", "*.png")])
    if not image_path:
        return

    password = password_entry.get()
    if not password:
        messagebox.showerror("Error", "Please enter password to decrypt message!")
        return

    try:
        hidden_text = reveal_message_from_image(image_path)
        decrypted_text = decrypt_message(hidden_text, password)
        messagebox.showinfo("Hidden Message", decrypted_text)
    except Exception as e:
        messagebox.showerror("Error", str(e))

# --- UI Layout ---
tk.Label(root, text="Enter Secret Message:").pack()
message_entry = tk.Text(root, height=5, width=50)
message_entry.pack(pady=5)

tk.Label(root, text="Enter Password:").pack()
password_entry = tk.Entry(root, show="*", width=30)
password_entry.pack(pady=5)

tk.Button(root, text="🔒 Hide Message", command=hide_message, bg="lightblue").pack(pady=10)
tk.Button(root, text="🔍 Reveal Message", command=reveal_message, bg="lightgreen").pack(pady=10)

root.mainloop()

