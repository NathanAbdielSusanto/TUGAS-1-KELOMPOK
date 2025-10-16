# JWT Marketplace API

Proyek ini adalah RESTful API berbasis **FastAPI** dengan autentikasi **JWT (JSON Web Token)** yang digunakan untuk mengelola pengguna, produk, dan transaksi sederhana di marketplace.

---

## Cara Setup Environment & Menjalankan Server

### 1️⃣ Clone Repository
```bash
git clone https://github.com/NathanAbdielSusanto/TUGAS-1-KELOMPOK.git
cd TUGAS-1-KELOMPOK

## Buat Virtual Environment
python -m venv venv

## Aktifkan Virtual Environment
venv\Scripts\activate

## Install Dependencies
pip install -r requirements.txt

## Buat file .env

Di root folder, buat file .env:

JWT_SECRET=supersecretkey
PORT=3000

## Jalankan Server
uvicorn main:app --reload --port 3000

## Variabel Environment
Nama Variabel	Keterangan
JWT_SECRET	Secret key untuk JWT
PORT	Port server FastAPI (default: 3000)

## Daftar Endpoint
Endpoint	Method	Deskripsi	Request Body	Response (contoh)
/health	GET	Cek status server	—	{ "status": "ok" }
/items	GET	Ambil daftar item (publik)	—	{ "items":[{"id":1,"name":"Laptop","price":12500000}, ...]}
/auth/login	POST	Login dan dapatkan JWT token	{ "email":"user1@example.com","password":"pass123" }	{ "access_token":"<token>", "refresh_token":"<token>" }
/auth/refresh	POST	Refresh token menggunakan refresh token	Header: Authorization: Bearer <refresh_token>	{ "access_token":"<token>", "refresh_token":"<token>" }
/profile	PUT	Update profil (hanya admin)	{ "name":"Admin Updated","email":"admin_new@example.com" }	{ "message":"Profile updated","profile":{...}}

⚠️ Endpoint /profile hanya bisa diakses oleh user dengan role admin.

## Contoh Pengujian cURL
Login
curl -X POST http://127.0.0.1:3000/auth/login \
-H "Content-Type: application/json" \
-d '{"email":"user1@example.com","password":"pass123"}'

Refresh Token
curl -X POST http://127.0.0.1:3000/auth/refresh \
-H "Authorization: Bearer <refresh_token>"

Get Items (Publik)
curl http://127.0.0.1:3000/items

Update Profil (Admin)
curl -X PUT http://127.0.0.1:3000/profile \
-H "Authorization: Bearer <admin_access_token>" \
-H "Content-Type: application/json" \
-d '{"name":"Admin Updated","email":"admin_new@example.com"}'