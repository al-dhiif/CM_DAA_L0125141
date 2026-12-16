def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:
        if A[i] == A[j]:
            return i
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1
    return -1


P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]

KASUS = [("P", P, 33), ("Q", Q, 12), ("P", P, 50), ("P", P, 200), ("Q", Q, 10),
         ("[5]", [5], 7), ("[4,4,4]", [4, 4, 4], 4), ("[]", [], 1)]


def uji_menyeluruh():
    for A in (P, Q):
        for K in range(-5, 2100):
            idx = interpolation_search(A, K)
            harap = A.index(K) if K in A else -1
            if idx != harap:
                return f"GAGAL pada K = {K}: dapat {idx}, harusnya {harap}"
    return "LULUS"


if __name__ == "__main__":
    print("Kode perbaikan (indeks mulai 0):")
    for nama, A, K in KASUS:
        print(f"  {nama}, K={K} -> {interpolation_search(A, K)}")
    print(f"  Uji semua K dari -5 sampai 2099 pada P dan Q: {uji_menyeluruh()}")
