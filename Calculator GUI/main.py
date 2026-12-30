from tkinter import *
from tkinter import messagebox

window = Tk()
window.title("Calculator")
window.geometry("300x300")

label1 = Label(window, text="First Number:")
label1.pack()

entry1 = Entry(window)
entry1.pack()

label2 = Label(window, text="Second Number:")
label2.pack()

entry2 = Entry(window)
entry2.pack()

result_label = Label(window, text="Result: ")
result_label.pack()


def calculate(operation):
    num1 = entry1.get()
    num2 = entry2.get()

    if num1 == "" or num2 == "":
        messagebox.showerror("Error", "Please enter both numbers")
        return

    num1 = float(num1)
    num2 = float(num2)

    if operation == "+":
        result = num1 + num2

    elif operation == "-":
        result = num1 - num2

    elif operation == "*":
        result = num1 * num2

    elif operation == "/":
        if num2 == 0:
            messagebox.showerror("Error", "Cannot divide by zero")
            return
        result = num1 / num2

    result_label.config(text="Result: " + str(result))


button1 = Button(window, text="+", command=lambda: calculate("+"))
button1.pack()

button2 = Button(window, text="-", command=lambda: calculate("-"))
button2.pack()

button3 = Button(window, text="*", command=lambda: calculate("*"))
button3.pack()

button4 = Button(window, text="/", command=lambda: calculate("/"))
button4.pack()

window.mainloop()