import tkinter as tk
def convert_to_cm():
    inches = float(entry_inch.get())
    cm = inches * 2.54
    label_result.config(text=f"{cm:.2f} cm")
root=tk.Tk()
root.geometry("300x300")

root.title("Length Converter: Inches to Centimeters")
label_prompt = tk.Label(root, text="Enter length in inches:")

label_prompt.pack()
entry_inch=tk.Entry(root)
entry_inch.pack()
btn_convert = tk.Button(root, text="Convert", command=convert_to_cm)

btn_convert.pack()
label_result = tk.Label(root, text="")

label_result.pack()

# Start the application

root.mainloop()
