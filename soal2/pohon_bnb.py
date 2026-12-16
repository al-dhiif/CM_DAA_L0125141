"""Soal 2a: gambar pohon ruang status branch and bound (Gambar 1).

Menulis pohon_bnb.dot. Jika Graphviz (perintah `dot`) terpasang, PNG dibuat dengan Graphviz;
jika tidak, PNG digambar dengan matplotlib (bila tersedia).
Garis tebal: jalur solusi. E1-E6: urutan simpul-E.
"""
import os
import shutil
import subprocess

from bnb_penugasan import ASISTEN, C, branch_and_bound

FOLDER = os.path.dirname(os.path.abspath(__file__))
NAMA = "pohon_bnb"


def label(s):
    if s["induk"] is None:
        teks = "1\nakar"
    else:
        k = len(s["tugas"]) - 1
        teks = f"{s['no']}\n{ASISTEN[k]}->{s['tugas'][-1] + 1}"
    teks += f"\nc={s['c']}"
    if s["E"]:
        teks += f"\nE{s['E']}"
    return teks


def jalur_solusi(simpul, daun):
    jalur, s = set(), daun
    while s is not None:
        jalur.add(s["no"])
        s = simpul[s["induk"] - 1] if s["induk"] else None
    return jalur


def tulis_dot(simpul, jalur, berkas):
    baris = ["digraph pohon {", '  node [shape=box, fontname="Helvetica", fontsize=10];']
    for s in simpul:
        gaya = ', penwidth=2.5' if s["no"] in jalur else ""
        isi = "" if s["E"] else ", style=dashed"
        baris.append(f'  n{s["no"]} [label="{label(s)}"{gaya}{isi}];')
    for s in simpul:
        if s["induk"]:
            tebal = " [penwidth=2.5]" if s["no"] in jalur else ""
            baris.append(f"  n{s['induk']} -> n{s['no']}{tebal};")
    baris.append("}")
    with open(berkas, "w", encoding="utf-8") as f:
        f.write("\n".join(baris) + "\n")


def gambar_matplotlib(simpul, jalur, berkas):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    anak = {s["no"]: [] for s in simpul}
    for s in simpul:
        if s["induk"]:
            anak[s["induk"]].append(s["no"])
    posisi, x = {}, [0]

    def tata(no, aras):
        if not anak[no]:
            posisi[no] = (x[0], -aras)
            x[0] += 1
        else:
            for a in anak[no]:
                tata(a, aras + 1)
            xs = [posisi[a][0] for a in anak[no]]
            posisi[no] = ((min(xs) + max(xs)) / 2, -aras)

    tata(1, 0)
    lebar = max(p[0] for p in posisi.values()) + 1
    dalam = -min(p[1] for p in posisi.values()) + 1
    fig, ax = plt.subplots(figsize=(1.3 * lebar + 1, 1.6 * dalam + 0.5))
    for s in simpul:
        if s["induk"]:
            (x1, y1), (x2, y2) = posisi[s["induk"]], posisi[s["no"]]
            ax.plot([x1, x2], [y1, y2], color="black", lw=2.5 if s["no"] in jalur else 0.8, zorder=1)
    for s in simpul:
        xx, yy = posisi[s["no"]]
        ax.text(xx, yy, label(s), ha="center", va="center", fontsize=8, zorder=2,
                bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="black",
                          lw=2.2 if s["no"] in jalur else 0.8,
                          ls="-" if s["E"] else "--"))
    ax.set_xlim(-0.7, lebar - 0.3)
    ax.set_ylim(-dalam + 0.4, 0.6)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(berkas, dpi=150)
    plt.close(fig)


def buat_gambar(simpul, daun, folder=FOLDER, nama=NAMA):
    jalur = jalur_solusi(simpul, daun)
    dot = os.path.join(folder, nama + ".dot")
    png = os.path.join(folder, nama + ".png")
    tulis_dot(simpul, jalur, dot)
    print(f"Ditulis: {dot}")
    if shutil.which("dot"):
        subprocess.run(["dot", "-Tpng", dot, "-o", png], check=True)
        print(f"Ditulis (Graphviz): {png}")
    else:
        try:
            gambar_matplotlib(simpul, jalur, png)
            print(f"Ditulis (matplotlib, Graphviz tidak ditemukan): {png}")
        except ImportError:
            print("Graphviz dan matplotlib tidak tersedia; hanya berkas .dot yang dibuat.")


if __name__ == "__main__":
    simpul, daun = branch_and_bound(C, cetak=False)
    buat_gambar(simpul, daun)
