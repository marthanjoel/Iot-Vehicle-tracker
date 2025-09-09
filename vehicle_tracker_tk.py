import tkinter as tk
from tkinter import Label
import random

# Mock data generator
def get_vehicle_data():
    vehicle_id = "VH-" + str(random.randint(100, 999))
    speed = random.randint(0, 120)          # km/h
    fuel = random.randint(10, 100)          # %
    location = f"{round(random.uniform(-1.5, 1.5), 3)}, {round(random.uniform(32.0, 33.0), 3)}"
    return f"Vehicle ID: {vehicle_id}\nSpeed: {speed} km/h\nFuel: {fuel}%\nLocation: {location}"

def update_dashboard():
    info = get_vehicle_data()
    vehicle_label.config(text=info)
    root.after(3000, update_dashboard)  # refresh every 3 seconds

# ---------------- GUI Setup ----------------
root = tk.Tk()
root.title("IoT Vehicle Tracker (Demo)")
root.configure(bg="lightgray")

title = Label(root, text="IoT Vehicle Tracker", font=("Arial", 20, "bold"), bg="lightgray", fg="blue")
title.pack(pady=10)

vehicle_label = Label(root, text="Fetching vehicle data...", font=("Arial", 16), bg="lightgray", fg="black", justify="left")
vehicle_label.pack(pady=20)

update_dashboard()
root.mainloop()
