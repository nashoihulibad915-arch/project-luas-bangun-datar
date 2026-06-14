import tkinter as tk
from tkinter import ttk, messagebox
import math

# Fungsi untuk mengubah label & menampilkan/menyembunyikan input sesuai bangun datar
def ubah_input(event=None):
    bangun = combo.get()

    # Tampilkan semua input dulu (posisi tetap karena pakai grid)
    label1.grid(row=2, column=0, padx=5, pady=5, sticky="e")
    entry1.grid(row=2, column=1, padx=5, pady=5)
    label2.grid(row=3, column=0, padx=5, pady=5, sticky="e")
    entry2.grid(row=3, column=1, padx=5, pady=5)
    label3.grid(row=4, column=0, padx=5, pady=5, sticky="e")
    entry3.grid(row=4, column=1, padx=5, pady=5)

    # Reset isi entry
    entry1.delete(0, tk.END)
    entry2.delete(0, tk.END)
    entry3.delete(0, tk.END)

    if bangun == "Persegi":
        label1.config(text="Sisi")
        label2.grid_remove()
        entry2.grid_remove()
        label3.grid_remove()
        entry3.grid_remove()

    elif bangun == "Lingkaran":
        label1.config(text="Jari-jari")
        label2.grid_remove()
        entry2.grid_remove()
        label3.grid_remove()
        entry3.grid_remove()

    elif bangun == "Segitiga":
        label1.config(text="Alas")
        label2.config(text="Tinggi")
        label3.grid_remove()
        entry3.grid_remove()

    elif bangun == "Persegi Panjang":
        label1.config(text="Panjang")
        label2.config(text="Lebar")
        label3.grid_remove()
        entry3.grid_remove()

    elif bangun == "Trapesium":
        label1.config(text="Sisi Atas")
        label2.config(text="Sisi Bawah")
        label3.config(text="Tinggi")

    hasil_label.config(text="Luas = ")


# Fungsi menghitung luas
def hitung():
    bangun = combo.get()

    if bangun == "":
        messagebox.showerror("Error", "Pilih bangun datar terlebih dahulu!")
        return

    try:
        if bangun == "Persegi":
            sisi = float(entry1.get())
            hasil = sisi * sisi

        elif bangun == "Lingkaran":
            jari = float(entry1.get())
            hasil = math.pi * jari * jari

        elif bangun == "Segitiga":
            alas = float(entry1.get())
            tinggi = float(entry2.get())
            hasil = 0.5 * alas * tinggi

        elif bangun == "Persegi Panjang":
            panjang = float(entry1.get())
            lebar = float(entry2.get())
            hasil = panjang * lebar

        elif bangun == "Trapesium":
            sisi_atas = float(entry1.get())
            sisi_bawah = float(entry2.get())
            tinggi = float(entry3.get())
            hasil = 0.5 * (sisi_atas + sisi_bawah) * tinggi

        hasil_label.config(text=f"Luas = {hasil:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Masukkan angka yang valid!")


# Membuat jendela utama
root = tk.Tk()
root.title("Program Menghitung Luas Bangun Datar")
root.geometry("400x400")
root.resizable(False, False)

# Judul
judul = tk.Label(root, text="PROGRAM LUAS BANGUN DATAR", font=("Arial", 14, "bold"))
judul.grid(row=0, column=0, columnspan=2, pady=15)

# Dropdown pilihan
tk.Label(root, text="Pilih Bangun Datar").grid(row=1, column=0, padx=5, pady=5, sticky="e")
combo = ttk.Combobox(
    root,
    values=["Persegi", "Lingkaran", "Segitiga", "Persegi Panjang", "Trapesium"],
    state="readonly"
)
combo.grid(row=1, column=1, padx=5, pady=5)
combo.bind("<<ComboboxSelected>>", ubah_input)

# Input 1, 2, 3 (posisi tetap di baris 2, 3, 4)
label1 = tk.Label(root, text="Input 1")
entry1 = tk.Entry(root)

label2 = tk.Label(root, text="Input 2")
entry2 = tk.Entry(root)

label3 = tk.Label(root, text="Input 3")
entry3 = tk.Entry(root)

# Sembunyikan input di awal sebelum bangun dipilih
label1.grid_remove()
entry1.grid_remove()
label2.grid_remove()
entry2.grid_remove()
label3.grid_remove()
entry3.grid_remove()

# Tombol hitung (selalu di baris 5)
btn = tk.Button(root, text="Hitung Luas", command=hitung, width=15)
btn.grid(row=5, column=0, columnspan=2, pady=15)

# Hasil (selalu di baris 6)
hasil_label = tk.Label(root, text="Luas = ", font=("Arial", 12, "bold"))
hasil_label.grid(row=6, column=0, columnspan=2, pady=10)

# Menjalankan program
root.mainloop()