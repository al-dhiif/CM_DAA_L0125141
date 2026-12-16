"""Soal 1a: penelusuran binary search dan interpolation search (indeks mulai 1).

Varian NIM L0125141: d1 = 1 -> KP = 33 (larik P), KQ = 12 (larik Q).
Satu probe = satu perbandingan A(mid) dengan K.
"""

P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]
KP, KQ = 33, 12


def A(larik, k):
    return larik[k - 1]  # indeks mulai 1, seperti pada soal


def keputusan(a, K, mid):
    """Bandingkan A(mid) dengan K; kembalikan (teks keputusan, i baru, j baru)."""
    if a == K:
        return f"{a} = {K}, ketemu, idx = {mid}", None, None
    if a < K:
        return f"{a} < {K}, i <- {mid + 1}", mid + 1, None
    return f"{a} > {K}, j <- {mid - 1}", None, mid - 1


def binary_search(larik, K):
    i, j = 1, len(larik)
    baris = []
    while i <= j:
        mid = (i + j) // 2
        a = A(larik, mid)
        ket, i_baru, j_baru = keputusan(a, K, mid)
        baris.append((i, j, f"floor(({i} + {j}) / 2) = {mid}", a, ket))
        if a == K:
            return mid, baris
        i = i_baru if i_baru is not None else i
        j = j_baru if j_baru is not None else j
    return -1, baris


def interpolation_search(larik, K):
    i, j = 1, len(larik)
    baris = []
    while i <= j:
        ai, aj = A(larik, i), A(larik, j)
        if ai == aj:  # penjaga pembagian nol (tidak terjadi pada data soal)
            mid = i
            rumus = f"A(i) = A(j), mid = i = {mid}"
        else:
            pecahan = (j - i) * (K - ai) / (aj - ai)
            mid = i + (j - i) * (K - ai) // (aj - ai)
            rumus = (f"{i} + floor({j - i}*({K} - {ai}) / ({aj} - {ai})) "
                     f"= {i} + floor({pecahan:.2f}) = {mid}").replace(".", ",")
        if mid < i or mid > j:
            baris.append((i, j, rumus, "-", "mid di luar [i, j], K tidak ada"))
            return -1, baris
        a = A(larik, mid)
        ket, i_baru, j_baru = keputusan(a, K, mid)
        baris.append((i, j, rumus, a, ket))
        if a == K:
            return mid, baris
        i = i_baru if i_baru is not None else i
        j = j_baru if j_baru is not None else j
    return -1, baris


def cetak(judul, hasil):
    idx, baris = hasil
    probe = sum(1 for b in baris if b[3] != "-")
    print(f"\n{judul}")
    print(f"{'langkah':>7} | {'i':>2} | {'j':>2} | {'mid':<60} | {'A(mid)':>6} | keputusan")
    for n, (i, j, m, a, k) in enumerate(baris, 1):
        print(f"{n:>7} | {i:>2} | {j:>2} | {m:<60} | {a!s:>6} | {k}")
    print(f"hasil idx = {idx}, jumlah probe = {probe}")
    return probe


if __name__ == "__main__":
    rekap = {
        "KP = 33 pada P": (cetak("Tabel 1. Binary search, KP = 33 pada P", binary_search(P, KP)),
                           cetak("Tabel 2. Interpolation search, KP = 33 pada P",
                                 interpolation_search(P, KP))),
        "KQ = 12 pada Q": (cetak("Tabel 3. Binary search, KQ = 12 pada Q", binary_search(Q, KQ)),
                           cetak("Tabel 4. Interpolation search, KQ = 12 pada Q",
                                 interpolation_search(Q, KQ))),
    }
    print("\nTabel 5. Rekap jumlah probe")
    print(f"{'':<16} | {'Binary search':>13} | {'Interpolation search':>20}")
    for nama, (b, ip) in rekap.items():
        print(f"{nama:<16} | {b:>13} | {ip:>20}")
