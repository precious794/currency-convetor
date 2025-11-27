import tkinter as tk
from tkinter import ttk, messagebox

# --- Currency Rates (you can update these) ---
rates = {
    "USD": 1.00,       # Base currency
    "EUR": 0.92,
    "GBP": 0.79,
    "ZAR": 18.45,
    "JPY": 150.10
}

def convert_currency():
    try:
        amount = float(amount_entry.get())
        from_curr = from_box.get()
        to_curr = to_box.get()

        if from_curr == "" or to_curr == "":
            messagebox.showwarning("Warning", "Please choose both currencies!")
            return

        # Convert
        usd_value = amount / rates[from_curr]     # convert to USD
        final_value = usd_value * rates[to_curr]  # from USD to target

        result_label.config(
            text=f"{amount} {from_curr} = {round(final_value, 2)} {to_curr}"
        )

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number!")

# ---------------- GUI ---------------- #

app = tk.Tk()
app.title("Currency Converter")
app.geometry("400x350")
app.config(bg="white")

title = tk.Label(app, text="Currency Converter", font=("Arial", 18, "bold"), bg="white")
title.pack(pady=10)

# Amount input
amount_entry = tk.Entry(app, font=("Arial", 14), width=20, justify="center")
amount_entry.pack(pady=10)

# From currency
from_box = ttk.Combobox(app, values=list(rates.keys()), state="readonly")
from_box.set("USD")
from_box.pack(pady=5)

# To currency
to_box = ttk.Combobox(app, values=list(rates.keys()), state="readonly")
to_box.set("ZAR")
to_box.pack(pady=5)

# Convert button
convert_btn = tk.Button(app, text="Convert", font=("Arial", 12), bg="#007bff", fg="white", width=20,
                        command=convert_currency)
convert_btn.pack(pady=10)

# Result label
result_label = tk.Label(app, text="", font=("Arial", 14), bg="white")
result_label.pack(pady=10)

app.mainloop()