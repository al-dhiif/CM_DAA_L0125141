"""Soal 4: branch and bound (least cost) untuk penjadwalan tugas proyek tim, dibandingkan
dengan tiga greedy tim (diimpor langsung dari tim/perhitungan_algoritma.py).

Varian NIM L0125141: d1 mod 4 = 1 -> paradigma pembanding branch and bound.
Persoalan 1 || sum wjUj: pilih tugas yang selesai tepat waktu dengan total prioritas
maksimum, setara dengan meminimalkan total prioritas yang dibuang (L).
  - tugas diurutkan menurut tenggat efektif d = min(D*c, H) menaik (seri: p kecil);
  - vektor solusi X = (x1, ..., xn), xk = 1 dikerjakan, 0 dibuang;
  - fungsi pembatas: xk = 1 hanya sah bila t + pk <= dk, selain itu simpul dibunuh;
  - fungsi batas: c = L + G(k, t), G = maks atas m dari bobot minimum (pecahan, mulai
    dari w/p terkecil) yang harus dibuang dari tugas k..m agar kelebihan
    em = t + p(k) + ... + p(m) - d(m) tertutup;
  - simpul-E: c terkecil, seri nomor simpul terkecil; berhenti saat simpul-E adalah daun.
"""
import heapq
import os
import sys
from itertools import product

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tim"))
from perhitungan_algoritma import greedy_edf, greedy_rasio, greedy_referensi, tenggat_jam  # noqa: E402

H, c = 60, 5
KASUS_3 = [
    {"nama": "Belajar Matdis", "p": 3, "w": 6, "D": 1},
    {"nama": "Laporan Praktikum SO", "p": 6, "w": 7, "D": 2},
    {"nama": "Belajar sql", "p": 4, "w": 3, "D": 3},
    {"nama": "UTS PBO", "p": 10, "w": 10, "D": 5},
    {"nama": "Persiapan PKM", "p": 8, "w": 4, "D": 6},
    {"nama": "Presentasi Metnum", "p": 5, "w": 6, "D": 8},
    {"nama": "Responsi Metnum", "p": 15, "w": 9, "D": 10},
    {"nama": "Laporan PBO", "p": 12, "w": 8, "D": 12},
]
INSTANSI = KASUS_3[:5]  # lima tugas pertama dari kasus ketiga


def angka(x):
    return f"{x:g}".replace(".", ",")


def batas(T, d, k, t):
    """G(k, t): batas bawah bobot yang masih harus dibuang dari tugas k..n-1."""
    G, rinci = 0, []
    for m in range(k, len(T)):
        e = t + sum(x["p"] for x in T[k:m + 1]) - d[m]
        if e <= 0:
            continue
        sisa, biaya = e, 0
        for x in sorted(T[k:m + 1], key=lambda x: x["w"] / x["p"]):
            ambil = min(sisa, x["p"])
            biaya += ambil * x["w"] / x["p"]
            sisa -= ambil
            if sisa <= 0:
                break
        rinci.append(f"e{m + 1} = {e}, G = {angka(round(biaya, 2))}")
        G = max(G, biaya)
    return round(G, 4), rinci


def branch_and_bound(tugas, H, c):
    T = sorted(tugas, key=lambda x: (tenggat_jam(x, H, c), x["p"]))
    d = [tenggat_jam(x, H, c) for x in T]
    G, rinci = batas(T, d, 0, 0)
    simpul = [dict(no=1, induk=None, x=(), t=0, L=0, G=G, c=G, rinci=rinci, E=0)]
    hidup, urut = [(G, 1)], 0    # heap: least cost, seri -> nomor terkecil
    while True:
        e = simpul[heapq.heappop(hidup)[1] - 1]
        urut += 1
        e["E"] = urut
        k = len(e["x"])
        if k == len(T):
            return T, d, simpul, e
        for pilih in (1, 0):
            t, L = e["t"] + pilih * T[k]["p"], e["L"] + (1 - pilih) * T[k]["w"]
            s = dict(no=len(simpul) + 1, induk=e["no"], x=e["x"] + (pilih,), t=t, L=L, E=0)
            if pilih and t > d[k]:                      # fungsi pembatas: terlambat, dibunuh
                s.update(G=None, c=float("inf"), rinci=[f"t = {t} > {d[k]}, dibunuh"])
            else:
                G, rinci = batas(T, d, k + 1, t)
                s.update(G=G, c=L + G, rinci=rinci)
                heapq.heappush(hidup, (s["c"], s["no"]))
            simpul.append(s)


def brute_force(tugas, H, c):
    """Periksa semua 2^n himpunan; himpunan layak bila layak dalam urutan tenggat."""
    T = sorted(tugas, key=lambda x: (tenggat_jam(x, H, c), x["p"]))
    terbaik = (-1, None)
    for X in product((1, 0), repeat=len(T)):
        t, layak = 0, True
        for x, pilih in zip(T, X):
            if pilih:
                t += x["p"]
                if t > tenggat_jam(x, H, c):
                    layak = False
                    break
        if layak:
            terbaik = max(terbaik, (sum(x["w"] for x, p in zip(T, X) if p), X))
    return terbaik


def nilai_jadwal(jadwal, H, c):
    """Total prioritas tugas yang selesai tepat waktu bila dikerjakan berurutan."""
    t, total = 0, 0
    for x in jadwal:
        t += x["p"]
        if t <= tenggat_jam(x, H, c):
            total += x["w"]
    return total


def cetak_jadwal(jadwal, H, c):
    t, bagian = 0, []
    for x in jadwal:
        t += x["p"]
        telat = "" if t <= tenggat_jam(x, H, c) else ", terlambat"
        bagian.append(f"{x['nama']} ({t}{telat})")
    return ", ".join(bagian)


def cetak_instansi(T, d):
    print(f"  {'k':>2} | {'Tugas':<22} | {'p':>2} | {'w':>2} | {'D':>2} | {'d':>2} | w/p")
    for k, (x, dk) in enumerate(zip(T, d), 1):
        print(f"  {k:>2} | {x['nama']:<22} | {x['p']:>2} | {x['w']:>2} | {x['D']:>2} | {dk:>2} | "
              f"{x['w'] / x['p']:.2f}".replace(".", ","))


def cetak_simpul(simpul):
    print(f"  {'no':>3} | {'induk':>5} | {'(x1, ..., xk)':<17} | {'t':>2} | {'L':>2} | "
          f"{'perhitungan':<32} | {'G':>4} | {'c':>4} | E")
    for s in simpul:
        x = "akar" if not s["x"] else "(" + ", ".join(map(str, s["x"])) + ")"
        if s["G"] is None:
            ket, G, cc = s["rinci"][0], "-", "INF"
        else:
            ket = "; ".join(s["rinci"]) or "semua em <= 0, G = 0"
            G, cc = angka(s["G"]), angka(s["c"])
        print(f"  {s['no']:>3} | {s['induk'] or '-':>5} | {x:<17} | {s['t']:>2} | {s['L']:>2} | "
              f"{ket:<32} | {G:>4} | {cc:>4} | {s['E'] or '-'}")


def jalankan(judul, tugas, rinci=True):
    print("\n" + "=" * 78)
    print(f"{judul} (n = {len(tugas)}, H = {H}, c = {c})")
    print("=" * 78)
    T, d, simpul, daun = branch_and_bound(tugas, H, c)
    total = sum(x["w"] for x in T)
    if rinci:
        print("Instansi, terurut menurut tenggat:")
        cetak_instansi(T, d)
        print("\nSemua simpul yang dibangkitkan:")
        cetak_simpul(simpul)
        urutan = [s["no"] for s in sorted((s for s in simpul if s["E"]), key=lambda s: s["E"])]
        print(f"\nUrutan simpul-E: {', '.join(map(str, urutan))}")
    jadwal_bnb = [x for x, p in zip(T, daun["x"]) if p]
    dibuang = [x["nama"] for x, p in zip(T, daun["x"]) if not p]
    print(f"B&B   : x = {daun['x']}, dibuang {', '.join(dibuang) or '-'} (bobot {daun['L']}), "
          f"nilai {total - daun['L']} dari {total}")
    print(f"        simpul dibangkitkan {len(simpul)} dari {2 ** (len(T) + 1) - 1}, "
          f"simpul-E {sum(1 for s in simpul if s['E'])}")
    print(f"Brute force: {brute_force(tugas, H, c)}")
    print("\nPerbandingan dengan greedy tim:")
    hasil = [
        ("Greedy referensi", greedy_referensi(tugas, H)),
        ("Greedy EDF", greedy_edf(tugas, H, c)),
        ("Greedy rasio", greedy_rasio(tugas, H, c)),
        ("Branch and bound", jadwal_bnb),
    ]
    for nama, jadwal in hasil:
        print(f"  {nama:<17}: nilai {nilai_jadwal(jadwal, H, c):>2} | {cetak_jadwal(jadwal, H, c)}")


if __name__ == "__main__":
    jalankan("INSTANSI: lima tugas pertama kasus ketiga", INSTANSI)
    jalankan("KASUS 3 lengkap", KASUS_3, rinci=False)
