# Panduan Lengkap: Twitter/X Data Crawler Desktop

## Deskripsi
Aplikasi desktop Windows untuk mengumpulkan data dari Twitter/X (X formerly known as Twitter) menggunakan tweet-harvest. Dikonversi dari notebook Google Colab ke bentuk aplikasi desktop yang user-friendly.

## Fitur Utama
- GUI (Graphical User Interface) yang mudah digunakan
- Input token yang aman (tidak tampil di layar)
- Pengaturan jumlah tweet yang akan dikumpulkan
- Anonimisasi username untuk keperluan penelitian
- Preview data hasil crawling
- Output dalam format CSV untuk analisis lebih lanjut

## Persyaratan Sistem
- Windows 7 atau lebih baru
- RAM minimal 2GB
- Ruang kosong di hard disk minimal 500MB

## Persiapan Awal (Harus Dilakukan)
Sebelum menggunakan aplikasi, kamu harus menginstal dua hal berikut:

### 1. Instal Python 3.7+
1. Buka browser dan kunjungi: https://www.python.org/
2. Klik tombol "Download Python 3.x.x" (pilih versi terbaru)
3. Jalankan file installer yang sudah didownload
4. **PENTING!** Saat installer muncul, centang opsi "Add Python to PATH"
5. Klik "Install Now" dan tunggu sampai selesai

### 2. Instal Node.js
1. Buka browser dan kunjungi: https://nodejs.org/
2. Klik tombol "Recommended For Most Users" (versi LTS)
3. Jalankan file installer yang didownload
4. Ikuti langkah-langkah installer dengan setting default
5. Tunggu sampai proses instalasi selesai

## Instalasi Aplikasi

### Opsi 1: Menggunakan File Batch (Disarankan untuk pemula)
1. Download semua file dari repository ke satu folder
2. Buka folder tersebut di File Explorer
3. Klik dua kali pada file `install_and_run.bat`
4. Tunggu sampai proses selesai (mungkin memakan waktu 2-5 menit)
5. Aplikasi akan otomatis terbuka

### Opsi 2: Manual melalui Command Prompt
1. Buka Command Prompt (cmd) sebagai administrator
2. Navigasi ke folder tempat kamu menyimpan file aplikasi
3. Ketik perintah: `python setup_deps.py`
4. Tunggu sampai proses instalasi selesai
5. Ketik perintah: `python twitter_crawler_app.py`

## Cara Mendapatkan Auth Token (Langkah Wajib!)
Auth token adalah kunci untuk mengakses data Twitter/X. Berikut cara mendapatkannya:

1. Buka browser dan login ke akun Twitter/X kamu di https://twitter.com
2. Setelah login, tekan tombol **F12** di keyboard (untuk membuka Developer Tools)
3. Klik tab **"Application"** (di Chrome/Edge) atau **"Storage"** (di Firefox)
4. Di sisi kiri, cari dan klik **"Cookies"** lalu pilih **"https://twitter.com"**
5. Di kolom sebelah kanan, cari baris dengan nama **"auth_token"**
6. Klik baris tersebut dan salin nilai (value) yang muncul (ini adalah token kamu)
7. **CATATAN**: Jaga kerahasiaan token ini, jangan dishare ke orang lain

## Cara Menggunakan Aplikasi

### 1. Tampilan Utama
Saat aplikasi terbuka, kamu akan melihat form dengan field-field berikut:

- **Auth Token**: Masukkan token yang sudah kamu dapatkan (karakter tidak terlihat = aman ✓)
- **Search Keyword**: Masukkan kata kunci pencarian (lihat contoh di bawah)
- **Tweet Limit**: Jumlah maksimal tweet yang ingin dikumpulkan
- **Output Directory**: Folder untuk menyimpan hasil (bisa diubah dengan Browse)
- **Anonymize usernames**: Centang jika ingin anonimisasi username (untuk penelitian)

### 2. Format Search Keyword
Contoh-contoh search keyword yang bisa digunakan:

**Pencarian dasar:**
- `piala dunia` - mencari tweets dengan kata "piala dunia"
- `"piala dunia u-20"` - mencari frasa lengkap dengan tanda kutip
- `#python OR #javascript` - mencari tweets dengan salah satu hashtag
- `from:username` - mencari tweets dari akun tertentu

**Pencarian lanjutan:**
- `piala dunia lang:id` - hanya tweets dalam bahasa Indonesia
- `piala dunia since:2023-01-01 until:2023-12-31` - tweets dalam rentang waktu tertentu
- `piala dunia -RT` - tweets tanpa retweet
- `(piala dunia) AND (u-20 OR indonesia)` - kombinasi dengan logika AND/OR

### 3. Langkah-langkah Penggunaan
1. Isi field **Auth Token** dengan token yang sudah kamu dapatkan
2. Isi field **Search Keyword** dengan kata kunci pencarianmu
3. Atur **Tweet Limit** (disarankan 50-500 untuk awal, maksimal 2000)
4. Atur **Output Directory** jika ingin menyimpan di folder tertentu
5. Centang **"Anonymize usernames"** jika digunakan untuk penelitian
6. Klik tombol **"Start Crawling"**
7. Tunggu proses selesai dan lihat preview hasilnya
8. File CSV hasil akan disimpan di folder yang ditentukan

## Troubleshooting (Permasalahan Umum)

### 1. Error "Node.js not found" atau "npm is not recognized"
- Pastikan Node.js benar-benar terinstal
- Restart komputer setelah instalasi Node.js
- Pastikan saat instalasi, opsi "Add to PATH" dicentang

### 2. Error "Python is not recognized"
- Pastikan Python terinstal dengan opsi "Add Python to PATH"
- Restart Command Prompt setelah instalasi Python
- Coba instal ulang Python dan centang opsi "Add Python to PATH"

### 3. Token tidak berfungsi / Auth error
- Token mungkin sudah expired, coba ambil token baru
- Pastikan kamu tetap login ke akun Twitter/X saat menggunakan token
- Jangan menggunakan token dari akun lain (hanya gunakan token sendiri)

### 4. Rate Limit / Crawling terhenti
- Kurangi jumlah tweet limit
- Gunakan rentang waktu pencarian yang lebih spesifik
- Tunggu beberapa jam sebelum mencoba kembali

## Catatan Penting

### Penggunaan Akademik
- Tool ini dirancang untuk keperluan akademik dan riset
- Pastikan penelitianmu memiliki ethical clearance jika perlu
- Cite sumber data dengan benar dalam publikasi akademik
- Gunakan fitur "Anonymize usernames" untuk menjaga privasi

### Etika dan Hukum
- Gunakan data hanya untuk keperluan legal
- Hormati aturan dan terms of service Twitter/X
- Jangan menyebarluaskan data pribadi yang sensitif
- Jangan menggunakan data untuk kejahatan atau hal negatif

### Keamanan
- Jangan share auth token kamu ke orang lain
- Jangan publish token dalam kode/analisis publik
- Simpan token dengan aman dan hapus setelah selesai digunakan

## File-file dalam Aplikasi
- `twitter_crawler_app.py` - Aplikasi utama
- `setup_deps.py` - Instalasi dependencies
- `build_app.py` - Skrip untuk membuat executable
- `requirements.txt` - Daftar dependencies Python
- `setup.bat`, `run_app.bat`, `install_and_run.bat` - File batch untuk kemudahan penggunaan
- `README.md` - Dokumentasi ini

## Dukungan dan Bantuan
Jika mengalami masalah atau memiliki pertanyaan:
1. Pastikan sudah mengikuti semua langkah instalasi dengan benar
2. Cek kembali apakah Python dan Node.js sudah benar-benar terinstal
3. Pastikan auth token yang digunakan valid dan belum expired
4. Coba restart komputer dan ulangi proses dari awal

## Penutup
Aplikasi ini dirancang untuk membantu mahasiswa dan peneliti dalam mengumpulkan dataset Twitter/X untuk keperluan akademik. Gunakan dengan bijak dan sesuai dengan etika penelitian. Semoga membantu dalam penelitian dan analisis data kamu!

---
*Versi Aplikasi: 1.0*  
*Optimized for academic use*  
*Last updated: 2025*