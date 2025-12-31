import tkinter as tk

root = tk.Tk()
root.title('Calculator')
# root.geometry('350x500')
root.configure(bg='black')
root.resizable(False, False)

# Entry box
entry = tk.Entry(
    root,
    font=("Segoe UI", 20),
    bg="dark grey",
    fg="white",
    bd=0,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, padx=12, pady=12, ipadx=12, ipady=10)

# Functions
def press(v):
    entry.insert(tk.END, v)

def clear():
    entry.delete(0, tk.END)

def calc():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Buttons list
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

# Button layout
row = 1
col = 0

for b in buttons:
    if b == "=":
        cmd = calc
    else:
        cmd = lambda x=b: press(x)

    tk.Button(
        root,
        text=b,
        command=cmd,
        font=('Algerian', 14),
        width=5,
        height=2,
        bg='orange' if b in '+-*/=' else 'darkgrey',
        fg='white',
        bd=0
    ).grid(row=row, column=col, padx=6, pady=6)

    col += 1
    if col == 4:
        col = 0
        row += 1

tk.Button(
    root,
    text="C",
    command=clear,
    font=('Algerian', 14),
    width=22,
    height=2,
    bg="red",
    fg="white",
    bd=0
).grid(row=row, column=0, columnspan=4, pady=10)

root.mainloop()