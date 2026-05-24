# 🔒 Password Manager in Python

Dekstop-based Password Manager built with Python. This application generates strong passwords and automatically copies them to your clipboard. Stores in a local json database.

## 🛠 Tech Stack
* **Python** 
* **CustomTkinter**
* **JSON**
* **Pillow (PIL)**

## ✨ Key Features
- **Strong Password Generation:** Creates password with mixed letters, numbers and symbols
- **Auto-Clipboard:** With clicking 'generate' button, it instantly copies new password to your clipboard
- **Smart Search:** After typing the website name, it looks into json file and return email and password to that website
- **Modern UI/UX:** Dark mode with centered layouts and some peaceful colors

## 🧭 The Process
Beginner Tkinter apps look like on Windows 95. As someone interested in coding and design, my goal was to take some standard Python backend and connect it with nice modern visual interface. 
I upgraded the standard `tkinter` library to `customtkinter`, for native dark mode and rounded buttons. I focused on the **User Experience (UX)**, for example, copying new generated password to clipboard.
## 🚀 Running the Project
1. Clone this repository.
2. Ensure you have the required UI libraries installed:
   ```bash
   pip install customtkinter pillow
   ```
3. Place a `logo.png` and `data.json` in the project folder.
4. Run the script:
   `python main.py`
## 🎞️ Preview
![preview](preview.gif)
