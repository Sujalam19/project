import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox

def organize_files():
    folder = folder_path.get()
    
    if folder == "":
        messagebox.showerror("Error", "Please Select Folder")
        return

    file_types = {
        "Images": [".jpg", ".jpeg", ".png"],
        "Documents": [".pdf", ".docx", ".txt"],
        "Videos": [".mp4", ".mkv"],
        "Music": [".mp3", ".wav"]
    }

    for filename in os.listdir(folder):
        file_path = os.path.join(folder, filename)

        if os.path.isfile(file_path):
            ext = os.path.splitext(filename)[1]

            moved = False

            for folder_name, extensions in file_types.items():
                if ext.lower() in extensions:
                    new_folder = os.path.join(folder, folder_name)

                    if not os.path.exists(new_folder):
                        os.makedirs(new_folder)

                    shutil.move(file_path, os.path.join(new_folder, filename))
                    moved = True

            if not moved:
                other_folder = os.path.join(folder, "Others")

                if not os.path.exists(other_folder):
                    os.makedirs(other_folder)

                shutil.move(file_path, os.path.join(other_folder, filename))

    messagebox.showinfo("Success", "Files Organized Successfully")


def browse_folder():
    folder_selected = filedialog.askdirectory()
    folder_path.set(folder_selected)


# UI
root = tk.Tk()
root.title("Smart File Organizer")
root.geometry("400x250")
root.config(bg="#1e1e2f")

folder_path = tk.StringVar()

title = tk.Label(root, text="Smart File Organizer", font=("Arial", 16), bg="#1e1e2f", fg="white")
title.pack(pady=10)

browse_btn = tk.Button(root, text="Select Folder", command=browse_folder, bg="#4CAF50", fg="white")
browse_btn.pack(pady=10)

organize_btn = tk.Button(root, text="Organize Files", command=organize_files, bg="#2196F3", fg="white")
organize_btn.pack(pady=10)

root.mainloop()