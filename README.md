# Proyek 2 — Aplikasi Navigasi Multi Tujuan

Proyek 2 Mata Kuliah **Struktur Data dan Analisa Algoritma (EC234303)**.

Aplikasi web interaktif berbasis peta **OpenStreetMap** untuk mencari, memvisualisasikan, dan membandingkan rute perjalanan kurir dari **satu titik jemput** ke **beberapa titik tujuan (minimal 2 tujuan)** di kawasan Surabaya. Aplikasi ini mengimplementasikan struktur data **Graph** dan **Tree** beserta algoritma **Dijkstra**, **Greedy**, **BFS**, dan **DFS**.

## Simulasi Video Interaktif

> https://drive.google.com/file/d/1lLO0_s3ZMTtAxLJC4Gvx8NG2_n2T0_YV/view?usp=sharing

## Fitur Utama Aplikasi

Aplikasi web memiliki 4 tab utama yang menghubungkan simulasi peta langsung dengan materi Struktur Data:

1. **Tab Simulasi Navigasi**

   * **Pemilihan Titik Interaktif:** Klik 1 lokasi di peta sebagai **Titik Jemput (`J`)** dan minimal 2 lokasi lain sebagai **Titik Tujuan (`1..N`)**.

   * **Mode Sesuai Urutan:** Menghitung rute terpendek dengan mengunjungi tujuan persis sesuai urutan klik pengguna (garis biru pada peta).

   * **Mode Otomatis (Greedy):** Mengabaikan urutan pengguna dan memilih tujuan terdekat berikutnya secara bertahap dari posisi saat ini (garis hijau pada peta), lengkap dengan **Log Keputusan Greedy per Langkah**.

   * **Mode Bandingkan:** Menampilkan kedua garis rute sekaligus di peta beserta tabel perbandingan total jarak, urutan kunjungan, dan selisih jarak (km).

   * **Animasi Kurir:** Menggerakkan ikon kurir  di sepanjang jalur rute hasil perhitungan.

   * **Tombol Muat Contoh Kasus:** Memuat skenario nyata (*Bundaran ITS → Asrama Haji → Galaxy Mall → Kampus C Unair*) di mana algoritma Greedy menghasilkan rute lebih jauh daripada urutan optimal.

   * **Penelusuran Graph Langsung:** Menjalankan **BFS**, **DFS**, dan **Cek Keterhubungan** dari titik awal terpilih dan menampilkan nomor urut kunjungannya langsung pada marker peta.

2. **Tab Graph & Adjacency List**

   * Menampilkan ringkasan jumlah node, jumlah edge, status *Connected Graph*, serta tabel **Adjacency List** lengkap beserta koordinat `(lat, lng)` dan bobot jarak setiap tetangga.

3. **Tab Tree (BFS / DFS / Shortest-Path)**

   * Menampilkan daftar *edge* pembentuk pohon (`parent → child`) untuk **BFS Spanning Tree**, **DFS Spanning Tree**, dan **Dijkstra Shortest-Path Tree** dari node *root* yang aktif.

4. **Tab Dijkstra & Greedy**

   * Ringkasan alur kerja algoritma Dijkstra (*Min-Heap Priority Queue*) serta analisis mengapa pendekatan lokal Greedy tidak selalu optimal secara global.

## Struktur Data & Algoritma yang Digunakan

* **Representasi Graph (`graph.py`):**

  * Peta dimodelkan sebagai **Undirected Weighted Graph** (graf tak berarah dan berbobot) dengan **29 lokasi nyata** di seluruh Surabaya (Timur, Utara, Pusat, Selatan, dan Barat) dan **55 jalan dua arah**.

  * Disimpan menggunakan **Adjacency List** berbasis `dictionary` bersarang di Python (`{node_asal: {node_tetangga: bobot_km}}`).

  * Bobot setiap *edge* dihitung otomatis dari koordinat latitude dan longitude menggunakan **Rumus Haversine** (dalam satuan kilometer).

* **Algoritma Dijkstra (`algoritma.py`):**

  * Menggunakan *Priority Queue* (`heapq`) untuk mencari jalur terpendek antar dua lokasi beserta rekonstruksi lintasan melalui pointer `parent`.

  * Jika parameter `tujuan` dikosongkan (`None`), Dijkstra menelusuri seluruh komponen terhubung untuk membentuk **Shortest-Path Tree**.

* **Mode Sesuai Urutan vs Otomatis (Greedy):**

  * **Sesuai Urutan:** Menjalankan Dijkstra berantai untuk setiap pasangan titik berurutan (`Jemput → Tujuan 1 → Tujuan 2 → ...`).

  * **Otomatis (Greedy):** Pada setiap langkah, menghitung jarak Dijkstra ke seluruh tujuan yang belum dikunjungi, lalu memilih jarak terpendek sebagai tujuan berikutnya.

* **BFS & DFS (`algoritma.py`):**

  * **BFS** menggunakan `collections.deque` (*FIFO Queue*) untuk penelusuran melebar per level dan pengecekan keterhubungan seluruh node (`cek_keterhubungan`).

  * **DFS** menggunakan fungsi rekursif untuk penelusuran mendalam tiap cabang sebelum *backtracking*.

## Teknologi & Arsitektur

* **Backend:** Python 3 + **Flask** (`app.py`, `graph.py`, `algoritma.py`)

* **Frontend:** HTML, CSS, JavaScript + [**Leaflet.js**](https://leafletjs.com/) + **OpenStreetMap** (`templates/index.html`)

* **Pengujian:** `unittest` bawaan Python (`test_app.py`)

### Daftar Endpoint API (Flask)

| Method | Endpoint | Fungsi | 
| ----- | ----- | ----- | 
| `GET` | `/` | Menampilkan halaman utama aplikasi (`templates/index.html`) | 
| `GET` | `/graph` | Mengirim seluruh data node, edge, adjacency list, dan status keterhubungan dalam JSON | 
| `POST` | `/hitung-rute` | Menerima `titik_jemput` dan `daftar_tujuan` (min. 2), lalu mengembalikan rute Sesuai Urutan, Greedy, dan perbandingannya | 
| `POST` | `/telusur` | Menjalankan `bfs`, `dfs`, `keterhubungan`, atau `dijkstra_tree` dari node awal tertentu | 

## Struktur Folder

```
Strukdat2/
├── .gitignore            # Mengabaikan folder .venv/ dan __pycache__/ dari Git
├── app.py                # Server Flask & endpoint REST API (/graph, /hitung-rute, /telusur)
├── graph.py              # Data 29 lokasi Surabaya, rumus Haversine, & kelas Graph (Adjacency List)
├── algoritma.py          # Implementasi Dijkstra, Sesuai Urutan, Greedy, BFS, DFS, & cek keterhubungan
├── templates/
│   └── index.html        # Antarmuka peta Leaflet, animasi kurir, & tab materi Struktur Data
├── test_app.py           # 7 unit test otomatis untuk Graph, algoritma, dan endpoint Flask
├── requirements.txt      # Daftar dependensi Python (Flask)
└── README.md             # Dokumentasi proyek

```

## Cara Menjalankan Aplikasi

1. **Aktifkan virtual environment** (atau buat baru jika belum ada):

   ```
   python -m venv .venv
   .\.venv\bin\Activate.ps1
   
   ```

   *(Jika folder venv di sistem Anda menggunakan `Scripts`, jalankan `.\.venv\Scripts\Activate.ps1`)*

2. **Instal dependensi:**

   ```
   pip install -r requirements.txt
   
   ```

3. **Jalankan pengujian otomatis (opsional, untuk memastikan semua modul normal):**

   ```
   python -m unittest test_app.py -v
   
   ```

   Pastikan seluruh **7 test** berstatus `ok` dan berakhir dengan `OK`.

4. **Jalankan server Flask:**

   ```
   python app.py
   
   ```

5. **Buka di browser:**
   Akses `http://127.0.0.1:5000` (jangan membuka `templates/index.html` langsung lewat File Explorer agar permintaan `fetch()` ke server Flask berjalan normal).

## Analisis Kasus 

* **Mengapa Greedy Tidak Selalu Optimal Secara Global?**
  Algoritma Greedy hanya memilih tujuan yang paling dekat secara *lokal* dari posisi saat ini tanpa memperhitungkan total jarak sisa perjalanan berikutnya.

  * **Contoh kasus pada peta:** Titik jemput **Bundaran ITS** dengan tujuan **Asrama Haji → Galaxy Mall → Kampus C Unair**.

  * **Sesuai Urutan** menghasilkan total jarak **4,04 km**.

  * **Otomatis (Greedy)** memilih *Galaxy Mall* lebih dulu (`1,19 km` lebih dekat dibanding `1,50 km` ke *Asrama Haji*), lanjut ke *Kampus C Unair* (`1,19 km`), lalu harus berbalik jauh menuju *Asrama Haji* (`2,54 km`) sehingga total jaraknya membengkak menjadi **4,92 km** (+0,88 km lebih jauh).

* **Batasan Model Graph:**
  Jarak antar lokasi dihitung menggunakan **rumus Haversine** (jarak garis lurus di permukaan bumi antarkoordinat simpul), bukan jarak kelok jalan raya secara *real-time*. Pendekatan ini dipilih agar struktur Graph tetap terkontrol, ringan, dan mudah dianalisis secara matematis untuk keperluan pembelajaran Struktur Data.