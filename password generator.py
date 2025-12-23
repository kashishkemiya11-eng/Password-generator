import tkinter as tk
from tkinter import ttk, messagebox
import secrets
import string

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    pools = []
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_lower:
        pools.append(string.ascii_lowercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append(string.punctuation)

    if not pools:
        return ""

    # Ensure at least one character from each selected pool
    password_chars = [secrets.choice(pool) for pool in pools]

    all_chars = ''.join(pools)
    while len(password_chars) < length:
        password_chars.append(secrets.choice(all_chars))

    # Shuffle securely
    secrets.SystemRandom().shuffle(password_chars)
    return ''.join(password_chars)


def estimate_strength(pw, length, use_upper, use_lower, use_digits, use_symbols):
    pool = 0
    if use_upper:
        pool += 26
    if use_lower:
        pool += 26
    if use_digits:
        pool += 10
    if use_symbols:
        pool += len(string.punctuation)
    if pool == 0:
        return 0
    # entropy bits ~ length * log2(pool)
    import math
    entropy = length * math.log2(pool)
    score = min(100, int(entropy))
    return score


def on_generate():
    length = length_var.get()
    use_upper = upper_var.get()
    use_lower = lower_var.get()
    use_digits = digits_var.get()
    use_symbols = symbols_var.get()

    if not (use_upper or use_lower or use_digits or use_symbols):
        messagebox.showwarning("Options required", "Select at least one character type.")
        return

    if length < len([v for v in (use_upper, use_lower, use_digits, use_symbols) if v]):
        messagebox.showwarning("Length too short", "Increase length to include all selected character types.")
        return

    pw = generate_password(length, use_upper, use_lower, use_digits, use_symbols)
    password_entry_var.set(pw)
    update_strength(pw, length, use_upper, use_lower, use_digits, use_symbols)


def update_strength(pw, length, use_upper, use_lower, use_digits, use_symbols):
    score = estimate_strength(pw, length, use_upper, use_lower, use_digits, use_symbols)
    strength_bar['value'] = score
    if score < 40:
        strength_label.config(text=f"Weak ({score} bits)", foreground="#b22222")
    elif score < 70:
        strength_label.config(text=f"Moderate ({score} bits)", foreground="#ff8c00")
    else:
        strength_label.config(text=f"Strong ({score} bits)", foreground="#228b22")


def copy_to_clipboard():
    pw = password_entry_var.get()
    if not pw:
        return
    root.clipboard_clear()
    root.clipboard_append(pw)
    messagebox.showinfo("Copied", "Password copied to clipboard")


def toggle_show():
    if show_var.get():
        password_entry.config(show="")
    else:
        password_entry.config(show="*")


root = tk.Tk()
root.title("Password Generator")
root.resizable(False, False)
666
main = ttk.Frame(root, padding=(16, 12))
main.grid(row=0, column=0, sticky="nsew")

title = ttk.Label(main, text="Secure Password Generator", font=("Segoe UI", 14, "bold"))
title.grid(row=0, column=0, columnspan=3, pady=(0, 8))

# Length
length_var = tk.IntVar(value=16)
ttk.Label(main, text="Length:").grid(row=1, column=0, sticky="w")
length_spin = ttk.Spinbox(main, from_=4, to=128, textvariable=length_var, width=5)
length_spin.grid(row=1, column=1, sticky="w")

# Options
upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digits_var = tk.BooleanVar(value=True)
symbols_var = tk.BooleanVar(value=False)

options_frame = ttk.Frame(main)
options_frame.grid(row=2, column=0, columnspan=3, pady=(8, 8), sticky="w")
ttk.Checkbutton(options_frame, text="Uppercase", variable=upper_var).grid(row=0, column=0, padx=6)
ttk.Checkbutton(options_frame, text="Lowercase", variable=lower_var).grid(row=0, column=1, padx=6)
ttk.Checkbutton(options_frame, text="Digits", variable=digits_var).grid(row=0, column=2, padx=6)
ttk.Checkbutton(options_frame, text="Symbols", variable=symbols_var).grid(row=0, column=3, padx=6)

# Generate button
generate_btn = ttk.Button(main, text="Generate", command=on_generate)
generate_btn.grid(row=3, column=0, pady=(6, 6), sticky="w")

# Password display
password_entry_var = tk.StringVar()
password_entry = ttk.Entry(main, textvariable=password_entry_var, font=("Segoe UI", 11), width=36)
password_entry.grid(row=3, column=1, columnspan=2, padx=(8, 0), sticky="w")

# Copy and show
copy_btn = ttk.Button(main, text="Copy", command=copy_to_clipboard)
copy_btn.grid(row=4, column=2, sticky="e", pady=(6, 0))

show_var = tk.BooleanVar(value=False)
show_check = ttk.Checkbutton(main, text="Show", variable=show_var, command=toggle_show)
show_check.grid(row=4, column=1, sticky="w", pady=(6, 0))

# Strength meter
strength_label = ttk.Label(main, text="Strength: N/A")
strength_label.grid(row=5, column=0, sticky="w", pady=(8, 0))
strength_bar = ttk.Progressbar(main, length=240, maximum=100, mode='determinate')
strength_bar.grid(row=5, column=1, columnspan=2, sticky="w", pady=(8, 0))

for child in main.winfo_children():
    child.grid_configure(padx=4, pady=2)

root.mainloop()
