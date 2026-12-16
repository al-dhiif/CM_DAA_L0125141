"""Soal 1b: kode interpolation search yang masih salah, beserta masukan pemicunya.

Fungsi interpolation_search di bawah dibiarkan apa adanya (tiga kesalahan):
  - baris 8 : i = mid       -> perulangan tak berhenti (A = Q, K = 12)
  - baris 3 : while i <= j  -> mid di luar indeks, IndexError (A = P, K = 200)
  - baris 4 : bagi A[j] - A[i] tanpa penjaga -> ZeroDivisionError (A = [5], K = 7)
Nomor baris dihitung dari baris "def" sebagai baris 1.

Agar perulangan tak berhenti tidak membuat program macet, putaran dihitung dari luar
dengan sys.settrace; fungsinya sendiri tidak diubah.
"""
import sys


def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j:
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid
        else:
            j = mid - 1
    return -1


BATAS_PUTARAN = 20
BARIS_WHILE = interpolation_search.__code__.co_firstlineno + 2  # baris 3 fungsi


class TidakBerhenti(Exception):
    pass


def jalankan_dengan_batas(fungsi, A, K, batas=BATAS_PUTARAN):
    """Jalankan fungsi; hentikan bila baris while sudah dieksekusi lebih dari `batas` kali."""
    hitung = 0

    def jejak(frame, event, arg):
        nonlocal hitung
        if frame.f_code is not fungsi.__code__:
            return None
        if event == "line" and frame.f_lineno == BARIS_WHILE:
            hitung += 1
            if hitung > batas:
                raise TidakBerhenti(f"dihentikan setelah {batas} putaran, "
                                    f"i={frame.f_locals['i']}, j={frame.f_locals['j']}")
        return jejak

    sys.settrace(jejak)
    try:
        return fungsi(A, K)
    finally:
        sys.settrace(None)


P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]

KASUS = [("Q", Q, 12), ("P", P, 200), ("[5]", [5], 7), ("P", P, 33)]


if __name__ == "__main__":
    print("Kode asli (salah):")
    for nama, A, K in KASUS:
        try:
            hasil = jalankan_dengan_batas(interpolation_search, A, K)
            print(f"  {nama}, K={K} -> {hasil}")
        except TidakBerhenti as e:
            print(f"  {nama}, K={K} -> TIDAK BERHENTI ({e})")
        except Exception as e:  # IndexError, ZeroDivisionError
            print(f"  {nama}, K={K} -> {type(e).__name__}: {e}")
