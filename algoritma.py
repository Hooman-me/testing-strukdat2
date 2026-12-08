from collections import deque
import heapq
from graph import Graph


def dijkstra(graph: Graph, asal: str, tujuan: str | None = None) -> dict:
    """
    Mencari jalur terpendek dengan algoritma Dijkstra (Priority Queue).
    Jika `tujuan` bernilai None, penelusuran dijalankan ke seluruh Graph
    untuk membentuk Shortest-Path Tree lengkap dari `asal`.
    """
    if asal not in graph.nodes or (tujuan is not None and tujuan not in graph.nodes):
        return {
            "asal": asal,
            "tujuan": tujuan,
            "dapat_dijangkau": False,
            "jarak": None,
            "path": [],
            "tree_edges": [],
        }

    # Inisialisasi jarak awal tak hingga, kecuali titik asal = 0
    jarak = {node: float("inf") for node in graph.nodes}
    jarak[asal] = 0.0
    parent: dict[str, str | None] = {node: None for node in graph.nodes}

    # Priority queue berisi tuple (jarak_kumulatif, nama_node)
    pq: list[tuple[float, str]] = [(0.0, asal)]
    sudah_final = set()

    while pq:
        jarak_sekarang, node_sekarang = heapq.heappop(pq)

        if node_sekarang in sudah_final:
            continue
        sudah_final.add(node_sekarang)

        if tujuan is not None and node_sekarang == tujuan:
            break

        for tetangga, bobot in graph.get_tetangga(node_sekarang).items():
            if tetangga in sudah_final:
                continue
            jarak_baru = round(jarak_sekarang + bobot, 4)
            if jarak_baru < jarak[tetangga]:
                jarak[tetangga] = jarak_baru
                parent[tetangga] = node_sekarang
                heapq.heappush(pq, (jarak_baru, tetangga))

    # Kumpulan edge pembentuk Shortest-Path Tree dari `asal`
    tree_edges = [
        {"parent": p, "child": node, "jarak_kumulatif": round(jarak[node], 2)}
        for node, p in parent.items()
        if p is not None and jarak[node] != float("inf")
    ]

    if tujuan is None:
        return {
            "asal": asal,
            "tujuan": None,
            "dapat_dijangkau": True,
            "jarak": None,
            "path": [],
            "tree_edges": tree_edges,
        }

    # Rekonstruksi jalur dari tujuan kembali ke asal
    if jarak[tujuan] == float("inf"):
        return {
            "asal": asal,
            "tujuan": tujuan,
            "dapat_dijangkau": False,
            "jarak": None,
            "path": [],
            "tree_edges": [],
        }

    path = []
    cursor: str | None = tujuan
    while cursor is not None:
        path.append(cursor)
        cursor = parent[cursor]
    path.reverse()

    return {
        "asal": asal,
        "tujuan": tujuan,
        "dapat_dijangkau": True,
        "jarak": round(jarak[tujuan], 2),
        "path": path,
        "tree_edges": tree_edges,
    }


def _gabungkan_jalur_lengkap(daftar_ruas: list[dict]) -> list[str]:
    jalur_lengkap: list[str] = []
    for ruas in daftar_ruas:
        for node in ruas["path"]:
            if not jalur_lengkap or jalur_lengkap[-1] != node:
                jalur_lengkap.append(node)
    return jalur_lengkap


def rute_sesuai_urutan(graph: Graph, titik_jemput: str, daftar_tujuan: list[str]) -> dict:
    urutan_target = [titik_jemput] + daftar_tujuan
    daftar_ruas = []
    total_jarak = 0.0

    for i in range(len(urutan_target) - 1):
        asal = urutan_target[i]
        tujuan = urutan_target[i + 1]
        hasil = dijkstra(graph, asal, tujuan)

        if not hasil["dapat_dijangkau"]:
            return {
                "mode": "sesuai_urutan",
                "berhasil": False,
                "pesan": f"Lokasi '{tujuan}' tidak dapat dijangkau dari '{asal}'.",
                "urutan_kunjungan": [],
                "ruas": [],
                "jalur_lengkap": [],
                "total_jarak": None,
            }

        daftar_ruas.append({
            "urutan": i + 1,
            "asal": asal,
            "tujuan": tujuan,
            "path": hasil["path"],
            "jarak": hasil["jarak"],
        })
        total_jarak = round(total_jarak + hasil["jarak"], 2)

    return {
        "mode": "sesuai_urutan",
        "berhasil": True,
        "pesan": "Rute sesuai urutan berhasil dihitung.",
        "urutan_kunjungan": urutan_target,
        "ruas": daftar_ruas,
        "jalur_lengkap": _gabungkan_jalur_lengkap(daftar_ruas),
        "total_jarak": total_jarak,
    }


def rute_greedy(graph: Graph, titik_jemput: str, daftar_tujuan: list[str]) -> dict:
    posisi_sekarang = titik_jemput
    belum_dikunjungi = list(dict.fromkeys(daftar_tujuan))  # jaga urutan unik jika ada duplikat
    urutan_kunjungan = [titik_jemput]
    daftar_ruas = []
    log_keputusan = []
    total_jarak = 0.0
    langkah = 1

    while belum_dikunjungi:
        kandidat_terbaik = None
        hasil_kandidat = []

        for kandidat in belum_dikunjungi:
            hasil = dijkstra(graph, posisi_sekarang, kandidat)
            if hasil["dapat_dijangkau"]:
                hasil_kandidat.append({
                    "tujuan": kandidat,
                    "jarak": hasil["jarak"],
                })
                if kandidat_terbaik is None or hasil["jarak"] < kandidat_terbaik["jarak"]:
                    kandidat_terbaik = hasil

        if kandidat_terbaik is None:
            return {
                "mode": "greedy",
                "berhasil": False,
                "pesan": f"Tidak ada tujuan tersisa yang dapat dijangkau dari '{posisi_sekarang}'.",
                "urutan_kunjungan": [],
                "ruas": [],
                "jalur_lengkap": [],
                "total_jarak": None,
                "log_keputusan": log_keputusan,
            }

        tujuan_terpilih = kandidat_terbaik["tujuan"]
        daftar_ruas.append({
            "urutan": langkah,
            "asal": posisi_sekarang,
            "tujuan": tujuan_terpilih,
            "path": kandidat_terbaik["path"],
            "jarak": kandidat_terbaik["jarak"],
        })
        log_keputusan.append({
            "langkah": langkah,
            "dari": posisi_sekarang,
            "dipilih": tujuan_terpilih,
            "jarak_terpilih": kandidat_terbaik["jarak"],
            "kandidat": sorted(hasil_kandidat, key=lambda x: x["jarak"]),
        })

        total_jarak = round(total_jarak + kandidat_terbaik["jarak"], 2)
        urutan_kunjungan.append(tujuan_terpilih)
        belum_dikunjungi.remove(tujuan_terpilih)
        posisi_sekarang = tujuan_terpilih
        langkah += 1

    return {
        "mode": "greedy",
        "berhasil": True,
        "pesan": "Rute otomatis (Greedy) berhasil dihitung.",
        "urutan_kunjungan": urutan_kunjungan,
        "ruas": daftar_ruas,
        "jalur_lengkap": _gabungkan_jalur_lengkap(daftar_ruas),
        "total_jarak": total_jarak,
        "log_keputusan": log_keputusan,
    }


def bfs(graph: Graph, mulai: str) -> dict:
    if mulai not in graph.nodes:
        return {"berhasil": False, "pesan": f"Node '{mulai}' tidak ditemukan."}

    antrean = deque([mulai])
    dikunjungi = {mulai}
    urutan_kunjungan = []
    tree_edges = []

    while antrean:
        sekarang = antrean.popleft()
        urutan_kunjungan.append(sekarang)

        # Urutkan nama tetangga secara alfabetis agar hasil penelusuran konsisten dan mudah dipelajari
        for tetangga in sorted(graph.get_tetangga(sekarang).keys()):
            if tetangga not in dikunjungi:
                dikunjungi.add(tetangga)
                antrean.append(tetangga)
                tree_edges.append({"parent": sekarang, "child": tetangga})

    return {
        "algoritma": "BFS",
        "berhasil": True,
        "mulai": mulai,
        "urutan": urutan_kunjungan,
        "tree_edges": tree_edges,
        "jumlah_dikunjungi": len(urutan_kunjungan),
    }


def dfs(graph: Graph, mulai: str) -> dict:
    if mulai not in graph.nodes:
        return {"berhasil": False, "pesan": f"Node '{mulai}' tidak ditemukan."}

    dikunjungi = set()
    urutan_kunjungan = []
    tree_edges = []

    def _telusur(node: str, parent: str | None) -> None:
        dikunjungi.add(node)
        urutan_kunjungan.append(node)
        if parent is not None:
            tree_edges.append({"parent": parent, "child": node})

        for tetangga in sorted(graph.get_tetangga(node).keys()):
            if tetangga not in dikunjungi:
                _telusur(tetangga, node)

    _telusur(mulai, None)

    return {
        "algoritma": "DFS",
        "berhasil": True,
        "mulai": mulai,
        "urutan": urutan_kunjungan,
        "tree_edges": tree_edges,
        "jumlah_dikunjungi": len(urutan_kunjungan),
    }


def cek_keterhubungan(graph: Graph, mulai: str | None = None) -> dict:
    if not graph.nodes:
        return {
            "terhubung": True,
            "jumlah_terjangkau": 0,
            "total_node": 0,
            "tidak_terjangkau": [],
        }

    titik_awal = mulai if mulai in graph.nodes else next(iter(graph.nodes))
    hasil_bfs = bfs(graph, titik_awal)
    terjangkau = set(hasil_bfs["urutan"])
    tidak_terjangkau = [n for n in graph.nodes if n not in terjangkau]

    return {
        "terhubung": len(tidak_terjangkau) == 0,
        "titik_awal": titik_awal,
        "jumlah_terjangkau": len(terjangkau),
        "total_node": len(graph.nodes),
        "tidak_terjangkau": tidak_terjangkau,
    }
