# 1. MEMANGGIL BANTUAN (LIBRARY)
# Kita membutuhkan perpustakaan bawaan Python untuk hal acak (random) dan tipe huruf (string)
import random
import string

# 2. MEMBUAT FUNGSI (MESIN PEMBUAT PASSWORD)
def buat_password(panjang):
    # Menyediakan bahan-bahan password
    huruf_kecil = string.ascii_lowercase # berisi abcdefghijklmnopqrstuvwxyz
    huruf_besar = string.ascii_uppercase # berisi ABCDEFGHIJKLMNOPQRSTUVWXYZ
    angka = string.digits               # berisi 0123456789
    simbol = string.punctuation         # berisi !@#$%^&*()_+~ dll

    # Menggabungkan semua bahan menjadi satu wadah besar
    semua_bahan = huruf_kecil + huruf_besar + angka + simbol

    # Menyiapkan wadah kosong untuk nanti diisi password jadinya
    password_siap = ""

    # 3. LOOPING (PERULANGAN)
    # Ulangi proses pemilihan huruf sebanyak 'panjang' yang diminta user
    for i in range(panjang):
        # random.choice = ambil 1 karakter SECARA ACAK dari wadah 'semua_bahan'
        karakter_acak = random.choice(semua_bahan)
        
        # Masukkan karakter itu ke dalam wadah 'password_siap'
        password_siap += karakter_acak

    # Kirim hasilnya keluar dari fungsi
    return password_siap

# ==========================================
# 4. AREA UTAMA PROGRAM (DIEKSEKUSI PERTAMA KALI)
# ==========================================
print("=====================================")
print("   GENERATOR PASSWORD CYBER SECURITY  ")
print("=====================================")

# Minta input dari user (dan pastikan yang diketik adalah angka menggunakan int())
try:
    minta_panjang = int(input("Masukkan panjang password yang kamu inginkan (contoh: 16): "))
    
    # Logika keamanan dasar
    if minta_panjang < 6:
        print("Error: Terlalu pendek! Minimal 6 karakter untuk keamanan.")
    else:
        # Jalankan fungsi dan simpan hasilnya ke variabel 'hasil'
        hasil = buat_password(minta_panjang)
        
        # Tampilkan hasilnya
        print("\nBerhasil dibuat!")
        print(f"Password kamu: {hasil}")

# Jika user ketik huruf bukan angka
except ValueError:
    print("Error: Kamu harus memasukkan angka, bukan huruf!")