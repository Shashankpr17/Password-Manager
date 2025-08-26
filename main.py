from tkinter import *
from tkinter import messagebox
from random import choice, randint,shuffle
import pyperclip
import json
# ---------------------------- SEARCHING ------------------------------- #
def find_password():
    website = web_entry.get()
    try:
        with open("data.json") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error!",message="No data file found. ")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=f"{website}",message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showinfo(title="Error",message=f"There are no details for {website} exists.")
    finally:
        web_entry.delete(0, END)

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    # nr_letters = random.randint(8, 10)
    # nr_symbols = random.randint(2, 4)
    # nr_numbers = random.randint(2, 4)

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    # for char in range(nr_letters):
    #   password_list.append(random.choice(letters))
    #
    # for char in range(nr_symbols):
    #   password_list += random.choice(symbols)
    #
    # for char in range(nr_numbers):
    #   password_list += random.choice(numbers)
    password_list  = password_letters + password_numbers + password_symbols
    shuffle(password_list)

    # password = ""
    # for char in password_list:
    #   password += char
    password = "".join(password_list)
    pass_entry.insert(0 , password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    website = web_entry.get()
    email = user_entry.get()
    password = pass_entry.get()
    new_data = {
        website: {
            "email":email,
            "password":password,
        }
    }

    if len(website) ==0 or len(password) == 0:
        messagebox.showinfo(title="Opps!", message="make sure any field is not empty")

    else:

        is_ok =  messagebox.askokcancel(title=website, message=f"These are the details entered: \nEmail: {email} \nPassword: {password}\n is it ok to save?")
        if is_ok:
            # with open("data.txt" , "a") as data_file:
            #     data_file.write(f"{website} | {email} | {password}\n")
            #     web_entry.delete(0, END)
            #     pass_entry.delete(0,END)
            try:
                with open("data.json", "r") as data_file:
                    #reading
                    data = json.load(data_file)
            except FileNotFoundError:
                with open("data.json", "w") as data_file:
                    # writing
                    json.dump(new_data, data_file, indent=4)
            else:
                #updating
                data.update(new_data)

                with open("data.json", "w") as data_file:
                #writing
                    json.dump(data,data_file,indent=4)
            finally:
                web_entry.delete(0,END)
                pass_entry.delete(0,END)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password Manager")
window.config(padx=80,pady=80)
lock_img = PhotoImage(file="logo.png")
canvas = Canvas(height=200,width=200)
canvas.create_image(100,100, image = lock_img)
canvas.grid(column=1, row=0)

web_leb = Label(text="Website:")
web_leb.grid(column=0, row=1)
web_entry = Entry(width=33)
web_entry.focus()
web_entry.grid(column=1,row=1)

user_name = Label(text="Email/Username:")
user_name.grid(column=0,row=2)
user_entry = Entry(width=53)
user_entry.insert(0,"shashank@gmail.com")
user_entry.grid(column=1,row=2,columnspan=2)

password = Label(text="Password:")
password.grid(column=0,row=3)
pass_entry = Entry(width=33)
pass_entry.grid(column=1,row=3)

pass_button = Button(text="Generate Password", width=15, command= generate_password)
pass_button.grid(column=2,row=3)

add_button = Button(text="Add",width=45,command=save)
add_button.grid(column=1,row=4,columnspan=2)

search_button = Button(text="Search",width=15,command=find_password)
search_button.grid(column=2,row=1)

window.mainloop()