import sqlite3
import tkinter as tk
from tkinter import messagebox

# --- Database Setup ---
conn = sqlite3.connect("prediksi_fakultas.db")
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS nilai (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    bio INTEGER,
    fis INTEGER,
    ing INTEGER,
    hasil TEXT
)
""")
conn.commit()

# --- Fungsi Prediksi ---
def prediksi_fakultas(bio, fis, ing):
    if bio > fis and bio > ing:
        return "Kedokteran"
    elif fis > bio and fis > ing:
        return "Teknik"
    else:
        return "Bahasa"

# --- Fungsi CRUD ---
def submit_data():
    try:
        bio = int(entry_bio.get())
        fis = int(entry_fis.get())
        ing = int(entry_ing.get())
    except ValueError:
        messagebox.showerror("Error", "Nilai harus berupa angka!")
        return

    hasil = prediksi_fakultas(bio, fis, ing)

    c.execute("INSERT INTO nilai (bio, fis, ing, hasil) VALUES (?, ?, ?, ?)",
              (bio, fis, ing, hasil))
    conn.commit()

    messagebox.showinfo("Hasil Prediksi", f"Program Studi: {hasil}")
    load_data()


def update_data():
    try:
        selected = int(entry_id.get())
        bio = int(entry_bio.get())
        fis = int(entry_fis.get())
        ing = int(entry_ing.get())
    except ValueError:
        messagebox.showerror("Error", "ID dan nilai harus berupa angka valid!")
        return

    hasil = prediksi_fakultas(bio, fis, ing)

    c.execute("UPDATE nilai SET bio=?, fis=?, ing=?, hasil=? WHERE id=?",
              (bio, fis, ing, hasil, selected))
    conn.commit()

    messagebox.showinfo("Update", "Data berhasil diupdate!")
    load_data()


def delete_data():
    try:
        selected = int(entry_id.get())
    except ValueError:
        messagebox.showerror("Error", "ID harus angka valid!")
        return

    c.execute("DELETE FROM nilai WHERE id=?", (selected,))
    conn.commit()

    messagebox.showinfo("Delete", "Data berhasil dihapus!")
    load_data()


# --- Load Data ke Listbox ---
def load_data():
    listbox.delete(0, tk.END)
    c.execute("SELECT * FROM nilai")
    for row in c.fetchall():
        listbox.insert(tk.END, row)


# --- GUI Tkinter ---
root = tk.Tk()
root.title("Prediksi Program Studi")
root.geometry("500x450")

# Input ID (untuk update/delete)
tk.Label(root, text="ID (untuk update/delete)").pack()
entry_id = tk.Entry(root)
entry_id.pack()

# Input nilai
label_bio = tk.Label(root, text="Nilai Biologi")
label_bio.pack()
entry_bio = tk.Entry(root)
entry_bio.pack()

label_fis = tk.Label(root, text="Nilai Fisika")
label_fis.pack()
entry_fis = tk.Entry(root)
entry_fis.pack()

label_ing = tk.Label(root, text="Nilai Inggris")
label_ing.pack()
entry_ing = tk.Entry(root)
entry_ing.pack()

# Button
btn_submit = tk.Button(root, text="Submit Nilai", command=submit_data)
btn_submit.pack(pady=5)

btn_update = tk.Button(root, text="Update Data", command=update_data)
btn_update.pack(pady=5)

btn_delete = tk.Button(root, text="Delete Data", command=delete_data)
btn_delete.pack(pady=5)

# Listbox untuk menampilkan data
tk.Label(root, text="Daftar Data").pack()
listbox = tk.Listbox(root, width=60)
listbox.pack()

load_data()
root.mainloop()