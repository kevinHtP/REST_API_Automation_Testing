# 🚀 API Automation Testing - REST API (Reqres)

Proyek ini adalah portofolio pengujian otomatisasi API (Backend) menggunakan Python. Fokus utama dari proyek ini adalah melakukan validasi *endpoint* REST API, memeriksa *HTTP Status Code*, serta menguji ketahanan sistem terhadap *payload* data yang tidak lengkap (Negative Testing).

API yang diuji pada proyek ini adalah layanan API publik dari [Reqres.in](https://reqres.in/).

## 🛠️ Teknologi yang Digunakan
*   **Bahasa Pemrograman:** Python
*   **HTTP Library:** Requests
*   **Testing Framework:** Pytest
*   **Reporting:** pytest-html

## 📋 Skenario Pengujian (Test Cases)

### 🟢 Positive Testing
1.  **GET List Users:** Mengambil data pengguna pada halaman tertentu dan memvalidasi struktur respons JSON serta memastikan *Status Code* `200 OK`.
2.  **POST Create User:** Mengirim data pengguna baru (nama dan pekerjaan), memvalidasi bahwa sistem membuatkan ID unik, dan memastikan *Status Code* `201 Created`.

### 🔴 Negative Testing
3.  **POST Register (Missing Password):** Menguji respons sistem ketika pengguna mencoba mendaftar hanya menggunakan email tanpa *password*. 
    *   *Ekspektasi:* Sistem menolak dengan *Status Code* `400 Bad Request` dan pesan error "Missing password".
4.  **POST Register (Empty Payload):** Menguji respons sistem ketika dikirimkan data kosong.
    *   *Ekspektasi:* Sistem menolak dengan *Status Code* `400 Bad Request` dan pesan error yang sesuai, membuktikan bahwa server tidak *crash* (500 Internal Server Error).

## 🚀 Cara Menjalankan Project Secara Lokal

1.  Kloning repositori ini ke komputer Anda.
2.  Buka terminal dan arahkan ke direktori proyek.
3.  Install library yang dibutuhkan dengan menjalankan perintah berikut:
    ```bash
    pip install requests pytest pytest-html
    ```
4.  Jalankan eksekusi pengujian beserta pembuatan laporan HTML otomatis:
    ```bash
    pytest test_api.py -s -v --html=report_api.html --self-contained-html
    ```

## 📊 Contoh Laporan (Reporting)
Framework Pytest dalam proyek ini telah dikonfigurasi untuk secara otomatis menghasilkan laporan pengujian (Test Report) dalam bentuk file HTML. File `report_api.html` dapat dibuka di *browser* apa pun untuk melihat detail kelulusan skenario tes.

*(Tambahkan screenshot atau gambar dari file report_api.html milikmu di sini agar perekrut bisa langsung melihat hasilnya)*
