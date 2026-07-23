import requests
from bs4 import BeautifulSoup
import csv

# 1. TARGET WEBSITE
url = "http://quotes.toscrape.com/"
print(f"Sedang menghubungi {url}...")

# 2. ASISTEN MENGAMBIL DATA (Requests)
# User-Agent adalah cara kita menyamar agar website mengira kita adalah browser Chrome asli, bukan bot Python
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}
response = requests.get(url, headers=headers)

# 3. KACAMATA PEMBACA (BeautifulSoup)
# Menyuruh BeautifulSoup membaca teks HTML yang didapat dari asisten tadi
soup = BeautifulSoup(response.text, 'html.parser')

# 4. MENYARING DATA
# Klik kanan di website quotes.toscrape.com, inspect, kamu akan lihat kutipan ada di tag <span class="text">
kutipan_elemen = soup.find_all('span', class_='text')
penulis_elemen = soup.find_all('small', class_='author')

# 5. MENYIAPKAN FILE EXCEL (CSV)
file_csv = open('data_kutipan.csv', mode='w', newline='', encoding='utf-8')
penulis_csv = csv.writer(file_csv)
penulis_csv.writerow(['Penulis', 'Kutipan']) # Membuat header kolom

print("Menyimpan data...")

# 6. LOOPING UNTUK MENGAMBIL SATU PER SATU
for i in range(len(kutipan_elemen)):
    kutipan = kutipan_elemen[i].text
    penulis = penulis_elemen[i].text
    
    # Mencetak di terminal
    print(f"{i+1}. {penulis}: {kutipan}")
    
    # Menyimpan ke file CSV
    penulis_csv.writerow([penulis, kutipan])

# Menutup file setelah selesai
file_csv.close()
print("\nSelesai! Data telah disimpan ke file 'data_kutipan.csv'")
