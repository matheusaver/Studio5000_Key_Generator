import os
import tkinter as tk
from tkinter import messagebox
from datetime import datetime

# Function that generates the PLC password based on the machine's serial number
def generate_key(serial_number):
    key = int(serial_number * 125 + 67891)  # Example of a formula for generating the key
    return key

# Function that creates a folder named with the machine's serial number
# Creates a file called sk.dat to be used in the RSLogix5000 software
# Also creates a log file containing all information and the date of generation of the key
def create_folder(serial_number, key):
    folder_name = f"SK_SN_{serial_number}"
    key_file_name = "sk.dat"
    key_path = os.path.join(folder_name, key_file_name)
    log_file_name = f"keylog_{serial_number}.txt"
    log_path = os.path.join(folder_name, log_file_name)
    # Create the folder if it doesn't exist
    os.makedirs(folder_name, exist_ok=True)
    # Create the key file with the generated key
    with open(key_path, "w", encoding="utf-8") as arquivo:
        arquivo.write("<RSLOGIX 5000 UTF-8 ENCODED SOURCE KEY FILE - FIRST LINE MUST NOT BE A SOURCE KEY!>\n")
        arquivo.write(f"{key}\n")
        arquivo.write("    Protection_RSLogix\n")
    # Create the log file with the generation information
    now = datetime.now()
    datetime_string = now.strftime("%d/%m/%Y %H:%M:%S")
    with open(log_path, "w", encoding="utf-8") as arquivo:
        arquivo.write("Key Generation Log\n")
        arquivo.write("------------------\n")
        arquivo.write(f"Serial Number: {serial_number}\n")
        arquivo.write(f"Access Key: {key}\n")
        arquivo.write(f"Generated on: {datetime_string}\n")

# Function that will be called when clicking the button to process the number entered in the field
def user_input():
    try:
        # Get the value of the field and convert it to an integer
        serial_number = int(entry_num.get())
        key = generate_key(serial_number)
        create_folder(serial_number, key)
        result = messagebox.showinfo("Success", f"Serial Number: {serial_number}\nGenerated Key: {key}")
        if result == "ok":
            app.destroy()  # Close the window after displaying the success message
    except ValueError:
        # Displays an error if it is not a valid number
        messagebox.showerror("Error", "Please enter a valid number.")

# Create the main window
app = tk.Tk()
app.title("Studio 5000 Key Generator")
app.geometry("350x150")

# Label
label = tk.Label(app, text="Enter the serial number:")
label.pack(pady=10)

# Entry
entry_num = tk.Entry(app)
entry_num.pack(pady=5)
entry_num.config(fg="red", font=(None, 20, "bold"), justify="center")

# Button
botao = tk.Button(app, text="Generate Key", command=user_input)
botao.pack(pady=15)

# Start the window
app.mainloop()