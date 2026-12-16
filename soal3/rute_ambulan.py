"""Soal 3: UCS dan A* (f = g + h) untuk rute ambulan dari S ke T.

Varian NIM L0125141: d3 = (1 + 4) mod 10 = 5 -> waktu tempuh tol B-T = 2*5 + 4 = 14 menit.
Konvensi:
  - agenda (simpul hidup) berisi jalur, ditulis simpul+jalur-g (mis. DSA-16 untuk S -> A -> D);
  - anak dibangkitkan menurut abjad; jalur tidak boleh memuat simpul yang sama dua kali;
  - bila nilai pembanding sama, jalur yang lebih dulu masuk agenda didahulukan;
  - solusi diumumkan saat T diambil dari agenda; pengambilan T tidak dihitung sebagai ekspansi.
"""
import heapq

D3 = 5
H = {"S": 12, "A": 10, "B": 15, "C": 8, "D": 14, "E": 5, "T": 0}
SISI_TETAP = [("S", "A", 5), ("S", "B", 9), ("A", "C", 3), ("A", "D", 11), ("B", "D", 10),
              ("C", "T", 11), ("C", "E", 4), ("D", "E", 11), ("E", "T", 6)]


def tol(d3):
    return 2 * d3 + 4


def buat_graf(d3=D3):
    G = {}
    for u, v, w in SISI_TETAP + [("B", "T", tol(d3))]:
        G.setdefault(u, {})[v] = w
        G.setdefault(v, {})[u] = w
    return G


def label(jalur, g, f=None):
    teks = jalur[-1] + "".join(jalur[:-1]) + f"-{g}"
    return teks if f is None else f"{teks} ({f})"


def cari(G, mode, h=H):
    """mode = 'UCS' (pembanding g) atau 'A*' (pembanding f = g + h).
    Kembalikan (jalur, g, daftar simpul yang diekspansi, baris tabel)."""
    agenda, urutan = [], 0

    def masuk(jalur, g):
        nonlocal urutan
        nilai = g if mode == "UCS" else g + h[jalur[-1]]
        heapq.heappush(agenda, (nilai, urutan, g, jalur))
        urutan += 1

    def isi_agenda():
        return [label(j, g, None if mode == "UCS" else n) for n, _, g, j in sorted(agenda)]

    masuk(["S"], 0)
    diekspansi, baris = [], []
    while agenda:
        nilai, _, g, jalur = heapq.heappop(agenda)
        simpul = jalur[-1]
        ket_f = "" if mode == "UCS" else f"{g} + {h[simpul]} = {nilai}"
        if simpul == "T":
            baris.append((label(jalur, g), ket_f, "T diambil, solusi diumumkan. Sisa: "
                          + ", ".join(isi_agenda())))
            return jalur, g, diekspansi, baris
        for v in sorted(G[simpul]):
            if v not in jalur:
                masuk(jalur + [v], g + G[simpul][v])
        diekspansi.append(simpul)
        baris.append((label(jalur, g), ket_f, ", ".join(isi_agenda())))
    return None, None, diekspansi, baris


def cetak(mode, hasil):
    jalur, g, diekspansi, baris = hasil
    print(f"\n=== {mode} ===")
    for n, (e, f, hidup) in enumerate(baris, 1):
        kolom_f = f"{f:<13} | " if f else ""
        print(f"{n:>2}. simpul-E: {e:<9} | {kolom_f}{hidup}")
    print(f"Rute: {' -> '.join(jalur)}, {g} menit, {len(diekspansi)} simpul diekspansi "
          f"({', '.join(diekspansi)})")


def dijkstra_ke_T(G):
    """h*(n): waktu tempuh sebenarnya dari n ke T."""
    jarak = {v: float("inf") for v in G}
    jarak["T"] = 0
    pq = [(0, "T")]
    while pq:
        d, u = heapq.heappop(pq)
        if d > jarak[u]:
            continue
        for v, w in G[u].items():
            if d + w < jarak[v]:
                jarak[v] = d + w
                heapq.heappush(pq, (jarak[v], v))
    return jarak


if __name__ == "__main__":
    G = buat_graf(D3)
    print(f"d3 = {D3}, tol B-T = {tol(D3)} menit")
    cetak("UCS", cari(G, "UCS"))
    cetak("A*", cari(G, "A*"))

    print("\nSoal 3b. h*(n) dengan Dijkstra dari T:")
    hs = dijkstra_ke_T(G)
    for n in "SABCDET":
        print(f"  {n}: h = {H[n]:>2}, h* = {hs[n]:>2}, h <= h*? {'ya' if H[n] <= hs[n] else 'TIDAK'}")
    print(f"  h*(B) tanpa tol = {dijkstra_ke_T({u: {v: w for v, w in nb.items() if {u, v} != {'B', 'T'}} for u, nb in G.items()})['B']}")

    H4 = dict(H, B=4)
    print("\nHasil A* untuk semua d3:")
    print(f"  {'d3':>2} | {'B-T':>3} | {'h*(B)':>5} | {'optimal':>7} | {'A* h(B)=15':>10} | {'A* h(B)=4':>9} | "
          f"h(B)=4 admissible?")
    for d in range(10):
        Gd = buat_graf(d)
        hsd = dijkstra_ke_T(Gd)
        a15 = cari(Gd, "A*")[1]
        a4 = cari(Gd, "A*", H4)[1]
        salah = " (salah)" if a15 != hsd["S"] else ""
        aman = all(H4[n] <= hsd[n] for n in H4)
        tanda = "  <- varian" if d == D3 else ""
        print(f"  {d:>2} | {tol(d):>3} | {hsd['B']:>5} | {hsd['S']:>7} | {str(a15) + salah:>10} | "
              f"{a4:>9} | {'ya' if aman else 'tidak'}{tanda}")

    print("\nUsulan h(B) = 4 pada varian d3 = 5:")
    cetak("A* dengan h(B) = 4", cari(G, "A*", H4))
