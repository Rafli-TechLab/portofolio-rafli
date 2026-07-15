# ini adalah komentar di python (tidak akan dieksekusi)
# Kita akan belajar membuat variabel dan mencetaknya 

nama:"Rafli"
semester = 3
jurusan_impian= ["Webdev","Data Science","Machine Learning","Cyber Security"]

#perintah print () adalah cara untuk "berbicara" ke kita 
print(f"Halo! Nama saya Rafli")
print(f"Saya saat ini semester 3")

# Menggunakan logika if/else
if "Cyber Security" in jurusan_impian:
    print("Saya sangat tertarik dengan dunia Cyber Security!")
else:
    print("belum tertarik Cyber Security.")

# Membuat Fungsi sederhana
def hitung_semester_lalu(saat_ini):
    lalu= saat_ini - 1
    return lalu
print(f"Tahun lalu saya berada di semester {hitung_semester_lalu(semester)}.")

