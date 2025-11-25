import sqlite3
import tkinter as tk
from tkinter import messagebox

# --- Database Setup ---
conn = sqlite3.connect("prediksi_fakultas.db")
c = conn.cursor()

# Tambahkan kolom nama jika belum ada
try:
    c.execute("ALTER TABLE nilai ADD COLUMN nama TEXT")
except:
    pass

# Buat tabel jika belum ada
c.execute("""
CREATE TABLE IF NOT EXISTS nilai (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT,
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
        nama = entry_nama.get()
        bio = int(entry_bio.get())
        fis = int(entry_fis.get())
        ing = int(entry_ing.get())
    except ValueError:
        messagebox.showerror("Error", "Nilai harus berupa angka!")
        return

    hasil = prediksi_fakultas(bio, fis, ing)

    c.execute("INSERT INTO nilai (nama, bio, fis, ing, hasil) VALUES (?, ?, ?, ?, ?)",
              (nama, bio, fis, ing, hasil))
    conn.commit()

    messagebox.showinfo("Hasil Prediksi", f"Nama: {nama}\nProgram Studi: {hasil}")
    load_data()

def update_data():
    try:
        selected = int(entry_id.get())
        nama = entry_nama.get()
        bio = int(entry_bio.get())
        fis = int(entry_fis.get())
        ing = int(entry_ing.get())
    except ValueError:
        messagebox.showerror("Error", "ID dan nilai harus berupa angka valid!")
        return

    hasil = prediksi_fakultas(bio, fis, ing)

    c.execute("UPDATE nilai SET nama=?, bio=?, fis=?, ing=?, hasil=? WHERE id=?",
              (nama, bio, fis, ing, hasil, selected))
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
root.geometry("550x500")

# Input ID (untuk update/delete)
tk.Label(root, text="ID (untuk update/delete)").pack()
entry_id = tk.Entry(root)
entry_id.pack()

# Input Nama
tk.Label(root, text="Nama Siswa").pack()
entry_nama = tk.Entry(root)
entry_nama.pack()

# Input nilai
tk.Label(root, text="Nilai Biologi").pack()
entry_bio = tk.Entry(root)
entry_bio.pack()

tk.Label(root, text="Nilai Fisika").pack()
entry_fis = tk.Entry(root)
entry_fis.pack()

tk.Label(root, text="Nilai Inggris").pack()
entry_ing = tk.Entry(root)
entry_ing.pack()

# Tombol
tk.Button(root, text="Submit Nilai", command=submit_data).pack(pady=5)
tk.Button(root, text="Update Data", command=update_data).pack(pady=5)
tk.Button(root, text="Delete Data", command=delete_data).pack(pady=5)

# Listbox
tk.Label(root, text="Daftar Data").pack()
listbox = tk.Listbox(root, width=70)
listbox.pack()

load_data()
root.mainloop()
