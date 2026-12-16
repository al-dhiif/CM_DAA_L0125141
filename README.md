# CM_DAA_L0125141 — Case Method Desain & Analisis Algoritma 2026

Alyaa Nadhiifah Widyaningrum (L0125141), kelas D. Varian NIM: d1 = 1, d2 = 4, d3 = (1 + 4) mod 10 = 5.

| Varian | Nilai |
|---|---|
| Soal 1 | KP = 33, KQ = 12 |
| Soal 2 | ongkos a ke Kelas 1 = 11 − 4 = 7, c ke Kelas 3 = 4 + 2 = 6 |
| Soal 3 | tol B-T = 2(5) + 4 = 14 menit |
| Soal 4 | d1 mod 4 = 1 → branch and bound |

Semua kode memakai Python 3.10+ tanpa pustaka tambahan. Gambar pohon (`.png`) sudah disertakan; untuk membuat ulang, skrip memakai Graphviz bila ada, atau matplotlib bila Graphviz tidak terpasang.

| Folder | Isi | Perintah |
|---|---|---|
| `soal1/` | Penelusuran binary & interpolation search, kode bug asli, kode perbaikan | `python soal1/penelusuran.py`, `python soal1/bug_asli.py`, `python soal1/interpolasi_perbaikan.py` |
| `soal2/` | Branch and bound matriks tereduksi, program dinamis f(k, S), pohon ruang status | `python soal2/bnb_penugasan.py`, `python soal2/dp_penugasan.py`, `python soal2/pohon_bnb.py` |
| `soal3/` | UCS, A*, h*(n) dengan Dijkstra, A* untuk semua d3, uji usulan h(B) = 4 | `python soal3/rute_ambulan.py` |
| `soal4/` | Branch and bound penjadwalan tugas (n = 5 dan kasus 3, n = 8) vs tiga greedy tim, brute force, pohon ruang status | `python soal4/branch_and_bound.py`, `python soal4/pohon_bnb.py` |

`soal4/tim/` berisi salinan `perhitungan_algoritma.py` dari repo tim
[al-dhiif/OptimasiPenjadwalanTugas-ProjectDAA](https://github.com/al-dhiif/OptimasiPenjadwalanTugas-ProjectDAA) (commit 625fbcb),
dipakai agar perbandingan memakai implementasi greedy tim yang sama persis.
