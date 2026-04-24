import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta

def predict_expiry():
    try:
        item = item_entry.get().strip()
        purchase_date = date_entry.get().strip()
        manual_category = category_var.get()

        if item == "":
            messagebox.showerror("Error", "Enter food item!")
            return

        # Convert date
        purchase = datetime.strptime(purchase_date, "%Y-%m-%d")

        # ---------------- AUTO DETECTION ---------------- #
        item_lower = item.lower()

        perishable_items = ["milk", "bread", "curd", "cheese", "paneer", "butter"]
        semi_items = ["apple", "banana", "tomato", "potato", "onion", "vegetable"]
        non_perishable_items = ["rice", "wheat", "pulses", "dal", "beans", "flour"]

        if item_lower in perishable_items:
            auto_days = 5
            detected_category = "Perishable"
        elif item_lower in semi_items:
            auto_days = 10
            detected_category = "Semi-Perishable"
        elif item_lower in non_perishable_items:
            auto_days = 30
            detected_category = "Non-Perishable"
        else:
            auto_days = None
            detected_category = "Unknown"

        # ---------------- FINAL DECISION ---------------- #
        if manual_category == "Auto Detect":
            if auto_days is not None:
                days = auto_days
            else:
                days = 7  # fallback
        else:
            if manual_category == "Perishable":
                days = 5
            elif manual_category == "Semi-Perishable":
                days = 10
            else:
                days = 30

        expiry_date = purchase + timedelta(days=days)
        today = datetime.today()

        # ---------------- DAYS LEFT ---------------- #
        days_left = (expiry_date - today).days

        if days_left < 0:
            days_left_text = f"Expired {-days_left} days ago"
        else:
            days_left_text = f"{days_left} days left"

        # ---------------- STATUS ---------------- #
        if today > expiry_date:
            status = "Expired ❌"
            color = "red"
        elif days_left <= 2:
            status = "Consume Soon ⚠️"
            color = "orange"
        else:
            status = "Fresh ✅"
            color = "green"

        result_label.config(
            text=f"Item: {item}\nCategory Used: {manual_category}\nDetected: {detected_category}\nExpiry Date: {expiry_date.date()}\nDays Left: {days_left_text}\nStatus: {status}",
            fg=color
        )

    except:
        messagebox.showerror("Error", "Enter date in YYYY-MM-DD format!")


# ---------------- GUI ---------------- #
root = tk.Tk()
root.title("Smart Food Expiry Predictor")
root.geometry("450x440")
root.config(bg="#fff8f0")

title = tk.Label(root, text="🥗 Food Expiry Predictor",
                 font=("Arial", 16, "bold"),
                 bg="#fff8f0", fg="#333")
title.pack(pady=15)

# Food item
tk.Label(root, text="Food Item", bg="#fff8f0").pack()
item_entry = tk.Entry(root)
item_entry.pack(pady=5)

# Category dropdown
tk.Label(root, text="Category Selection", bg="#fff8f0").pack()
category_var = tk.StringVar()
category_var.set("Auto Detect")

dropdown = tk.OptionMenu(root, category_var,
                         "Auto Detect",
                         "Perishable",
                         "Semi-Perishable",
                         "Non-Perishable")
dropdown.pack(pady=5)

# Date input
tk.Label(root, text="Purchase Date (YYYY-MM-DD)", bg="#fff8f0").pack()
date_entry = tk.Entry(root)
date_entry.pack(pady=5)

# Button
tk.Button(root, text="Predict Expiry", command=predict_expiry,
          bg="#ff7f50", fg="white").pack(pady=15)

# Result
result_label = tk.Label(root, text="", font=("Arial", 12, "bold"),
                        bg="#fff8f0", justify="center")
result_label.pack(pady=10)

root.mainloop()