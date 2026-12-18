# Secure Password Generator

A lightweight, offline desktop password generator built with Python and CustomTkinter. It produces 24-character (occasionally 25-character) ASCII passwords using Python's cryptographically secure `secrets` module, avoids commonly confused characters by default, and clears the clipboard automatically after copying.

## Features

- **Cryptographically secure randomness:** Uses `secrets.choice()` and `secrets.SystemRandom()` (`sample` and `shuffle`) throughout the generation pipeline instead of Python's standard `random` module.
- **Ambiguity-reduced 87-character pool:** Excludes `0`, `1`, `i`, `I`, `O`, `'`, and `` ` `` from automatic generation to improve readability and reduce transcription errors.
  - Uppercase letters: 24
  - Lowercase letters: 25
  - Digits: 8
  - Special characters: 30 (standard printable ASCII punctuation via `string.punctuation`, so Unicode en/em dashes are not generated)
- **Optional manual character injection:** Lets you enter up to two custom characters (which bypass the exclusion list) and inserts them at two distinct random positions before the final shuffle. Extra characters beyond the first two are ignored; shorter inputs are padded automatically from the safe alphanumeric pool.
- **Balanced character types:** Extends a 20-character random base with additional letters, digits, and special characters to promote balanced mixes across character classes.
- **Automatic clipboard cleanup:** Clears the clipboard **30 seconds** after clicking **Copy**—and only if the clipboard still holds that exact password, so newer copied data is left untouched. Clicking **Copy** again resets the timer. Closing the window also cancels the pending timer and clears the clipboard immediately if it still matches.
- **Clean, read-only interface:** Compact `420x150` dark-mode GUI (`dark-blue` theme). The output field uses a monospace `Courier` font (size 13) for clearer character distinction and stays disabled (`read-only`) outside generation updates to prevent accidental edits.
- **Offline and stateless:** Makes no network requests and writes no passwords or logs to disk.

## How It Works

1. Generates a 20-character base from the 87-character safe ASCII pool (duplicates are allowed so the random space is not artificially narrowed).
2. Reads the optional user input field, pads it to two characters if needed using safe letters/digits, and places both characters at two distinct random positions.
3. Loops until length reaches at least 24 characters: appends an uppercase or lowercase safe letter (whichever is currently less frequent, favoring lowercase on a tie), appends a safe digit if fewer than 5 digits are present, and appends a safe special character if fewer than 5 specials are present. If a pass exceeds 24 characters, one trailing character is popped (which can occasionally leave a 25-character result).
4. Shuffles the full list with `secrets.SystemRandom().shuffle()` and renders it in the read-only output box.
5. Copies to the clipboard on demand and schedules `clear_clipboard()` after 30,000 ms (or runs cleanup immediately on window close).

## Requirements & Usage

- Python 3.x
- `customtkinter`

Install the dependency:

```bash
pip install customtkinter
```

Run the application (replace the filename with your script name):

```bash
python secure_password_generator.py
```

*(Optional)* Place a `favicon.ico` file in the working directory to display a custom window icon. If the file is missing, the app skips it cleanly without crashing.

## Security Notes

- **Entropy estimate:** A uniform 24-character draw from 87 symbols yields ~154.6 bits of entropy. Class-balancing constraints and optional predictable manual characters reduce this somewhat, though even with two fixed user-supplied characters the generated passwords generally retain roughly 140+ bits of entropy.
- **OS clipboard history:** Features such as Windows Clipboard History can save copied strings before the 30-second clear timer fires; disabling clipboard history is recommended when copying sensitive credentials.
- **User input caveat:** Humans tend to pick predictable characters. Leaving the optional input field blank keeps the full output generated solely by the CSPRNG.
- **Scope:** Designed as a simple local utility and learning project rather than a replacement for established, audited password managers.

## Version & Credits

**Secure Password Generator v. 1.0**  
2025 © Data Animal
