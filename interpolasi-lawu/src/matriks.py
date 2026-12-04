"""Penyajian matriks Vandermonde V (dan sistem V a = y) sebagai teks yang rapi."""
import numpy as np

KOLOM_PER_BLOK = 6        # 12 kolom dibagi dua blok agar muat di lebar terminal (88 karakter)


def _fmt(v, mode):
    return f"{v:.4f}" if mode == "tetap" else f"{v:.3e}"


def teks_matriks(V, nama_kolom_awal="a", mode="sains", kolom_per_blok=KOLOM_PER_BLOK):
    """Cetak matriks V per blok kolom. Kolom ke-j berpadanan dengan koefisien a_j (pangkat u^j)."""
    n_baris, n_kol = V.shape
    sel = [[_fmt(V[i, j], mode) for j in range(n_kol)] for i in range(n_baris)]
    lebar = max(len(s) for r in sel for s in r)
    blok = []
    for awal in range(0, n_kol, kolom_per_blok):
        akhir = min(awal + kolom_per_blok, n_kol)
        kepala = "      " + " ".join(f"{f'u^{j}':>{lebar}}" for j in range(awal, akhir))
        baris = [kepala]
        for i in range(n_baris):
            baris.append(f"{f'i={i}':>5} " + " ".join(f"{sel[i][j]:>{lebar}}" for j in range(awal, akhir)))
        blok.append(f"Kolom u^{awal} sampai u^{akhir - 1}:\n" + "\n".join(baris))
    return "\n\n".join(blok)


def _suku(a, nama="u", n_awal=3):
    """Tulis P(u) = a0 + a1 u + ... + an u^n dengan nilai koefisien (n_awal suku pertama dan suku terakhir)."""
    n = len(a)
    def t(k):
        pangkat = "" if k == 0 else (f" {nama}" if k == 1 else f" {nama}^{k}")
        return f"({a[k]:.6e}){pangkat}"
    return " + ".join(t(k) for k in range(n_awal)) + " + ... + " + t(n - 1)


def teks_sistem(model, mode_V, x_contoh=None, y_contoh=None):
    """Langkah demi langkah Metode Langsung: titik data -> V -> V a = y -> a -> P(x) -> verifikasi."""
    V = model.V
    n = V.shape[0]
    u = model._ke_u(model.x)
    L = []
    # Langkah 1
    L.append(f"Langkah 1. Titik interpolasi ({n} titik, jadi polinomial orde {n - 1}):")
    L.append(f"{'i':>3} {'x_i (km)':>10} {'y_i (mdpl)':>12}")
    for i in range(n):
        L.append(f"{i:>3} {model.x[i]:>10.4f} {model.y[i]:>12.1f}")
    # Langkah 2
    L.append("")
    if model.normalisasi:
        L.append(f"Langkah 2. Normalisasi: u_i = (x_i - x_0)/(x_n - x_0) = (x_i - {model.geser:.4f}) / {model.skala:.4f}, sehingga u berada di [0, 1].")
    else:
        L.append("Langkah 2. Tanpa normalisasi: u_i = x_i (km).")
    L.append("           " + "u = [" + ", ".join(f"{v:.4f}" for v in u) + "]")
    # Langkah 3
    L.append("")
    L.append("Langkah 3. Bentuk polinomial P(u) = a_0 + a_1 u + a_2 u^2 + ... + a_n u^n, lalu syaratkan P(u_i) = y_i untuk setiap i.")
    L.append("           Tiap titik menghasilkan satu persamaan linear dalam a_0 ... a_n, misalnya:")
    for i in (0, 1, n - 1):
        L.append(f"           i={i}: a_0 + a_1({u[i]:.4f}) + a_2({u[i]:.4f})^2 + ... + a_{n-1}({u[i]:.4f})^{n-1} = {model.y[i]:.1f}")
    # Langkah 4
    L.append("")
    L.append("Langkah 4. Susun semua persamaan menjadi matriks Vandermonde V, dengan V[i, j] = u_i^j (kolom ke-j berpadanan dengan a_j):")
    L.append(f"           ukuran V = {n} x {n}")
    L.append("")
    L.append(teks_matriks(V, mode=mode_V))
    # Langkah 5
    L.append("")
    L.append("Langkah 5. Tuliskan sistem V a = y, dengan a = [a_0 ... a_n]^T tak diketahui dan y = [y_0 ... y_n]^T ketinggian titik interpolasi:")
    L.append("           y = [" + ", ".join(f"{v:.1f}" for v in model.y) + "]")
    # Langkah 6
    L.append("")
    L.append(f"Langkah 6. Periksa kondisi sistem: bilangan kondisi cond(V) = {model.kondisi:.2e}.")
    L.append("           Semakin besar nilainya, semakin sensitif koefisien a terhadap galat pembulatan.")
    # Langkah 7
    L.append("")
    L.append("Langkah 7. Selesaikan V a = y (numpy.linalg.solve) sehingga diperoleh koefisien:")
    L.append(f"{'j':>3} {'a_j':>18}")
    for j in range(n):
        L.append(f"{j:>3} {model.a[j]:>18.8e}")
    # Langkah 8
    L.append("")
    L.append("Langkah 8. Polinomial interpolasi hasil:")
    L.append("           P(u) = " + _suku(model.a))
    # Langkah 9
    res_sistem = float(np.max(np.abs(V @ model.a - model.y)))
    res_titik = float(np.max(np.abs(model(model.x) - model.y)))
    L.append("")
    L.append("Langkah 9. Verifikasi bahwa kurva melewati semua titik interpolasi:")
    L.append(f"           maks |V a - y| = {res_sistem:.3e} m;  maks |P(x_i) - y_i| = {res_titik:.3e} m.")
    # Langkah 10
    if x_contoh is not None:
        uq = float(model._ke_u(x_contoh))
        pq = float(model(x_contoh))
        L.append("")
        L.append("Langkah 10. Contoh penaksiran pada titik uji pertama (evaluasi bersarang / Horner):")
        L.append(f"           x = {x_contoh:.4f} km  ->  u = {uq:.6f}  ->  P(u) = {pq:.4f} mdpl")
        if y_contoh is not None:
            L.append(f"           ketinggian asli = {y_contoh:.1f} mdpl;  galat absolut = {abs(y_contoh - pq):.4f} m.")
    return "\n".join(L)


def teks_langkah_newton(nw, x_contoh=None, y_contoh=None):
    n = len(nw.x)
    L = [f"Langkah 1. Titik interpolasi: {n} titik (x_i, y_i), sama dengan yang dipakai Metode Langsung.",
         "Langkah 2. Selisih terbagi orde 0: f[x_i] = y_i.",
         "Langkah 3. Selisih terbagi orde k: f[x_i..x_(i+k)] = (f[x_(i+1)..x_(i+k)] - f[x_i..x_(i+k-1)]) / (x_(i+k) - x_i).",
         "           Tabel lengkap tersimpan di hasil/tabel_selisih_terbagi.csv.",
         "Langkah 4. Koefisien Newton b_k = baris pertama tabel, yaitu f[x_0..x_k]:"]
    L.append("           " + ", ".join(f"b{k}={nw.b[k]:.6g}" for k in range(n)))
    L.append("Langkah 5. P(x) = b_0 + b_1(x-x_0) + b_2(x-x_0)(x-x_1) + ... + b_n(x-x_0)...(x-x_(n-1)).")
    if x_contoh is not None:
        L.append(f"Langkah 6. Contoh pada x = {x_contoh:.4f} km (evaluasi bersarang): P(x) = {float(nw(x_contoh)):.4f} mdpl"
                 + (f"; ketinggian asli {y_contoh:.1f} mdpl." if y_contoh is not None else "."))
    return "\n".join(L)


def teks_langkah_linear(ln, x_contoh=None, y_contoh=None):
    L = ["Langkah 1. Titik interpolasi yang sama menghasilkan 11 selang; tiap selang punya gradien m_i = (y_(i+1) - y_i)/(x_(i+1) - x_i).",
         "Langkah 2. Untuk x yang dicari, tentukan selang [x_i, x_(i+1)] yang mengapit x.",
         "Langkah 3. P1(x) = y_i + m_i (x - x_i)."]
    if x_contoh is not None:
        i = int(np.clip(np.searchsorted(ln.x, x_contoh, side="right") - 1, 0, len(ln.x) - 2))
        L.append(f"Langkah 4. Contoh pada x = {x_contoh:.4f} km: selang ke-{i} [{ln.x[i]:.4f}; {ln.x[i + 1]:.4f}], "
                 f"m = {ln.gradien[i]:.4f} mdpl/km, P1(x) = {float(ln(x_contoh)):.4f} mdpl"
                 + (f"; ketinggian asli {y_contoh:.1f} mdpl." if y_contoh is not None else "."))
    return "\n".join(L)


def tulis_csv_matriks(path, V):
    """Simpan V dengan presisi penuh: baris i, kolom u^0 ... u^n."""
    import csv
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["i", *[f"u^{j}" for j in range(V.shape[1])]])
        for i in range(V.shape[0]):
            w.writerow([i, *[f"{V[i, j]:.12e}" for j in range(V.shape[1])]])
