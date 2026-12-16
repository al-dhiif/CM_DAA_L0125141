"""Soal 2b: program dinamis f(k, S) untuk persoalan penugasan.

Varian NIM L0125141: d2 = 4 (matriks ongkos sama dengan bnb_penugasan.py).
  Basis    : f(n + 1, {}) = 0
  Rekurens : f(k, S) = min_{j in S} { C(k, j) + f(k + 1, S - {j}) },  |S| = n + 1 - k
  Dicari   : f(1, {1, ..., n})
"""
from itertools import combinations
from math import factorial

D2 = 4
ASISTEN = "abcd"
C = [
    [11 - D2, 9, 13, 9],
    [12, 2, 14, 12],
    [10, 12, D2 + 2, 5],
    [12, 3, 12, 13],
]


def himpunan(S):
    return "{" + ", ".join(str(j) for j in sorted(S)) + "}"


def program_dinamis(C, cetak=True):
    n = len(C)
    f = {(n + 1, frozenset()): 0}
    pilih = {}
    perbandingan = 0
    for k in range(n, 0, -1):
        if cetak:
            print(f"\nTahap k = {k} (asisten {ASISTEN[k - 1]})")
            print(f"  {'S':<14} | {'C(k, j) + f(k + 1, S - {j})':<52} | {'f(k, S)':>7} | j*")
        ukuran = n + 1 - k
        for S in combinations(range(1, n + 1), ukuran):
            S = frozenset(S)
            calon = []
            for j in sorted(S):
                c = C[k - 1][j - 1]
                sisa = f[(k + 1, S - {j})]
                calon.append((c + sisa, j, f"j={j}: {c} + {sisa} = {c + sisa}"))
            perbandingan += len(calon)
            nilai, j_terbaik, _ = min(calon)
            f[(k, S)] = nilai
            pilih[(k, S)] = j_terbaik
            if cetak:
                print(f"  {himpunan(S):<14} | {'; '.join(t for _, _, t in calon):<52} | "
                      f"{nilai:>7} | {j_terbaik}")
    return f, pilih, perbandingan


def rekonstruksi(f, pilih, n):
    S = frozenset(range(1, n + 1))
    langkah = []
    for k in range(1, n + 1):
        j = pilih[(k, S)]
        langkah.append((k, S, f[(k, S)], j))
        S = S - {j}
    return langkah


if __name__ == "__main__":
    n = len(C)
    f, pilih, banding = program_dinamis(C)
    print("\nRekonstruksi:")
    langkah = rekonstruksi(f, pilih, n)
    for k, S, nilai, j in langkah:
        print(f"  f({k}, {himpunan(S)}) = {nilai} dengan j* = {j} ({ASISTEN[k - 1]} -> {j})")
    total = [C[k - 1][j - 1] for k, _, _, j in langkah]
    print(f"Total = {' + '.join(map(str, total))} = {sum(total)} jam")

    print(f"\nBanyaknya status (termasuk basis): {len(f)}, perbandingan pilihan: {banding}")
    print("\nPerbandingan untuk n = 20:")
    m = 20

    def ribuan(x):
        return f"{x:,}".replace(",", ".")

    print(f"  Brute force     : {m}! = {ribuan(factorial(m))} penugasan")
    print(f"  Program dinamis : 2^{m} = {ribuan(2 ** m)} status, "
          f"n*2^(n-1) = {ribuan(m * 2 ** (m - 1))} pilihan")
    tahun = factorial(m) / 1e9 / (3600 * 24 * 365)
    print(f"  Brute force pada 10^9 penugasan per detik: sekitar {tahun:.0f} tahun")
