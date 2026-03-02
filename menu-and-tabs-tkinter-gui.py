import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# --- Main window ---
root = tk.Tk()
root.title("GUI with Menu and Tabs")
root.geometry("400x300")

# --- Menu Bar ---
menu_bar = tk.Menu(root)

# File menu
file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="New")
file_menu.add_command(label="Open")
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)

# Help menu
def show_about():
    messagebox.showinfo("About", "This is a sample GUI with Menu and Tabs.")

help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(label="About", command=show_about)
menu_bar.add_cascade(label="Help", menu=help_menu)

root.config(menu=menu_bar)

# --- Tabs using ttk.Notebook ---
notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True)

# --- Tab 1: Greeting tab ---
tab1 = ttk.Frame(notebook)
notebook.add(tab1, text='Greeting')

label1 = ttk.Label(tab1, text="Enter your name:")
label1.pack(pady=10)

entry1 = ttk.Entry(tab1)
entry1.pack(pady=5)

result_label1 = ttk.Label(tab1, text="")
result_label1.pack(pady=10)

def greet_user():
    name = entry1.get()
    result_label1.config(text=f"Hello, {name}!")

button1 = ttk.Button(tab1, text="Greet", command=greet_user)
button1.pack()

# --- Tab 2: Info tab ---
tab2 = ttk.Frame(notebook)
notebook.add(tab2, text='Info')

info_label = ttk.Label(tab2, text="This is the second tab.\nYou can add more widgets here.", justify='center')
info_label.pack(expand=True)

# --- Start main loop ---
root.mainloop()