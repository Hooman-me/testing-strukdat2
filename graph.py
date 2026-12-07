import math

# Daftar 14 lokasi nyata di kawasan Surabaya Timur / sekitar ITS
DATA_LOKASI = {
    "Kampus C Unair": {
        "lat": -7.2665,
        "lng": 112.7845,
        "keterangan": "Kampus C Universitas Airlangga",
    },
    "RS Unair": {
        "lat": -7.2699,
        "lng": 112.7850,
        "keterangan": "Rumah Sakit Universitas Airlangga",
    },
    "Galaxy Mall": {
        "lat": -7.2756,
        "lng": 112.7805,
        "keterangan": "Pusat Perbelanjaan Galaxy Mall Surabaya",
    },
    "Asrama Haji": {
        "lat": -7.2877,
        "lng": 112.7795,
        "keterangan": "Asrama Haji Sukolilo Surabaya",
    },
    "Bundaran ITS": {
        "lat": -7.2797,
        "lng": 112.7905,
        "keterangan": "Bundaran Utama Kampus ITS Sukolilo",
    },
    "PENS": {
        "lat": -7.2759,
        "lng": 112.7938,
        "keterangan": "Politeknik Elektronika Negeri Surabaya",
    },
    "Masjid Manarul": {
        "lat": -7.2814,
        "lng": 112.7944,
        "keterangan": "Masjid Manarul Ilmi ITS",
    },
    "Perpustakaan ITS": {
        "lat": -7.2817,
        "lng": 112.7960,
        "keterangan": "Perpustakaan Pusat ITS",
    },
    "Tower 2 ITS": {
        "lat": -7.2846,
        "lng": 112.7955,
        "keterangan": "Gedung Tower 2 / Riset ITS",
    },
    "Asrama ITS": {
        "lat": -7.2875,
        "lng": 112.7918,
        "keterangan": "Asrama Mahasiswa ITS",
    },
    "Hang Tuah": {
        "lat": -7.2917,
        "lng": 112.7945,
        "keterangan": "Universitas Hang Tuah Surabaya",
    },
    "Pasar Keputih": {
        "lat": -7.2889,
        "lng": 112.8012,
        "keterangan": "Pasar Tradisional Keputih",
    },
    "Terminal Keputih": {
        "lat": -7.2935,
        "lng": 112.8055,
        "keterangan": "Terminal Keputih Surabaya",
    },
    "Pakuwon City": {
        "lat": -7.2747,
        "lng": 112.8075,
        "keterangan": "Kawasan Pakuwon City / East Coast",
    },
}

# Daftar hubungan jalan dua arah (Undirected Edges) antar lokasi
DAFTAR_JALAN = [
    ("Kampus C Unair", "RS Unair"),
    ("RS Unair", "Galaxy Mall"),
    ("Galaxy Mall", "Asrama Haji"),
    ("Galaxy Mall", "Bundaran ITS"),
    ("Asrama Haji", "Bundaran ITS"),
    ("Bundaran ITS", "PENS"),
    ("Bundaran ITS", "Masjid Manarul"),
    ("Bundaran ITS", "Asrama ITS"),
    ("PENS", "Perpustakaan ITS"),
    ("PENS", "Pakuwon City"),
    ("Masjid Manarul", "Perpustakaan ITS"),
    ("Masjid Manarul", "Tower 2 ITS"),
    ("Masjid Manarul", "Asrama ITS"),
    ("Perpustakaan ITS", "Tower 2 ITS"),
    ("Perpustakaan ITS", "Pasar Keputih"),
    ("Tower 2 ITS", "Asrama ITS"),
    ("Tower 2 ITS", "Hang Tuah"),
    ("Tower 2 ITS", "Pasar Keputih"),
    ("Asrama ITS", "Hang Tuah"),
    ("Hang Tuah", "Pasar Keputih"),
    ("Pasar Keputih", "Terminal Keputih"),
    ("Pasar Keputih", "Pakuwon City"),
]


def hitung_jarak_haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    radius_bumi_km = 6371.0

    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    a = (
        math.sin(delta_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return round(radius_bumi_km * c, 2)


class Graph:
    def __init__(self):
        # Menyimpan metadata setiap node: {nama_node: {"lat": ..., "lng": ..., "keterangan": ...}}
        self.nodes: dict[str, dict] = {}
        # Adjacency List: {node_asal: {node_tetangga: bobot_km}}
        self.adjacency_list: dict[str, dict[str, float]] = {}

    def tambah_node(self, nama: str, lat: float, lng: float, keterangan: str = "") -> None:
        self.nodes[nama] = {
            "nama": nama,
            "lat": lat,
            "lng": lng,
            "keterangan": keterangan,
        }
        if nama not in self.adjacency_list:
            self.adjacency_list[nama] = {}

    def tambah_edge(self, u: str, v: str, bobot: float) -> None:
        if u not in self.nodes or v not in self.nodes:
            raise ValueError(f"Node '{u}' atau '{v}' belum terdaftar di Graph.")

        self.adjacency_list[u][v] = bobot
        self.adjacency_list[v][u] = bobot

    def get_tetangga(self, nama: str) -> dict[str, float]:
        return self.adjacency_list.get(nama, {})

    def daftar_edges(self) -> list[dict]:
        edges = []
        sudah_dicatat = set()

        for u, tetangga in self.adjacency_list.items():
            for v, bobot in tetangga.items():
                pasangan = tuple(sorted((u, v)))
                if pasangan not in sudah_dicatat:
                    sudah_dicatat.add(pasangan)
                    edges.append({"asal": u, "tujuan": v, "bobot": bobot})

        return edges

    def to_dict(self) -> dict:
        return {
            "nodes": self.nodes,
            "adjacency_list": self.adjacency_list,
            "edges": self.daftar_edges(),
            "jumlah_node": len(self.nodes),
            "jumlah_edge": len(self.daftar_edges()),
        }


def buat_graph_peta() -> Graph:
    g = Graph()

    for nama, info in DATA_LOKASI.items():
        g.tambah_node(nama, info["lat"], info["lng"], info["keterangan"])

    for asal, tujuan in DAFTAR_JALAN:
        info_asal = DATA_LOKASI[asal]
        info_tujuan = DATA_LOKASI[tujuan]
        jarak_km = hitung_jarak_haversine(
            info_asal["lat"], info_asal["lng"],
            info_tujuan["lat"], info_tujuan["lng"],
        )
        g.tambah_edge(asal, tujuan, jarak_km)

    return g
