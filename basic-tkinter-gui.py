import tkinter as tk

# Create the main window
root = tk.Tk()
root.title("Greeting App")
root.geometry("300x150")  # width x height

# Label
label = tk.Label(root, text="Enter your name:")
label.pack(pady=5)

# Entry field
entry = tk.Entry(root)
entry.pack(pady=5)

# Function to handle button click
def greet():
    name = entry.get()
    result_label.config(text=f"Hello, {name}!")

# Button
button = tk.Button(root, text="Greet", command=greet)
button.pack(pady=5)

# Label for result
result_label = tk.Label(root, text="")
result_label.pack(pady=10)

# Run the application
root.mainloop()