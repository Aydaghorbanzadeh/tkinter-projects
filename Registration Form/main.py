from tkinter import *
from tkinter import messagebox

window = Tk()
window.geometry("300x300")
window.title("Registration Form")

label1 = Label(window, text="Name:")
label1.pack()

entry1 = Entry(window)
entry1.pack()

label2 = Label(window, text="Last Name:")
label2.pack()

entry2 = Entry(window)
entry2.pack()

label3 = Label(window, text="Age:")
label3.pack()

entry3 = Entry(window)
entry3.pack()


def register():
    name = entry1.get()
    lastname = entry2.get()
    age = entry3.get()

    if name == "" or lastname == "" or age == "":
        messagebox.showerror("Error", "Please fill in all fields")

    elif not age.isdigit():
        messagebox.showerror("Error", "Age must be a number")

    else:
        messagebox.showinfo(
            "Registration",
            "Registration successful!\n"
            + name + " " + lastname + "\nAge: " + age
        )


button = Button(window, text="Register", command=register)
button.pack()

window.mainloop()