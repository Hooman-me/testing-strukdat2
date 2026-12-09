import unittest
from graph import Graph, buat_graph_peta
from algoritma import (
    bfs,
    cek_keterhubungan,
    dfs,
    dijkstra,
    rute_greedy,
    rute_sesuai_urutan,
)
from app import app


class TestNavigasiMultiTujuan(unittest.TestCase):
    def setUp(self):
        self.graph = buat_graph_peta()
        self.client = app.test_client()

    def test_graph_terhubung_penuh(self):
        status = cek_keterhubungan(self.graph)
        self.assertTrue(status["terhubung"])
        self.assertEqual(status["jumlah_terjangkau"], 29)
        self.assertEqual(status["total_node"], 29)

    def test_dijkstra_jalur_terpendek(self):
        hasil = dijkstra(self.graph, "Kampus C Unair", "Bundaran ITS")
        self.assertTrue(hasil["dapat_dijangkau"])
        self.assertEqual(
            hasil["path"],
            ["Kampus C Unair", "RS Unair", "Galaxy Mall", "Bundaran ITS"],
        )
        self.assertGreater(hasil["jarak"], 0)

    def test_node_tidak_terjangkau_ditangani_aman(self):
        g = Graph()
        g.tambah_node("A", -7.28, 112.79)
        g.tambah_node("B", -7.29, 112.80)
        # Sengaja tidak menambah edge A-B
        hasil = rute_sesuai_urutan(g, "A", ["B"])
        self.assertFalse(hasil["berhasil"])
        self.assertIsNone(hasil["total_jarak"])

    def test_contoh_greedy_vs_urutan(self):
        jemput = "Bundaran ITS"
        tujuan = ["Asrama Haji", "Galaxy Mall", "Kampus C Unair"]
        seq = rute_sesuai_urutan(self.graph, jemput, tujuan)
        grd = rute_greedy(self.graph, jemput, tujuan)

        self.assertTrue(seq["berhasil"])
        self.assertTrue(grd["berhasil"])
        self.assertLess(seq["total_jarak"], grd["total_jarak"])

    def test_bfs_dan_dfs_mengunjungi_semua_node(self):
        res_bfs = bfs(self.graph, "Bundaran ITS")
        res_dfs = dfs(self.graph, "Bundaran ITS")
        self.assertEqual(res_bfs["jumlah_dikunjungi"], 29)
        self.assertEqual(res_dfs["jumlah_dikunjungi"], 29)

    def test_api_endpoints(self):
        resp_home = self.client.get("/")
        self.assertEqual(resp_home.status_code, 200)

        resp_graph = self.client.get("/graph")
        self.assertEqual(resp_graph.status_code, 200)
        data_graph = resp_graph.get_json()
        self.assertEqual(data_graph["jumlah_node"], 29)
        self.assertEqual(data_graph["jumlah_edge"], 55)

        resp_rute = self.client.post(
            "/hitung-rute",
            json={
                "titik_jemput": "Bundaran ITS",
                "daftar_tujuan": ["Asrama Haji", "Galaxy Mall", "Kampus C Unair"],
            },
        )
        self.assertEqual(resp_rute.status_code, 200)
        data_rute = resp_rute.get_json()
        self.assertIsNotNone(data_rute["perbandingan"])

        resp_telusur = self.client.post(
            "/telusur",
            json={"metode": "bfs", "mulai": "Bundaran ITS"},
        )
        self.assertEqual(resp_telusur.status_code, 200)
        self.assertEqual(resp_telusur.get_json()["jumlah_dikunjungi"], 29)

        resp_tree = self.client.post(
            "/telusur",
            json={"metode": "dijkstra_tree", "mulai": "Bundaran ITS"},
        )
        self.assertEqual(resp_tree.status_code, 200)
        data_tree = resp_tree.get_json()
        self.assertTrue(data_tree["dapat_dijangkau"])
        self.assertEqual(len(data_tree["tree_edges"]), 28)

        resp_satu_tujuan = self.client.post(
            "/hitung-rute",
            json={
                "titik_jemput": "Bundaran ITS",
                "daftar_tujuan": ["Asrama Haji"],
            },
        )
        self.assertEqual(resp_satu_tujuan.status_code, 400)

    def test_dijkstra_shortest_path_tree_tanpa_tujuan(self):
        hasil = dijkstra(self.graph, "Bundaran ITS")
        self.assertTrue(hasil["dapat_dijangkau"])
        self.assertIsNone(hasil["tujuan"])
        self.assertIsNone(hasil["jarak"])
        self.assertEqual(hasil["path"], [])
        self.assertEqual(len(hasil["tree_edges"]), 28)


if __name__ == "__main__":
    unittest.main(verbosity=2)
