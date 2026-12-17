
import tkinter as tk
from tkinter import messagebox
import requests

BASE_URL = "http://127.0.0.1:8000"

def fetch_stations():
    try:
        resp = requests.get(f"{BASE_URL}/generic/stations")
        resp.raise_for_status()
        stations = resp.json()
        text.delete("1.0", tk.END)
        for s in stations:
            text.insert(tk.END, f"ID:{s['id']} {s['name']} -> {s['bikesList']}\n")
    except Exception as e:
        messagebox.showerror("Błąd", str(e))

def rent_bike():
    try:
        origin = int(origin_entry.get())
        dest = int(dest_entry.get())
        bike = int(bike_entry.get())
        payload = {"origin_station_id": origin, "destination_station_id": dest, "bike_number": bike}
        resp = requests.post(f"{BASE_URL}/generic/rents", json=payload)
        if resp.status_code == 201:
            messagebox.showinfo("OK", f"Wypożyczono! ID={resp.json()['rent_id']}")
        else:
            messagebox.showerror("Błąd", resp.text)
    except Exception as e:
        messagebox.showerror("Błąd", str(e))

def get_rent():
    try:
        rent_id = int(rent_entry.get())
        resp = requests.get(f"{BASE_URL}/generic/rent/{rent_id}")
        if resp.status_code == 200:
            text.delete("1.0", tk.END)
            text.insert(tk.END, str(resp.json()))
        else:
            messagebox.showinfo("Info", "Nie znaleziono wypożyczenia.")
    except Exception as e:
        messagebox.showerror("Błąd", str(e))

# --- GUI ---
root = tk.Tk()
root.title("Bike Client")

tk.Button(root, text="Pobierz stacje", command=fetch_stations).pack(pady=5)

frm = tk.Frame(root)
frm.pack(pady=5)
tk.Label(frm, text="Origin").grid(row=0, column=0)
origin_entry = tk.Entry(frm, width=5); origin_entry.grid(row=0, column=1)
tk.Label(frm, text="Dest").grid(row=0, column=2)
dest_entry = tk.Entry(frm, width=5); dest_entry.grid(row=0, column=3)
tk.Label(frm, text="Bike").grid(row=0, column=4)
bike_entry = tk.Entry(frm, width=5); bike_entry.grid(row=0, column=5)
tk.Button(frm, text="Wypożycz", command=rent_bike).grid(row=0, column=6, padx=5)

frm2 = tk.Frame(root)
frm2.pack(pady=5)
tk.Label(frm2, text="Rent ID").grid(row=0, column=0)
rent_entry = tk.Entry(frm2, width=5); rent_entry.grid(row=0, column=1)
tk.Button(frm2, text="Pobierz wypożyczenie", command=get_rent).grid(row=0, column=2, padx=5)

text = tk.Text(root, height=15, width=60)
text.pack(pady=10)

root.mainloop()
