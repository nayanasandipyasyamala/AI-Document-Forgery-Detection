from tkinter import *
from tkinter import filedialog, messagebox

import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from pipeline.forgery_pipeline import run_pipeline


def upload_file():
    file_path = filedialog.askopenfilename()

    if not file_path:
        return

    print("Processing:", file_path)

    result, reasons = run_pipeline(file_path)

    output = f"Result: {result}\n\nReasons:\n"
    for r in reasons:
        output += f"- {r}\n"

    print(output)  # also print in terminal

    messagebox.showinfo("Forgery Detection Result", output)


# GUI setup
root = Tk()
root.title("Document Forgery Detection")
root.geometry("400x200")

print("GUI started")   # DEBUG LINE

btn = Button(root, text="Upload Document", command=upload_file, height=2, width=25)
btn.pack(pady=60)

root.mainloop()