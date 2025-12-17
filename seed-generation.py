#!/usr/bin/env python3

import tkinter as tk
from tkinter import font
import secrets

class MinimalTokenGenerator:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Seed generator")
        self.root.geometry("450x200")
        self.root.resizable(False, False)

        # Modern colors
        bg_color = "#ffffff"
        self.root.configure(bg=bg_color)

        # Create widgets
        self.create_widgets()
        self.center_window()

        # Generate first token
        self.generate_token()

    def create_widgets(self):
        """Create minimal UI"""

        # Custom font
        title_font = font.Font(family="Helvetica", size=14, weight="bold")
        button_font = font.Font(family="Helvetica", size=10)

        # Token display
        self.token_var = tk.StringVar()
        token_entry = tk.Entry(
            self.root,
            textvariable=self.token_var,
            font=("Consolas", 10),
            width=60,
            bd=2,
            relief=tk.SOLID,
            justify="center"
        )
        token_entry.pack(pady=30)

        # Buttons frame
        btn_frame = tk.Frame(self.root, bg="#ffffff")
        btn_frame.pack()

        # Generate button
        tk.Button(
            btn_frame,
            text="Generate",
            command=self.generate_token,
            font=button_font,
            padx=20,
            pady=5
        ).pack(side="left", padx=10)

        # Copy button
        tk.Button(
            btn_frame,
            text="Copy",
            command=self.copy_token,
            font=button_font,
            padx=20,
            pady=5
        ).pack(side="left", padx=10)

        # Status label
        self.status_label = tk.Label(
            self.root,
            text="",
            font=("Helvetica", 9),
            fg="#666666",
            bg="#ffffff"
        )
        self.status_label.pack(pady=10)

        # Keyboard shortcuts
        self.root.bind('<Control-g>', lambda e: self.generate_token())
        self.root.bind('<Control-c>', lambda e: self.copy_token())
        self.root.bind('<Control-l>', lambda e: token_entry.focus())
        token_entry.bind('<Control-a>', lambda e: token_entry.select_range(0, tk.END))

    def generate_token(self):
        """Generate 64-byte token"""
        token = secrets.token_bytes(64)
        hex_token = f"0x{token.hex()}"
        self.token_var.set(hex_token)
        self.status_label.config(text="Seed generated ✓")

    def copy_token(self):
        """Copy token to clipboard"""
        token = self.token_var.get()
        if token:
            pyperclip.copy(token)
            self.status_label.config(text="Copied to clipboard ✓")

    def center_window(self):
        """Center window"""
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (w // 2)
        y = (self.root.winfo_screenheight() // 2) - (h // 2)
        self.root.geometry(f"{w}x{h}+{x}+{y}")

    def run(self):
        self.root.mainloop()


# Quick launch
if __name__ == "__main__":
    # Auto-install pyperclip if missing
    try:
        import pyperclip
    except ImportError:
        import subprocess
        import sys

        subprocess.check_call([sys.executable, "-m", "pip", "install", "pyperclip"])

    app = MinimalTokenGenerator()
    app.run()