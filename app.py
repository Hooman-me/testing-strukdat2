from flask import Flask, jsonify, render_template, request
from graph import buat_graph_peta
from algoritma import (
    bfs,
    cek_keterhubungan,
    dfs,
    dijkstra,
    rute_greedy,
    rute_sesuai_urutan,
)

app = Flask(__name__)

# Inisialisasi Graph peta sekali saat server berjalan
GRAPH_PETA = buat_graph_peta()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/graph", methods=["GET"])
def get_graph():
    data = GRAPH_PETA.to_dict()
    data["keterhubungan"] = cek_keterhubungan(GRAPH_PETA)
    return jsonify(data)


@app.route("/hitung-rute", methods=["POST"])
def hitung_rute():
    payload = request.get_json(silent=True) or {}
    titik_jemput = payload.get("titik_jemput")
    daftar_tujuan = payload.get("daftar_tujuan", [])

    if not titik_jemput or titik_jemput not in GRAPH_PETA.nodes:
        return jsonify({"error": "Titik jemput tidak valid atau belum dipilih."}), 400

    if not isinstance(daftar_tujuan, list) or len(daftar_tujuan) < 2:
        return jsonify({"error": "Pilih minimal dua titik tujuan."}), 400

    for tujuan in daftar_tujuan:
        if tujuan not in GRAPH_PETA.nodes:
            return jsonify({"error": f"Titik tujuan '{tujuan}' tidak ditemukan di Graph."}), 400
        if tujuan == titik_jemput:
            return jsonify({"error": "Titik tujuan tidak boleh sama dengan titik jemput."}), 400

    hasil_urutan = rute_sesuai_urutan(GRAPH_PETA, titik_jemput, daftar_tujuan)
    hasil_greedy = rute_greedy(GRAPH_PETA, titik_jemput, daftar_tujuan)

    perbandingan = None
    if hasil_urutan["berhasil"] and hasil_greedy["berhasil"]:
        jarak_u = hasil_urutan["total_jarak"]
        jarak_g = hasil_greedy["total_jarak"]
        selisih = round(abs(jarak_u - jarak_g), 2)
        if jarak_g < jarak_u:
            lebih_hemat = "Greedy lebih hemat"
        elif jarak_u < jarak_g:
            lebih_hemat = "Sesuai Urutan lebih hemat"
        else:
            lebih_hemat = "Sama panjang"

        perbandingan = {
            "jarak_sesuai_urutan": jarak_u,
            "jarak_greedy": jarak_g,
            "selisih_km": selisih,
            "jumlah_tujuan": len(daftar_tujuan),
            "kesimpulan": lebih_hemat,
        }

    return jsonify({
        "titik_jemput": titik_jemput,
        "daftar_tujuan": daftar_tujuan,
        "sesuai_urutan": hasil_urutan,
        "greedy": hasil_greedy,
        "perbandingan": perbandingan,
    })


@app.route("/telusur", methods=["POST"])
def telusur_graph():
    payload = request.get_json(silent=True) or {}
    metode = (payload.get("metode") or "").lower()
    mulai = payload.get("mulai") or next(iter(GRAPH_PETA.nodes))
    tujuan = payload.get("tujuan")

    if mulai not in GRAPH_PETA.nodes:
        return jsonify({"error": f"Titik awal '{mulai}' tidak valid."}), 400

    if metode == "bfs":
        return jsonify(bfs(GRAPH_PETA, mulai))
    if metode == "dfs":
        return jsonify(dfs(GRAPH_PETA, mulai))
    if metode == "keterhubungan":
        return jsonify(cek_keterhubungan(GRAPH_PETA, mulai))
    if metode == "dijkstra_tree":
        tujuan_valid = tujuan if tujuan in GRAPH_PETA.nodes else None
        return jsonify(dijkstra(GRAPH_PETA, mulai, tujuan_valid))

    return jsonify({"error": "Metode tidak dikenali. Gunakan bfs, dfs, keterhubungan, atau dijkstra_tree."}), 400


if __name__ == "__main__":
    app.run(debug=True, port=5000)
