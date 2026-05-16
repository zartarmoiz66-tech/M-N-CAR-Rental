import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

# 1. DATA STORAGE
car_data = {
    "BMW M4": 15000,
    "Porsche 911": 25000,
    "Ferrari F8": 45000,
    "Lamborghini Huracan": 50000
}


def update_rate_label(*args):
    """Updates the visible rate when a car is selected"""
    selected = car_var.get()
    rate = car_data[selected]
    lbl_rate.config(text=f"Rate: Rs. {rate} per day", fg="blue")


def calculate_and_save():
    try:
        selected_car = car_var.get()
        days = int(entry_days.get())

        price_per_day = car_data[selected_car]
        total_cost = days * price_per_day

        # Breakdown message
        message_text = (f"Car: {selected_car}\n"
                        f"Rate: Rs. {price_per_day}/day\n"
                        f"Duration: {days} days\n"
                        f"---------------------------\n"
                        f"TOTAL COST: Rs. {total_cost}")

        messagebox.showinfo("Rental Receipt", message_text)

        # Save to file
        with open("rental_records.txt", "a") as file:
            file.write(f"Car: {selected_car} | Days: {days} | Total: Rs. {total_cost}\n")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number of days.")


# 2. GUI SETUP
root = tk.Tk()
root.title("SY AI&DS - Luxury Rental")
root.geometry("400x400")

# Heading
tk.Label(root, text="M-N CAR RENTAL", font=("Arial", 16, "bold")).pack(pady=10)

# Dropdown Logic
tk.Label(root, text="Select Luxury Car:").pack(pady=5)
car_var = tk.StringVar()
car_var.trace("w", update_rate_label)  # This 'watches' for changes

car_dropdown = ttk.Combobox(root, textvariable=car_var, values=list(car_data.keys()), state="readonly")
car_dropdown.pack()

# Visible Rate Label (Changes based on selection)
lbl_rate = tk.Label(root, text="Select a car to see the rate", font=("Arial", 10, "italic"))
lbl_rate.pack(pady=5)

# Entry for Days
tk.Label(root, text="Enter Number of Days:").pack(pady=10)
entry_days = tk.Entry(root)
entry_days.pack()

# Calculate Button
btn_calc = tk.Button(root, text="Calculate & Save Receipt",
                     bg="black", fg="white", font=("Arial", 10, "bold"),
                     command=calculate_and_save)
btn_calc.pack(pady=30)

# Initialize the rate for the default selection
car_dropdown.current(0)
update_rate_label()

root.mainloop()