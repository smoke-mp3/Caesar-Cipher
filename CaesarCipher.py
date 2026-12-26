import tkinter as tk

Alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

class CaesarCipher:
    def __init__(self, root):
        self.root = root
        self.root.title("Caesar Cipher")
        self.root.geometry("500x480")
        self.root.configure(bg="lightblue")
        self.mode = tk.StringVar(value="encrypt")
        self.root_option_label = tk.Label(root, text="Choose an option:", font=("Helvetica", 16,"bold"), bg="lightblue",fg="#0F172A")
        self.root_option_label.pack(pady=10)
        radio_frame = tk.Frame(root, bg="lightblue")
        radio_frame.pack(pady=5)
        tk.Radiobutton(radio_frame, text="Encrypt", variable=self.mode, value="encrypt",
        font=("Helvetica", 14), bg="lightblue", activebackground="lightblue"
        ).pack(side="left", padx=15)
        tk.Radiobutton(
            radio_frame, text="Decrypt", variable=self.mode, value="decrypt",
            font=("Helvetica", 14), bg="lightblue", activebackground="lightblue"
        ).pack(side="left", padx=15)

        self.root_label = tk.Label(root, text="Key:", font=("Helvetica", 16,"bold"), bg="lightblue")
        self.root_label.pack(pady=5)
        self.key_entry = tk.Entry(root, font=("Helvetica", 16))
        self.key_entry.pack(pady=5)

        self.label = tk.Label(root, text="Message you want to encrypt/decrypt:", font=("Helvetica", 16,"bold"), bg="lightblue")
        self.label.pack(pady=10)
        self.text_entry = tk.Entry(root, font=("Helvetica", 16))
        self.text_entry.pack(pady=5)

        self.action_button = tk.Button(root, text="Run", font=("Helvetica", 16), command=self.process,fg="#1D4ED8")
        self.action_button.pack(pady=15)

        self.result_label = tk.Label(root, text="", font=("Helvetica", 16, "bold"), bg="lightblue",fg="#1D4ED8")
        self.result_label.pack(pady=10)

        self.root_reset_button = tk.Button(root, text="Reset", font=("Helvetica", 16), command=self.reset,fg="#1D4ED8")
        self.root_reset_button.pack(pady=5)

    def process(self):
        if self.mode.get() == "encrypt":
            self.encrypt()
        else:
            self.decrypt()

    def encrypt(self):
        key = int(self.key_entry.get())
        message = self.text_entry.get().upper()
        encrypted_message = ""
        for char in message:
            if char in Alphabet:
                index = Alphabet.index(char)
                new_index = (index + key) % 26
                encrypted_message += Alphabet[new_index]
            else:
                encrypted_message += char
        self.result_label.config(text=encrypted_message)

    def decrypt(self):
        key = int(self.key_entry.get())
        message = self.text_entry.get().upper()
        decrypted_message = ""
        for char in message:
            if char in Alphabet:
                index = Alphabet.index(char)
                new_index = (index - key) % 26
                decrypted_message += Alphabet[new_index]
            else:
                decrypted_message += char
        self.result_label.config(text=decrypted_message)

    def reset(self):
        self.mode.set("encrypt")
        self.key_entry.delete(0, tk.END)
        self.text_entry.delete(0, tk.END)
        self.result_label.config(text="")

if __name__ == "__main__":
    root = tk.Tk()
    app = CaesarCipher(root)
    root.mainloop()
