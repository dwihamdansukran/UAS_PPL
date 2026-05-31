# SIMINVENT BEM FMIPA USK

**Sistem Informasi Inventaris dan Peminjaman Barang BEM FMIPA USK**

Aplikasi web production-ready berbasis Django untuk mengelola inventaris barang, mendata ketersediaan, serta melacak status peminjaman barang secara digital di lingkungan BEM FMIPA USK. Aplikasi ini menggunakan antarmuka modern yang terinspirasi dari BMW M Design System (Minimalis, Profesional, Dark Mode) untuk pengalaman pengguna yang maksimal.

## Fitur Utama

### 1. Halaman Publik
- **Landing Page**: Menampilkan statistik ketersediaan barang secara realtime.
- **Katalog Inventaris**: Daftar barang lengkap dengan fitur pencarian dan filter berdasarkan kategori.
- **Detail Barang**: Informasi detail barang, kondisi, stok, dan riwayat peminjaman terbaru.
- **Form Peminjaman**: Memungkinkan mahasiswa untuk mencatat permohonan peminjaman secara langsung.
- **Halaman Tentang**: Profil BEM FMIPA USK.

### 2. Dashboard Admin
- **Ringkasan Statistik**: Overview jumlah kategori, total barang, dan permohonan peminjaman yang *pending*.
- **Manajemen Kategori (CRUD)**: Menambah, mengubah, atau menghapus kategori barang (mis. Elektronik, Furnitur, ATK).
- **Manajemen Barang (CRUD)**: Kelola data inventaris beserta stok, kondisi, ketersediaan, dan unggah foto barang.
- **Manajemen Peminjaman**: Sistem persetujuan (*Approve* / *Reject*) dan pengembalian (*Return*) yang secara otomatis memengaruhi status stok barang terkait.
- **Tampilan Dark Mode BMW M**: Antarmuka dashboard admin yang terlihat elegan, premium, dan futuristik.

## Teknologi yang Digunakan
- **Backend:** Django 5 (Python 3)
- **Frontend:** HTML5, CSS3, Bootstrap 5 (Customized), JavaScript
- **Database:** SQLite3
- **Authentication:** Sistem login/logout bawaan Django
- **Desain UI/UX:** BMW M Design System

---

## Panduan Instalasi (Development)

Berikut adalah langkah-langkah untuk menjalankan project ini di komputer lokal Anda.

### Persyaratan Sistem
- **Python 3.9** atau versi lebih baru.
- Library `Pillow` untuk manajemen *ImageField* Django.

### Langkah-langkah
1. **Clone atau Ekstrak Repository**
   Pastikan Anda berada di direktori project `d:\Kuliah\UAS` atau path di mana Anda menyimpan kode.

2. **Buat dan Aktifkan Virtual Environment** (Sangat disarankan)
   ```bash
   python -m venv venv
   
   # Untuk Windows:
   venv\Scripts\activate
   # Untuk Mac/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   Aplikasi ini membutuhkan Django dan Pillow. Jika Anda belum memiliki `requirements.txt`, Anda dapat menginstalnya secara manual:
   ```bash
   pip install django pillow
   ```

4. **Inisialisasi Database (Otomatis)**
   Aplikasi ini telah dilengkapi dengan script khusus untuk mempermudah migrasi awal dan pembuatan data percontohan (seeding data).
   
   Pertama, jalankan server Django lokal:
   ```bash
   python manage.py runserver
   ```
   
   Kemudian, buka URL berikut di browser Anda:
   **[http://127.0.0.1:8000/seed/](http://127.0.0.1:8000/seed/)**
   
   Endpoint ini secara otomatis akan:
   - Menjalankan `makemigrations` dan `migrate`
   - Membuat akun **Superuser** (Username: `admin`, Password: `admin123`)
   - Mengisi database dengan beberapa kategori (Elektronik, Furnitur, ATK)
   - Memasukkan data dummy untuk inventaris percontohan.

5. **Akses Aplikasi**
   Setelah melakukan seeding, silakan akses aplikasi melalui link berikut:
   - **Halaman Publik:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
   - **Login Admin:** [http://127.0.0.1:8000/login/](http://127.0.0.1:8000/login/)
   - **Dashboard Admin:** [http://127.0.0.1:8000/dashboard/](http://127.0.0.1:8000/dashboard/)
   - **Django Default Admin:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## Panduan Penggunaan

1. **Memasukkan Data Barang Baru:**
   - Login dengan username: `admin` dan password: `admin123`.
   - Di dashboard, klik menu **Barang** > **Tambah Barang Baru**.
   - Isi detail, unggah foto barang, dan pilih kategori. Simpan.

2. **Proses Peminjaman Barang:**
   - *User/Mahasiswa* membuka halaman **Peminjaman** di antarmuka publik dan mengisi form peminjaman barang.
   - Peminjaman akan masuk dalam status **PENDING**.
   - *Admin* masuk ke Dashboard dan membuka menu **Peminjaman**.
   - Admin mengeklik tombol **APPROVE** (Setujui) atau **REJECT** (Tolak). Jika disetujui, status barang akan otomatis berubah menjadi "Dipinjam".
   - Setelah barang dikembalikan, Admin menekan tombol **KEMBALIKAN** (Return) dan status barang otomatis kembali menjadi "Tersedia".

3. **Kustomisasi Tampilan & Desain:**
   - Jika Anda ingin mengubah warna tema (Design Token), Anda hanya perlu menyesuaikan CSS Variables di dalam file `static/css/style.css` pada bagian `:root`.
