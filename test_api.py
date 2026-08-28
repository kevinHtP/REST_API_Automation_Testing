import requests
import pytest

# Base URL dari API yang akan diuji
BASE_URL = "https://reqres.in/api"

def test_get_daftar_pengguna():
    print("\n1. Mengirim permintaan GET ke server...")
    # Endpoint '/users?page=2' untuk mengambil data user di halaman 2
    response = requests.get(f"{BASE_URL}/users?page=2")
    
    # Mengubah respons server menjadi format JSON (dictionary di Python)
    data = response.json()

    print("2. Melakukan Validasi (Assertion)...")
    # Validasi 1: Status Code harus 200 (OK)
    assert response.status_code == 200
    
    # Validasi 2: Memastikan data tidak kosong
    assert len(data['data']) > 0
    
    # Validasi 3: Memastikan halaman yang dikembalikan benar halaman 2
    assert data['page'] == 2
    
    print("✅ TEST GET BERHASIL: Data pengguna berhasil ditarik!")

def test_post_buat_pengguna_baru():
    print("\n1. Menyiapkan data pendaftaran...")
    payload = {
        "name": "Budi QA Engineer",
        "job": "Automation Tester"
    }

    print("2. Mengirim permintaan POST ke server...")
    response = requests.post(f"{BASE_URL}/users", json=payload)
    data = response.json()

    print("3. Melakukan Validasi (Assertion)...")
    # Validasi 1: Status Code harus 201 (Created/Berhasil Dibuat)
    assert response.status_code == 201
    
    # Validasi 2: Nama yang tersimpan di server harus sama dengan yang kita kirim
    assert data['name'] == "Budi QA Engineer"
    
    # Validasi 3: Server harus memberikan ID unik untuk user baru ini
    assert 'id' in data
    
    print(f"✅ TEST POST BERHASIL: User baru terdaftar dengan ID {data['id']}")
    
def test_post_registrasi_tanpa_password():
    print("\n1. Menyiapkan data registrasi yang TIDAK LENGKAP (hanya email)...")
    # Kita sengaja TIDAK memasukkan password
    payload_salah = {
        "email": "sydney@fife"
    }

    print("2. Mengirim permintaan POST ke server...")
    response = requests.post(f"{BASE_URL}/register", json=payload_salah)
    data = response.json()

    print("3. Melakukan Validasi Error (Assertion)...")
    # Validasi 1: Status Code HARUS 400 (Bad Request), bukan 200 atau 201
    assert response.status_code == 400
    
    # Validasi 2: Memastikan server memberikan pesan error yang jelas
    assert 'error' in data
    assert data['error'] == "Missing password"
    
    print(f"✅ NEGATIVE TEST BERHASIL: Server menolak pendaftaran dan merespons: '{data['error']}'")

def test_post_registrasi_data_kosong():
    print("\n1. Menyiapkan data registrasi KOSONG...")
    # Mengirim kurung kurawal kosong
    payload_kosong = {}

    print("2. Mengirim permintaan POST ke server...")
    response = requests.post(f"{BASE_URL}/register", json=payload_kosong)
    data = response.json()

    print("3. Melakukan Validasi Error (Assertion)...")
    # Validasi 1: Status Code HARUS 400 (Bad Request)
    assert response.status_code == 400
    
    # Validasi 2: Memastikan server memberikan pesan error
    assert 'error' in data
    assert data['error'] == "Missing email or username"
    
    print(f"✅ NEGATIVE TEST BERHASIL: Server menolak data kosong dan merespons: '{data['error']}'")