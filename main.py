import random
import string
import tkinter as tk
from tkinter import messagebox

def generate_pwd():
    length_str = length_input.get()
    
    try:
        length = int(length_str)
        if length < 6:
            messagebox.showwarning("Warning: “Password must be at least 6 characters long.")
            return
            
        all_chars = string.ascii_letters + string.digits + string.punctuation
        
        password = ""
        for _ in range(length):
            password += random.choice(all_chars)
            
        result_var.set(password)
        
    except ValueError:
        
        messagebox.showerror("Error", "Bhai, sirf numbers (jaise 8, 12) type karo!")

# ==========================================
#              USER INTERFACE (UI)
# ==========================================


window = tk.Tk()
window.title("Password Generator")
window.geometry("400x250") 
window.configure(padx=20, pady=20) 

title_label = tk.Label(window, text="Strong Password Generator", font=("Arial", 16, "bold"))
title_label.pack(pady=10)

length_frame = tk.Frame(window)
length_frame.pack(pady=10)

tk.Label(length_frame, text="Password Length: ", font=("Arial", 12)).pack(side=tk.LEFT)

length_input = tk.Entry(length_frame, font=("Arial", 12), width=10)
length_input.pack(side=tk.LEFT)
length_input.insert(0, "12") 

generate_btn = tk.Button(window, text="Generate Password", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", command=generate_pwd)
generate_btn.pack(pady=10)

result_var = tk.StringVar()
result_entry = tk.Entry(window, textvariable=result_var, font=("Arial", 14), width=25, justify="center", state="readonly")
result_entry.pack(pady=10)

window.mainloop()