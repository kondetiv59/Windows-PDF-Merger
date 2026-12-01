import tkinter as tk
from tkinter import filedialog, messagebox
from PyPDF2 import PdfMerger

def select_files():
    # Open file dialog to select multiple PDFs
    files = filedialog.askopenfilenames(
        title="Select PDF files to merge",
        filetypes=(("PDF Files", "*.pdf"), ("All Files", "*.*"))
    )
    for file in files:
        listbox.insert(tk.END, file)

def clear_list():
    # Clear all items from listbox
    listbox.delete(0, tk.END)

def remove_selected():
    # Remove selected file from listbox
    selected_indices = listbox.curselection()
    for index in reversed(selected_indices):
        listbox.delete(index)

def move_up():
    # Move selected file up in order
    selected_indices = listbox.curselection()
    if not selected_indices:
        return
    for index in selected_indices:
        if index == 0:
            continue
        text = listbox.get(index)
        listbox.delete(index)
        listbox.insert(index - 1, text)
        listbox.selection_set(index - 1)

def move_down():
    # Move selected file down in order
    selected_indices = listbox.curselection()
    if not selected_indices:
        return
    for index in reversed(selected_indices):
        if index == listbox.size() - 1:
            continue
        text = listbox.get(index)
        listbox.delete(index)
        listbox.insert(index + 1, text)
        listbox.selection_set(index + 1)

def merge_pdfs():
    # Get all files in their current listbox order
    files = listbox.get(0, tk.END)
    
    if not files:
        messagebox.showwarning("No Files", "Please add some PDF files to merge.")
        return
    
    save_path = filedialog.asksaveasfilename(
        title="Save Merged PDF As",
        defaultextension=".pdf",
        filetypes=(("PDF Files", "*.pdf"), ("All Files", "*.*"))
    )
    
    if not save_path:
        return
    
    merger = PdfMerger()
    
    try:
        # Append files sequentially based on user arrangement
        for file in files:
            merger.append(file)
        
        merger.write(save_path)
        merger.close()
        
        messagebox.showinfo("Success", f"PDFs successfully merged and saved to:\n{save_path}")
        clear_list()
        
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred:\n{e}")

# Window Setup
root = tk.Tk()
root.title("PDF Merger")
root.geometry("620x420")
root.configure(padx=10, pady=10)

# Set icon if present
try:
    root.iconbitmap("icon.ico")
except Exception:
    pass

# Top Toolbar Frame
button_frame = tk.Frame(root)
button_frame.pack(fill=tk.X, pady=(0, 10))

btn_add = tk.Button(button_frame, text="Add PDFs", command=select_files, width=14)
btn_add.pack(side=tk.LEFT, padx=(0, 5))

btn_remove = tk.Button(button_frame, text="Remove Selected", command=remove_selected, width=14)
btn_remove.pack(side=tk.LEFT, padx=(0, 5))

btn_clear = tk.Button(button_frame, text="Clear All", command=clear_list, width=12)
btn_clear.pack(side=tk.LEFT)

# Center Content Frame (Listbox + Scrollbar + Up/Down Buttons)
content_frame = tk.Frame(root)
content_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 10))

# Listbox for PDF files
listbox = tk.Listbox(content_frame, selectmode=tk.SINGLE, width=55, height=14)
listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# Scrollbar for Listbox
scrollbar = tk.Scrollbar(content_frame, orient=tk.VERTICAL, command=listbox.yview)
scrollbar.pack(side=tk.LEFT, fill=tk.Y)
listbox.config(yscrollcommand=scrollbar.set)

# Side Control Frame for Reordering
reorder_frame = tk.Frame(content_frame)
reorder_frame.pack(side=tk.LEFT, fill=tk.Y, padx=(10, 0))

btn_up = tk.Button(reorder_frame, text="▲ Move Up", command=move_up, width=12)
btn_up.pack(pady=(30, 5))

btn_down = tk.Button(reorder_frame, text="▼ Move Down", command=move_down, width=12)
btn_down.pack(pady=5)

# Bottom Action Button
btn_merge = tk.Button(root, text="Merge PDFs", command=merge_pdfs, width=22, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
btn_merge.pack(pady=5)

root.mainloop()