# IoT Lab Amikom — Eksperimen Sensor

**Project oleh Ahmad Dafanda Abdullah** — Web Developer & IoT Engineer, Universitas Amikom Purwokerto.

## Ringkasan Proyek (5W1H)

| Aspek | Keterangan |
|---|---|
| **What (Apa)** | Laboratorium kode dan dokumentasi untuk eksperimen pembacaan sensor IoT dengan ESP32/Arduino. |
| **Why (Kenapa)** | Menyediakan contoh driver, wiring, dan logging yang teruji sebagai bahan belajar praktikum sekaligus referensi untuk proyek IoT yang lebih besar seperti Smart Spirometry. |
| **Who (Siapa)** | Ahmad Dafanda Abdullah (Universitas Amikom Purwokerto); ditujukan untuk mahasiswa dan pengembang IoT pemula. |
| **When (Kapan)** | Dibuat 22 Desember 2026. |
| **Where (Di mana)** | Lab/ekosistem kampus Universitas Amikom Purwokerto; dijalankan lokal pada board ESP32/Arduino. |
| **How (Bagaimana / Mekanisme)** | Kode dikelompokkan per modul sensor: `INA219` (arus/tegangan), `bmp280` (tekanan & suhu), `dht22` (suhu & kelembapan), `mq135` (kualitas udara/gas), `ultrasonic` (jarak), `oled` (tampilan), dan `logging` (pencatatan data). Tiap folder berisi sketch/contoh pembacaan dan catatan koneksi, sehingga bisa dipelajari satu per satu lalu digabung. |

**Status hosting:** belum ada link live yang terverifikasi.

---

## Cara Menjalankan

Lihat struktur folder dan berkas konfigurasi di repositori ini. Untuk proyek statis, cukup buka `index.html` di browser atau jalankan `python -m http.server 8000`.
