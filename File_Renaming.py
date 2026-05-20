import os
import tkinter as tk
from tkinter import filedialog, messagebox

# -----------------------------
# MAIN FUNCTION
# -----------------------------

def rename_files():

    # Open folder picker
    folder_path = filedialog.askdirectory()

    # If user cancels
    if not folder_path:
        return

    try:

        # Get all items inside folder
        files = os.listdir(folder_path)

        counter = 1

        # Loop through files
        for file in files:

            old_path = os.path.join(folder_path, file)


            # Separate filename and extension
            filename, extension = os.path.splitext(file)

            # Create new filename
            new_name = f"file_{counter}{extension}"

            # Create full new path
            new_path = os.path.join(folder_path, new_name)

            # Rename file
            os.rename(old_path, new_path)

            counter += 1

        messagebox.showinfo(
            "Success",
            "Files renamed successfully!"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )

# -----------------------------
# GUI SETUP
# -----------------------------

window = tk.Tk()

window.title("File Renamer Tool")
window.geometry("400x250")

title_label = tk.Label(
    window,
    text="File Renamer Tool",
    font=("Arial", 18)
)

title_label.pack(pady=30)

rename_button = tk.Button(
    window,
    text="Select Folder & Rename Files",
    command=rename_files,
    width=30,
    height=2
)

rename_button.pack(pady=20)

info_label = tk.Label(
    window,
    text="Automatically renames files sequentially",
    font=("Arial", 10)
)

info_label.pack(pady=10)

window.mainloop()
