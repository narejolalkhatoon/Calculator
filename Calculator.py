import tkinter as tk
from tkinter import messagebox

# -----------------------------
# Functionality
# -----------------------------
def click_button(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + value)

def clear_entry():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        messagebox.showerror("Error", "Invalid Input")
        entry.delete(0, tk.END)

# -----------------------------
# Main Window
# -----------------------------
root = tk.Tk()
root.title("Tkinter Calculator")
root.geometry("400x550")
root.resizable(False, False)
root.configure(bg="#1e1e1e")  # Dark background for modern look

# -----------------------------
# Entry Widget
# -----------------------------
entry = tk.Entry(root, font=("Arial", 24), borderwidth=2, relief="ridge", justify="right", bg="#2e2e2e", fg="white")
entry.pack(fill="both", ipadx=8, pady=10, padx=10)

# -----------------------------
# Button Layout
# -----------------------------
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['C', '0', '=', '+'],
]

for r, row in enumerate(buttons):
    frame = tk.Frame(root, bg="#1e1e1e")
    frame.pack(expand=True, fill="both")
    for c, char in enumerate(row):
        btn = tk.Button(frame, text=char, font=("Arial", 20), fg="white", bg="#444444", 
                        relief="raised", borderwidth=1, command=lambda ch=char: 
                        calculate() if ch=='=' else clear_entry() if ch=='C' else click_button(ch))
        btn.pack(side="left", expand=True, fill="both", padx=5, pady=5)

# -----------------------------
# Run the Calculator
# -----------------------------
root.mainloop()
