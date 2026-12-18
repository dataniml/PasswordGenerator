import customtkinter as ctk
import secrets
import string

# Characters to exclude from the automatic character pool; these can be added manually if needed.
EXCLUDED_CHARS = set("01iIO'`")

SAFE_UPPER = "".join(c for c in string.ascii_uppercase if c not in EXCLUDED_CHARS)
SAFE_LOWER = "".join(c for c in string.ascii_lowercase if c not in EXCLUDED_CHARS)
SAFE_DIGITS = "".join(c for c in string.digits if c not in EXCLUDED_CHARS)
SAFE_SPECIALS = "".join(c for c in string.punctuation if c not in EXCLUDED_CHARS)
SAFE_ALPHABET = SAFE_UPPER + SAFE_LOWER + SAFE_DIGITS + SAFE_SPECIALS

clipboard_timer = None


# Count the different character types of the password
def count_types(lst):
    characters = {'uppercase': 0, 'lowercase': 0}
    numbers = 0
    specials = 0
    for i in ''.join(lst):
        if i.isalpha():
            if i.isupper():
                characters['uppercase'] += 1
            else:
                characters['lowercase'] += 1
        elif i.isdigit():
            numbers += 1
        else:
            specials += 1
    return {'Capitalized letters': characters['uppercase'],
            'Small letters': characters['lowercase'],
            'Numbers': numbers,
            'Special characters': specials}


# The main function that generates the password
def generate():
    # Generate a 20 character password base from the safe pool
    password_base = [secrets.choice(SAFE_ALPHABET) for _ in range(20)]

    # Ensure user input has at least 2 characters (manual chars bypass EXCLUDED_CHARS)
    user_input = randomChars.get()
    while len(user_input) < 2:
        user_input += secrets.choice(SAFE_UPPER + SAFE_LOWER + SAFE_DIGITS)

    # Add both user characters to two distinct random positions
    pos1, pos2 = secrets.SystemRandom().sample(range(len(password_base)), 2)
    password_base[pos1] = user_input[0]
    password_base[pos2] = user_input[1]

    # Balance character types and extend to 24 (occasionally 25) characters
    while len(password_base) < 24:
        amountOfTypes = count_types(password_base)
        if amountOfTypes['Capitalized letters'] < amountOfTypes['Small letters']:
            additionLetter = secrets.choice(SAFE_UPPER)
        else:
            additionLetter = secrets.choice(SAFE_LOWER)

        password_base.append(additionLetter)

        if amountOfTypes['Numbers'] < 5:
            password_base.append(secrets.choice(SAFE_DIGITS))

        if amountOfTypes['Special characters'] < 5:
            password_base.append(secrets.choice(SAFE_SPECIALS))

        if len(password_base) > 24:
            password_base.pop()

    # Cryptographically secure shuffle
    secrets.SystemRandom().shuffle(password_base)

    # Convert list to string
    generated_password = ''.join(password_base)

    # Output generated password (keep widget read-only outside updates)
    generatedPass.configure(state="normal")
    generatedPass.delete("1.0", "end")
    generatedPass.insert("1.0", generated_password)
    generatedPass.configure(state="disabled")


# Copy the generated password to clipboard and clear after 30 seconds
def copy():
    global clipboard_timer
    copiedText = generatedPass.get("1.0", "end-1c")
    if not copiedText:
        return

    root.clipboard_clear()
    root.clipboard_append(copiedText)

    if clipboard_timer is not None:
        root.after_cancel(clipboard_timer)

    def clear_clipboard():
        global clipboard_timer
        try:
            if root.clipboard_get() == copiedText:
                root.clipboard_clear()
        except Exception:
            pass
        clipboard_timer = None

    clipboard_timer = root.after(30000, clear_clipboard)


# Clear clipboard on exit if it still holds the generated password
def on_close():
    global clipboard_timer
    if clipboard_timer is not None:
        root.after_cancel(clipboard_timer)
        clipboard_timer = None
    try:
        current_pass = generatedPass.get("1.0", "end-1c")
        if current_pass and root.clipboard_get() == current_pass:
            root.clipboard_clear()
    except Exception:
        pass
    root.destroy()


def set_icon():
    try:
        root.iconbitmap('favicon.ico')
    except Exception:
        pass


# Console output at startup
print("Secure Password Generator v. 1.0\n2025 © Data Animal")

# Set default colors
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# Set window settings
root = ctk.CTk()
root.title("Secure Password Generator")
root.geometry("420x150")
root.resizable(False, False)
root.after(201, set_icon)
root.protocol("WM_DELETE_WINDOW", on_close)

# Set widgets
randomLabel = ctk.CTkLabel(root, text="Enter two random characters to strengthen the password", font=('Arial', 12))
randomChars = ctk.CTkEntry(root, placeholder_text="Enter two random chars", width=150)
passwordLabel = ctk.CTkLabel(root, text="Password: ", font=('Arial', 12))
generatedPass = ctk.CTkTextbox(root, width=250, height=28, font=("Courier", 13), state="disabled")
generateBtn = ctk.CTkButton(root, text="Generate", command=generate, width=90)
copyBtn = ctk.CTkButton(root, text="Copy", command=copy, width=55)

# Place widgets
randomLabel.pack()
randomChars.pack()
generateBtn.pack(pady=10)
generatedPass.pack()
passwordLabel.place(x=12, y=104)
copyBtn.place(x=348, y=104)

if __name__ == "__main__":
    root.mainloop()
