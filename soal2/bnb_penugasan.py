"""Soal 2a: branch and bound dengan matriks tereduksi untuk persoalan penugasan.

Varian NIM L0125141: d2 = 4 -> ongkos a ke Kelas 1 = 11 - 4 = 7, c ke Kelas 3 = 4 + 2 = 6.
Konvensi:
  - aras k menugaskan asisten ke-k (a, b, c, d) ke salah satu kelas yang belum terpakai;
  - anak R dari simpul induk: baris asisten dan kolom kelas di-set INF, lalu direduksi;
    c(R) = c(induk) + A(i, j) + r, dengan A matriks tereduksi induk dan r total pengurang;
  - simpul-E dipilih dengan c terkecil (seri: nomor simpul terkecil);
  - pencarian berhenti ketika simpul-E adalah daun.
"""
import heapq

INF = float("inf")
D2 = 4
ASISTEN = "abcd"
C = [
    [11 - D2, 9, 13, 9],   # a
    [12, 2, 14, 12],       # b
    [10, 12, D2 + 2, 5],   # c
    [12, 3, 12, 13],       # d
]


def reduksi(M):
    """Reduksi baris lalu kolom; kembalikan (matriks baru, total pengurang, rincian)."""
    M = [row[:] for row in M]
    n = len(M)
    total, rinci = 0, []
    for i in range(n):
        m = min(M[i])
        if 0 < m < INF:
            M[i] = [x - m for x in M[i]]
            total += m
            rinci.append(f"baris {ASISTEN[i]}: {m}")
    for j in range(n):
        m = min(M[i][j] for i in range(n))
        if 0 < m < INF:
            for i in range(n):
                M[i][j] -= m
            total += m
            rinci.append(f"kolom {j + 1}: {m}")
    return M, total, rinci


def anak(M, i, j):
    """Matriks anak: baris i dan kolom j menjadi INF, lalu direduksi."""
    N = [row[:] for row in M]
    for k in range(len(N)):
        N[i][k] = INF
        N[k][j] = INF
    return reduksi(N)


def fmt(x):
    return "INF" if x == INF else str(x)


def cetak_matriks(M):
    print("        " + "".join(f"{'Kelas ' + str(j + 1):>9}" for j in range(len(M))))
    for i, row in enumerate(M):
        print(f"    {ASISTEN[i]}   " + "".join(f"{fmt(x):>9}" for x in row))


def branch_and_bound(C, cetak=True):
    n = len(C)
    M0, r0, rinci0 = reduksi(C)
    simpul = [dict(no=1, induk=None, tugas=(), M=M0, c=r0, E=0)]
    hidup = [(r0, 1)]
    if cetak:
        print(f"Reduksi akar: {', '.join(rinci0)} -> c(1) = {r0}")
    urut = 0
    while hidup:
        _, no = heapq.heappop(hidup)
        e = simpul[no - 1]
        urut += 1
        e["E"] = urut
        k = len(e["tugas"])
        if cetak:
            tg = ", ".join(f"{ASISTEN[a]}->{j + 1}" for a, j in enumerate(e["tugas"])) or "akar"
            sisa = ", ".join(f"{s} ({fmt(simpul[s - 1]['c'])})" for _, s in sorted(hidup, key=lambda x: x[1]))
            print(f"\nSimpul-E ke-{urut}: simpul {no} ({tg}, c = {e['c']})")
            print(f"  Simpul hidup lain: {sisa or '-'}")
            print("  Matriks tereduksi:")
            cetak_matriks(e["M"])
        if k == n:
            if cetak:
                print("  Simpul ini daun, pencarian berhenti.")
            return simpul, e
        if cetak:
            print(f"  {'Simpul':>6} | {'Penugasan':<9} | {'A(i,j)':>6} | {'Pengurang':<22} | {'r':>3} | c")
        for j in range(n):
            if j in e["tugas"]:
                continue
            a = e["M"][k][j]
            M, r, rinci = anak(e["M"], k, j)
            c = e["c"] + a + r
            s = dict(no=len(simpul) + 1, induk=no, tugas=e["tugas"] + (j,), M=M, c=c, E=0,
                     A=a, r=r)
            simpul.append(s)
            heapq.heappush(hidup, (c, s["no"]))
            if cetak:
                print(f"  {s['no']:>6} | {ASISTEN[k] + ' -> ' + str(j + 1):<9} | {fmt(a):>6} | "
                      f"{', '.join(rinci) or 'tidak ada':<22} | {r:>3} | "
                      f"{e['c']} + {fmt(a)} + {r} = {fmt(c)}")
    return simpul, None


if __name__ == "__main__":
    print("Matriks ongkos (d2 = 4):")
    cetak_matriks(C)
    simpul, daun = branch_and_bound(C)
    total = sum(C[i][j] for i, j in enumerate(daun["tugas"]))
    print("\nHasil: " + ", ".join(f"{ASISTEN[i]} -> Kelas {j + 1}" for i, j in enumerate(daun["tugas"])))
    print(f"Total ongkos = {' + '.join(str(C[i][j]) for i, j in enumerate(daun['tugas']))} = {total} jam")
    print(f"Simpul dibangkitkan: {len(simpul)} (termasuk akar), "
          f"simpul-E: {sum(1 for s in simpul if s['E'])}")
