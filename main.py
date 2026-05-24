import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import json
def generate():
    import random
    password_entry.delete(0,'end')
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
    password_list = [random.choice(letters) for _ in range(random.randint(8, 10))]
    password_list += [random.choice(symbols) for _ in range(random.randint(2, 4))]
    password_list += [random.choice(numbers) for _ in range(random.randint(2, 4))]
    random.shuffle(password_list)
    password = ""
    for char in password_list:
        password += char
    password_entry.insert(0, password)
def save():
    website = website_entry.get().strip()
    email = email_entry.get().strip()
    password = password_entry.get().strip()
    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left any fields empty.")
        return
    new_data = {website: {"email": email, "password": password}}
    try:
        with open("data.json", "r") as data_file:
            content = data_file.read()
            if not content:
                data = {}
            else:
                data = json.loads(content)
    except (FileNotFoundError, json.JSONDecodeError):
        data = {}
    data.update(new_data)
    with open("data.json", "w") as data_file:
        json.dump(data, data_file, indent=4)
    website_entry.delete(0, 'end')
    password_entry.delete(0, 'end')
def find_password():
    website = website_entry.get()
    try:
        with open('data.json', 'r') as data_file:
            json.load(data_file)
    except FileNotFoundError:
        messagebox.showerror(title="Error", message="No data file found")
    else:
        with open('data.json', 'r') as data_file:
            data = json.load(data_file)
            if website in data:
                messagebox.showinfo(title="Founded!", message=f"Email: {data[website]['email']}\n Password: {data[website]['password']}")
                website_entry.delete(0, 'end')
            else:
                messagebox.showerror(title="Error", message="Not details for the webiste:")
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")
window = ctk.CTk()
window.title("Password Manager")
window.geometry("650x500")
window.grid_columnconfigure((0, 1, 2), weight=1)
main_frame = ctk.CTkFrame(window, fg_color="transparent")
main_frame.grid(row=0, column=0, padx=40, pady=40, sticky="nsew")
logo_image = ctk.CTkImage(light_image=Image.open("logo.png"),dark_image=Image.open("logo.png"),size=(130, 130))
logo_label = ctk.CTkLabel(main_frame, image=logo_image, text="")
logo_label.grid(column=0, row=0, columnspan=3, pady=(0, 30))
label_website = ctk.CTkLabel(main_frame, text="Website:", font=("Arial", 14, "bold"))
label_website.grid(column=0, row=1, sticky="e", padx=10, pady=10)
website_entry = ctk.CTkEntry(main_frame, width=200, placeholder_text="e.g. facebook.com")
website_entry.grid(column=1, row=1, sticky="w", padx=10, pady=10)
website_entry.focus()
search_button = ctk.CTkButton(main_frame, text="Search", width=120, command=find_password)
search_button.grid(column=2, row=1, padx=10, pady=10)
label_email = ctk.CTkLabel(main_frame, text="Email/Username:", font=("Arial", 14, "bold"))
label_email.grid(column=0, row=2, sticky="e", padx=10, pady=10)
email_entry = ctk.CTkEntry(main_frame, width=340)
email_entry.grid(column=1, row=2, columnspan=2, sticky="w", padx=10, pady=10)
email_entry.insert(0, "twojemail@gmail.com")
label_password = ctk.CTkLabel(main_frame, text="Password:", font=("Arial", 14, "bold"))
label_password.grid(column=0, row=3, sticky="e", padx=10, pady=10)
password_entry = ctk.CTkEntry(main_frame, width=200)
password_entry.grid(column=1, row=3, sticky="w", padx=10, pady=10)
password_button = ctk.CTkButton(main_frame, text="Generate", width=120, command=generate, fg_color="#2FA572", hover_color="#106A43")
password_button.grid(column=2, row=3, padx=10, pady=10)
add_button = ctk.CTkButton(main_frame, text="Add Password", width=340, command=save)
add_button.grid(column=1, row=4, columnspan=2, pady=(20, 0), sticky="w", padx=10)
window.mainloop()