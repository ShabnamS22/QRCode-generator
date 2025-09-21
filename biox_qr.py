import qrcode  #qrcode: For QR code creation
from PIL import Image, ImageTk  #Pillow (PIL): For image manipulation and adding logos
import tkinter as tk  #Tkinter: For the graphical user interface
from tkinter import filedialog, messagebox


# --------------------------------------------------------------
# Function: generate_image
# Purpose: Generate a QR code from a given URL, with an optional logo
# --------------------------------------------------------------
def generate_image(url, logo_path=None):
    # Create a QRCode object with customizable parameters
    qr = qrcode.QRCode(
        version=None,  # Let the library decide QR size based on data length
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction (allows logos)
        box_size=10,   # Pixel size of each QR module
        border=6       # Width of the white border around the QR
    )
    
    # Add URL data to QR object
    qr.add_data(url)
    qr.make(fit=True)  # Automatically adjust QR size to fit data
    
    # Create the QR image (black on white, RGB format)
    img = qr.make_image(fill_color="black", back_color="white").convert("RGB")

    # If a logo path is provided, embed the logo in the center
    if logo_path:
        try:
            logo = Image.open(logo_path).convert("RGBA")  # Open logo with transparency support
            w = img.size[0]  # Width of QR image
            logo_size = int(w * 0.2)  # Scale logo to ~20% of QR size
            logo = logo.resize((logo_size, logo_size))  # Resize logo

            # Calculate center position for placing the logo
            pos = ((w - logo_size) // 2, (w - logo_size) // 2)

            # Paste logo on QR code (using alpha channel for transparency)
            img.paste(logo, pos, logo)
        except Exception as e:
            # Show a warning if logo cannot be loaded
            messagebox.showwarning("Logo error", f"Could not load logo: {e}")

    return img


# --------------------------------------------------------------
# Function: on_generate
# Purpose: Generate QR code when "Generate" button is clicked
# --------------------------------------------------------------
def on_generate():
    url = url_entry.get().strip()  # Get the URL entered by the user
    
    # Validate input
    if not url:
        messagebox.showwarning("Input required", "Please enter a URL")
        return
    
    try:
        # Generate QR with optional logo ("biox_logo.png" must exist in same folder)
        img = generate_image(url, "biox_logo.png")
        
        global tk_img, last_img
        last_img = img  # Store last generated QR image
        
        # Resize for preview (360x360) and display in GUI
        tk_img = ImageTk.PhotoImage(img.resize((360, 360)))
        preview_label.config(image=tk_img)
    except Exception as e:
        messagebox.showerror("Error", str(e))


# --------------------------------------------------------------
# Function: on_save
# Purpose: Save QR code image when "Save" button is clicked
# --------------------------------------------------------------
def on_save():
    if last_img is None:
        messagebox.showinfo("Nothing to save", "Generate a QR first.")
        return
    
    # Open Save dialog to pick file path
    path = filedialog.asksaveasfilename(defaultextension=".png",
                                        filetypes=[("PNG", "*.png")])
    if path:
        last_img.save(path)  # Save the last generated QR image
        messagebox.showinfo("Saved", f"Saved to {path}")


# --------------------------------------------------------------
# GUI Setup
# --------------------------------------------------------------
root = tk.Tk()
root.title("Biox Systems - QR Generator")  # Window title

# Frame for input field and buttons
frame = tk.Frame(root, padx=10, pady=10)
frame.pack()

# Label for URL input
tk.Label(frame, text="Enter URL:").grid(row=0, column=0, sticky="w")

# Text entry field for URL
url_entry = tk.Entry(frame, width=50)
url_entry.grid(row=0, column=1, padx=5)

# "Generate" button
gen_btn = tk.Button(frame, text="Generate", command=on_generate)
gen_btn.grid(row=0, column=2, padx=5)

# Preview label (for QR image)
preview_label = tk.Label(root)
preview_label.pack(pady=10)

# "Save PNG" button
save_btn = tk.Button(root, text="Save PNG", command=on_save)
save_btn.pack()

# Global variables to store last generated image
last_img = None
tk_img = None

# Start GUI event loop
root.mainloop()
