import secrets
import string
import tkinter as tk

class PasswordGenerator:
    def __init__(self, window):
        self.window = window
        self.password = ""

        # Complete character set (all letters, digits, common specials)
        self.chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-=[]{}|;:,.<>?"

        self.setup_ui()

    def setup_ui(self):
        self.window.title("Password Generator")
        self.window.geometry("600x400")
        self.window.configure(bg='#1a1a1a')

        # Title
        title_label = tk.Label(
            window, text="🔐 Password Generator",
            font=("Arial", 20, "bold"), bg='#1a1a1a', fg='white'
        )
        title_label.pack(pady=20)

        # Generate button
        gen_btn = tk.Button(
            window, text="Generate Password",
            font=("Arial", 14), command=self.generate_password,
            bg='#4a4a4a', fg='white', activebackground='#6a6a6a'
        )
        gen_btn.pack(pady=10, ipadx=20, ipady=5)

        # Result display
        self.result_label = tk.Label(
            window, text="Click generate to create a password",
            font=("Consolas", 16), bg='#2a2a2a', fg='#00ff00',
            padx=20, pady=15, relief='sunken'
        )
        self.result_label.pack(pady=20, padx=50, fill='x')

        # Copy button
        copy_btn = tk.Button(
            window, text="📋 Copy to Clipboard",
            font=("Arial", 14), command=self.copy_password,
            bg='#4a4a4a', fg='white', activebackground='#6a6a6a'
        )
        copy_btn.pack(pady=10, ipadx=20, ipady=5)

        # Status message
        self.status_label = tk.Label(
            window, text="", font=("Arial", 11), bg='#1a1a1a'
        )
        self.status_label.pack(pady=5)

    def generate_password(self, length=16):
        # secrets is cryptographically secure (unlike random)
        self.password = ''.join(secrets.choice(self.chars) for _ in range(length))
        self.result_label.config(text=self.password)
        self.status_label.config(text="", fg='white')

    def copy_password(self):
        if not self.password:
            self.status_label.config(text="⚠️ Generate a password first!", fg='orange')
            return

        try:
            self.window.clipboard_clear()
            self.window.clipboard_append(self.password)
            self.status_label.config(text="✅ Copied to clipboard!", fg='#00ff00')
            # Clear message after 3 seconds
            self.window.after(3000, lambda: self.status_label.config(text=""))
        except tk.TclError:
            self.status_label.config(text="❌ Clipboard access failed", fg='red')


if __name__ == "__main__":
    window = tk.Tk()
    app = PasswordGenerator(window)
    window.mainloop()