import tkinter as tk
from models.character import getGreeting

def on_submit():
    try:
        name = entry.get().strip()
        if not name:
            raise ValueError("Name Cannot Be Empty!")
        result = getGreeting(name)
        label_output.config(text = result)
    except ValueError as e:
        label_output.config(text=f"Error: {e}")

window = tk.Tk()
window.title("Testing Nigga")
window.geometry("1080x720")

label_name =tk.Label(window, text= "Enter your Name:")
label_name.pack(pady=10)

entry = tk.Entry(window, width=30)
entry.pack(pady=10)

button = tk.Button(window, text ='Submit', command=on_submit)
button.pack()

label_output = tk.Label(window, text="")
label_output.pack(pady=10)


window.mainloop()

