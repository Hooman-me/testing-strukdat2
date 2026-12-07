# Aplikasi Navigasi Multi Tujuan

Proyek 2 Mata Kuliah **Struktur Data dan Analisa Algoritma (EC234303)**.

Aplikasi web interaktif berbasis peta OpenStreetMap untuk mencari dan membandingkan rute perjalanan dari satu titik jemput ke beberapa titik tujuan menggunakan struktur data **Graph** dan algoritma **Dijkstra, Greedy, BFS, dan DFS**.

---

## Teknologi yang Digunakan

- **Backend:** Python 3 + Flask (`app.py`, `graph.py`, `algoritma.py`)
- **Frontend:** HTML, CSS, JavaScript + [Leaflet.js](https://leafletjs.com/) + OpenStreetMap
- **Struktur Data & Algoritma:**
  - **Graph (Adjacency List):** `dict` bersarang di Python untuk menyimpan 14 lokasi nyata di Surabaya Timur (sekitar ITS) dan 22 jalan dua arah (*undirected weighted graph*).
  - **Bobot Edge:** Dihitung menggunakan rumus **Haversine** (km) dari koordinat latitude dan longitude.
  - **Dijkstra (`heapq`):** Mencari jalur terpendek antar dua lokasi beserta urutan node yang dilewati.
  - **Mode Sesuai Urutan:** Menjalankan Dijkstra mengikuti urutan tujuan yang dipilih pengguna.
  - **Mode Otomatis (Greedy):** Memilih tujuan terdekat berikutnya secara bertahap berdasarkan jarak Dijkstra.
  - **BFS & DFS:** Penelusuran seluruh Graph, pembentukan Spanning Tree, dan pengecekan keterhubungan (*connected graph*).

---

## Struktur Folder

```text
Strukdat2/
├── app.py                # Server Flask & endpoint REST API (/graph, /hitung-rute, /telusur)
├── graph.py              # Definisi lokasi, rumus Haversine, dan kelas Graph (Adjacency List)
├── algoritma.py          # Implementasi Dijkstra, Sesuai Urutan, Greedy, BFS, DFS
├── templates/
│   └── index.html        # Antarmuka peta Leaflet, visualisasi rute, animasi kurir, & tab materi
├── test_app.py           # Pengujian otomatis algoritma & API Flask
├── requirements.txt      # Daftar library Python
└── README.md             # Dokumentasi proyek
```

---

## Cara Menjalankan

1. **Aktifkan virtual environment** (atau buat baru jika belum ada):
   ```powershell
   python -m venv .venv
   .\.venv\bin\Activate.ps1
   ```
2. **Instal dependensi:**
   ```powershell
   pip install -r requirements.txt
   ```
3. **Jalankan server Flask:**
   ```powershell
   python app.py
   ```
4. **Buka di browser:**
   Akses `http://127.0.0.1:5000` (jangan membuka `index.html` langsung lewat File Explorer agar request `fetch()` ke Flask berjalan normal).

---

## Catatan Analisis untuk Laporan / EAS

- **Kelemahan Algoritma Greedy:** Greedy hanya memilih tujuan paling dekat secara *lokal* dari posisi saat ini.
  - Contoh pada peta: Titik jemput **Bundaran ITS** dengan tujuan **Asrama Haji -> Galaxy Mall -> Kampus C Unair**.
  - **Sesuai Urutan** menghasilkan total jarak **4.04 km**.
  - **Otomatis (Greedy)** memilih *Galaxy Mall* lebih dulu (`1.19 km` < `1.5 km` ke *Asrama Haji*), lanjut ke *Kampus C Unair*, lalu harus berbalik jauh ke *Asrama Haji* sehingga totalnya **4.92 km** (+0.88 km lebih jauh).
