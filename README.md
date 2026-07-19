# Foto Kita Blur Trend (Peace Gesture Blur Effect)

Proyek ini adalah implementasi Python yang mendeteksi pose tangan **Peace Sign (V Sign)** menggunakan webcam secara real-time. Ketika pose ini terdeteksi, layar akan otomatis menjadi blur (Gaussian Blur) dan memunculkan partikel hati (love) yang melayang ke atas, meniru tren filter foto populer di media sosial (seperti TikTok's "Foto Kita" Blur Trend).

---

## 🚀 Fitur Utama

- **Deteksi Pose Real-time**: Menggunakan pustaka **MediaPipe Hands** untuk melacak landmark tangan dengan latensi rendah.
- **Efek Blur Sinematik**: Menerapkan efek Gaussian Blur secara dinamis saat pose peace terdeteksi.
- **Partikel Hati Melayang**: Partikel hati dengan variasi ukuran, kecepatan, dan warna pink/merah yang muncul secara acak dan melayang ke atas.
- **Indikator Status**: Menampilkan status di layar (`STATUS: BLURRED` atau `STATUS: CLEAR`).
- **Antarmuka Responsif**: Mendukung deteksi cepat pada resolusi kamera HD (1280x720).

---

## 🛠️ Prasyarat Sistem

Sebelum memulai, pastikan perangkat Anda memenuhi persyaratan berikut:
- **Python**: Versi `3.8` hingga `3.11` (Proyek ini dikembangkan dan berjalan stabil menggunakan Python `3.11.7`).
- **Versi Pustaka Utama**:
  - `opencv-python==5.0.0.93`
  - `mediapipe==0.10.14`
  - `numpy==2.4.6`
- **Webcam**: Webcam bawaan laptop atau kamera eksternal USB.

---

## 📦 Panduan Instalasi

Ikuti langkah-langkah di bawah ini untuk memasang dan menjalankan program di komputer Anda:

### 1. Persiapan Folder / Kloning Repository
Pastikan Anda berada di direktori proyek ini pada Terminal atau Command Prompt (CMD):
```bash
cd foto-kita-blur-trend
```

### 2. Membuat Virtual Environment (Disarankan)
Membuat virtual environment bertujuan agar pustaka yang dipasang tidak bertabrakan dengan proyek Python lainnya di komputer Anda.

**Untuk Windows (PowerShell/CMD):**
```powershell
python -m venv .venv
```

Setelah berhasil dibuat, aktifkan virtual environment tersebut:
- **PowerShell**:
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
- **CMD / Command Prompt**:
  ```cmd
  .venv\Scripts\activate.bat
  ```

*Catatan: Jika virtual environment aktif, Anda akan melihat tanda `(.venv)` di awal baris perintah terminal Anda.*

### 3. Menginstal Dependensi
Pasang semua modul Python yang diperlukan menggunakan file [requirements.txt](file:///d:/Projects/Foto Kita Blur Trend/requirements.txt):
```bash
pip install -r requirements.txt
```

---

## 🎮 Cara Menjalankan Program

Setelah seluruh proses instalasi selesai, jalankan perintah berikut untuk memulai aplikasi:

```bash
python kode.py
```

### Panduan Penggunaan:
1. Aplikasi akan membuka jendela kamera baru berjudul **"Peace Gesture Blur"**.
2. Angkat tangan Anda ke arah kamera dan buat **pose Peace** (jari telunjuk dan jari tengah terbuka tegak ke atas, sedangkan jari manis dan kelingking ditekuk ke bawah).
3. Layar Anda akan menjadi blur seketika dan partikel hati akan melayang dari bawah ke atas.
4. Turunkan tangan Anda atau ubah posenya kembali normal untuk mengembalikan layar menjadi bersih/jernih kembali.

### Tombol Kontrol:
- Tekan tombol **`q`** pada keyboard Anda saat jendela kamera aktif untuk keluar dari program dan menutup kamera secara aman.

---

## 🔍 Cara Kerja Kode (Singkat)

1. **Inisialisasi Kamera**: Menggunakan `cv2.VideoCapture` untuk mengambil video feed secara real-time dari kamera bawaan.
2. **Deteksi Landmark Tangan**: Menggunakan modul `mediapipe.solutions.hands` untuk membaca 21 koordinat titik penting pada tangan.
3. **Logika Pose Peace**:
   - Program memeriksa koordinat sumbu Y (vertikal) pada ujung jari dan sendi jari.
   - Jika **Ujung Jari Telunjuk** (Tip 8) dan **Ujung Jari Tengah** (Tip 12) berada di atas sendinya masing-masing (Pip 6 & Pip 10) -> *Terbuka*.
   - Serta **Jari Manis** (Tip 16) dan **Kelingking** (Tip 20) berada di bawah sendinya -> *Tertutup*.
   - Maka pose diidentifikasi sebagai **Peace Sign**.
4. **Pemrosesan Gambar**:
   - Jika pose terdeteksi, `cv2.GaussianBlur` digunakan untuk memburamkan layar.
   - Menggambar bentuk hati kustom menggunakan OpenCV di atas frame transparansi (overlay) dan menganimasikan koordinat Y-nya agar terus naik ke atas.
