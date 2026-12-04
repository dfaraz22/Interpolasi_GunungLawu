# Ringkasan Hasil Interpolasi Profil Ketinggian Gunung Lawu via Candi Cetho

## 1. Data
- Titik rekaman GPX: **652** titik; panjang jalur (Haversine): **8,118 km**.
- Rentang ketinggian: 1.435,2 sampai 3.209,5 mdpl.
- Jarak antartitik: 9,9 sampai 47,1 m (median 12,2 m); titik duplikat: 0; dugaan pencilan (kemiringan antarlangkah > 100%): 0.
- Titik interpolasi: **12** (polinomial orde 11); titik uji: **5**.

## 2. Evaluasi pada titik uji
| Metode                      | RMSE (m) | Rata-rata galat absolut (m) | Galat absolut maks (m) |
|:----------------------------|---------:|----------------------------:|-----------------------:|
| Newton                      |   25,178 |                      20,519 |                 42,012 |
| Langsung (x mentah)         |   25,178 |                      20,519 |                 42,012 |
| Langsung (x ternormalisasi) |   25,178 |                      20,519 |                 42,012 |
| Linear                      |   21,785 |                      18,976 |                 33,877 |

## 3. Evaluasi tambahan pada seluruh titik rekaman di luar titik interpolasi
| Metode                      | RMSE (m) | Galat absolut maks (m) | Lokasi galat maks (km) |
|:----------------------------|---------:|-----------------------:|-----------------------:|
| Newton                      |   48,603 |                227,511 |                  0,240 |
| Langsung (x mentah)         |   48,603 |                227,511 |                  0,240 |
| Langsung (x ternormalisasi) |   48,603 |                227,511 |                  0,240 |
| Linear                      |   17,207 |                 59,745 |                  2,659 |

## 4. Newton dibandingkan dengan Metode Langsung
| Bentuk x pada Metode Langsung | Bilangan kondisi V | Selisih maks dengan Newton (m) | Waktu Langsung (ms) |
|:------------------------------|-------------------:|-------------------------------:|--------------------:|
| x mentah                      |           2,18e+13 |                       4,87e-07 |              0,0496 |
| x ternormalisasi              |           8,82e+08 |                       1,55e-06 |              0,0491 |

Waktu hitung Newton (membentuk koefisien + evaluasi grid): 0,0491 ms; interpolasi linear: 0,0317 ms.

## 5. Penjelasan ketiga metode
**a. Newton selisih terbagi (metode utama).** Membentuk satu polinomial orde 11 yang melewati 12 titik interpolasi dalam bentuk P(x) = b0 + b1(x-x0) + b2(x-x0)(x-x1) + ... . Koefisien b_k diperoleh bertahap dari tabel selisih terbagi, tanpa menyelesaikan sistem persamaan, sehingga hanya memuat pembagian dan pengurangan. Kelebihan: stabil secara numerik, mudah diperbarui bila titik bertambah. Kekurangan: polinomial orde tinggi dapat berosilasi di dekat ujung rentang (fenomena Runge).

**b. Metode Langsung (pembanding 1).** Mencari koefisien polinomial bentuk baku a0 + a1 u + ... + an u^n dengan menuliskan syarat P(u_i) = y_i untuk tiap titik, sehingga terbentuk sistem linear V a = y dengan V matriks Vandermonde (12 x 12). Secara teori polinomialnya sama persis dengan Newton karena polinomial yang melewati n+1 titik berbeda bersifat tunggal. Kekurangan: V berkondisi buruk (bilangan kondisi 2,18e+13 pada x mentah, 8,82e+08 setelah normalisasi), sehingga hasil rentan terhadap galat pembulatan.

**c. Interpolasi linear (pembanding 2).** Menghubungkan tiap dua titik interpolasi berurutan dengan garis lurus: P1(x) = y_i + m_i (x - x_i), m_i = (y_(i+1) - y_i)/(x_(i+1) - x_i). Menghasilkan 11 ruas garis. Kelebihan: sederhana, cepat, tidak berosilasi, dan kurvanya tidak pernah keluar dari rentang ketinggian titik pengapitnya. Kekurangan: kurva patah di tiap titik interpolasi dan tidak menangkap lengkung di antara titik.

## 6. Langkah perhitungan Metode Langsung (matriks Vandermonde)
Sistem yang diselesaikan: V a = y, dengan V[i, j] = u_i^j (i, j = 0 ... 11).

### Bentuk x mentah

```
Langkah 1. Titik interpolasi (12 titik, jadi polinomial orde 11):
  i   x_i (km)   y_i (mdpl)
  0     0.0000       1435.2
  1     0.7376       1527.6
  2     1.4785       1684.4
  3     2.2087       1927.1
  4     2.9550       2199.4
  5     3.6882       2445.6
  6     4.4265       2720.8
  7     5.1756       2889.1
  8     5.8992       2941.1
  9     6.6358       3050.2
 10     7.3778       3137.4
 11     8.1178       3209.5

Langkah 2. Tanpa normalisasi: u_i = x_i (km).
           u = [0.0000, 0.7376, 1.4785, 2.2087, 2.9550, 3.6882, 4.4265, 5.1756, 5.8992, 6.6358, 7.3778, 8.1178]

Langkah 3. Bentuk polinomial P(u) = a_0 + a_1 u + a_2 u^2 + ... + a_n u^n, lalu syaratkan P(u_i) = y_i untuk setiap i.
           Tiap titik menghasilkan satu persamaan linear dalam a_0 ... a_n, misalnya:
           i=0: a_0 + a_1(0.0000) + a_2(0.0000)^2 + ... + a_11(0.0000)^11 = 1435.2
           i=1: a_0 + a_1(0.7376) + a_2(0.7376)^2 + ... + a_11(0.7376)^11 = 1527.6
           i=11: a_0 + a_1(8.1178) + a_2(8.1178)^2 + ... + a_11(8.1178)^11 = 3209.5

Langkah 4. Susun semua persamaan menjadi matriks Vandermonde V, dengan V[i, j] = u_i^j (kolom ke-j berpadanan dengan a_j):
           ukuran V = 12 x 12

Kolom u^0 sampai u^5:
            u^0       u^1       u^2       u^3       u^4       u^5
  i=0 1.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00
  i=1 1.000e+00 7.376e-01 5.440e-01 4.012e-01 2.959e-01 2.183e-01
  i=2 1.000e+00 1.478e+00 2.186e+00 3.232e+00 4.778e+00 7.064e+00
  i=3 1.000e+00 2.209e+00 4.878e+00 1.078e+01 2.380e+01 5.257e+01
  i=4 1.000e+00 2.955e+00 8.732e+00 2.580e+01 7.625e+01 2.253e+02
  i=5 1.000e+00 3.688e+00 1.360e+01 5.017e+01 1.850e+02 6.825e+02
  i=6 1.000e+00 4.427e+00 1.959e+01 8.674e+01 3.839e+02 1.700e+03
  i=7 1.000e+00 5.176e+00 2.679e+01 1.386e+02 7.175e+02 3.714e+03
  i=8 1.000e+00 5.899e+00 3.480e+01 2.053e+02 1.211e+03 7.144e+03
  i=9 1.000e+00 6.636e+00 4.403e+01 2.922e+02 1.939e+03 1.287e+04
 i=10 1.000e+00 7.378e+00 5.443e+01 4.016e+02 2.963e+03 2.186e+04
 i=11 1.000e+00 8.118e+00 6.590e+01 5.349e+02 4.343e+03 3.525e+04

Kolom u^6 sampai u^11:
            u^6       u^7       u^8       u^9      u^10      u^11
  i=0 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00
  i=1 1.610e-01 1.187e-01 8.758e-02 6.460e-02 4.765e-02 3.514e-02
  i=2 1.044e+01 1.544e+01 2.283e+01 3.375e+01 4.990e+01 7.378e+01
  i=3 1.161e+02 2.564e+02 5.664e+02 1.251e+03 2.763e+03 6.103e+03
  i=4 6.658e+02 1.967e+03 5.814e+03 1.718e+04 5.077e+04 1.500e+05
  i=5 2.517e+03 9.284e+03 3.424e+04 1.263e+05 4.658e+05 1.718e+06
  i=6 7.523e+03 3.330e+04 1.474e+05 6.525e+05 2.888e+06 1.279e+07
  i=7 1.922e+04 9.948e+04 5.149e+05 2.665e+06 1.379e+07 7.138e+07
  i=8 4.214e+04 2.486e+05 1.467e+06 8.652e+06 5.104e+07 3.011e+08
  i=9 8.538e+04 5.666e+05 3.760e+06 2.495e+07 1.656e+08 1.099e+09
 i=10 1.613e+05 1.190e+06 8.779e+06 6.477e+07 4.778e+08 3.525e+09
 i=11 2.862e+05 2.323e+06 1.886e+07 1.531e+08 1.243e+09 1.009e+10

Langkah 5. Tuliskan sistem V a = y, dengan a = [a_0 ... a_n]^T tak diketahui dan y = [y_0 ... y_n]^T ketinggian titik interpolasi:
           y = [1435.2, 1527.6, 1684.4, 1927.1, 2199.4, 2445.6, 2720.8, 2889.1, 2941.1, 3050.2, 3137.4, 3209.5]

Langkah 6. Periksa kondisi sistem: bilangan kondisi cond(V) = 2.18e+13.
           Semakin besar nilainya, semakin sensitif koefisien a terhadap galat pembulatan.

Langkah 7. Selesaikan V a = y (numpy.linalg.solve) sehingga diperoleh koefisien:
  j                a_j
  0     1.43519200e+03
  1    -2.21519331e+03
  2     8.91689640e+03
  3    -1.37899371e+04
  4     1.15932407e+04
  5    -5.89832009e+03
  6     1.91819556e+03
  7    -4.07639224e+02
  8     5.63321133e+01
  9    -4.87637846e+00
 10     2.40106255e-01
 11    -5.13091969e-03

Langkah 8. Polinomial interpolasi hasil:
           P(u) = (1.435192e+03) + (-2.215193e+03) u + (8.916896e+03) u^2 + ... + (-5.130920e-03) u^11

Langkah 9. Verifikasi bahwa kurva melewati semua titik interpolasi:
           maks |V a - y| = 8.965e-08 m;  maks |P(x_i) - y_i| = 9.079e-08 m.

Langkah 10. Contoh penaksiran pada titik uji pertama (evaluasi bersarang / Horner):
           x = 1.1002 km  ->  u = 1.100238  ->  P(u) = 1621.6054 mdpl
           ketinggian asli = 1591.6 mdpl;  galat absolut = 30.0474 m.
```

### Bentuk x ternormalisasi

```
Langkah 1. Titik interpolasi (12 titik, jadi polinomial orde 11):
  i   x_i (km)   y_i (mdpl)
  0     0.0000       1435.2
  1     0.7376       1527.6
  2     1.4785       1684.4
  3     2.2087       1927.1
  4     2.9550       2199.4
  5     3.6882       2445.6
  6     4.4265       2720.8
  7     5.1756       2889.1
  8     5.8992       2941.1
  9     6.6358       3050.2
 10     7.3778       3137.4
 11     8.1178       3209.5

Langkah 2. Normalisasi: u_i = (x_i - x_0)/(x_n - x_0) = (x_i - 0.0000) / 8.1178, sehingga u berada di [0, 1].
           u = [0.0000, 0.0909, 0.1821, 0.2721, 0.3640, 0.4543, 0.5453, 0.6376, 0.7267, 0.8174, 0.9088, 1.0000]

Langkah 3. Bentuk polinomial P(u) = a_0 + a_1 u + a_2 u^2 + ... + a_n u^n, lalu syaratkan P(u_i) = y_i untuk setiap i.
           Tiap titik menghasilkan satu persamaan linear dalam a_0 ... a_n, misalnya:
           i=0: a_0 + a_1(0.0000) + a_2(0.0000)^2 + ... + a_11(0.0000)^11 = 1435.2
           i=1: a_0 + a_1(0.0909) + a_2(0.0909)^2 + ... + a_11(0.0909)^11 = 1527.6
           i=11: a_0 + a_1(1.0000) + a_2(1.0000)^2 + ... + a_11(1.0000)^11 = 3209.5

Langkah 4. Susun semua persamaan menjadi matriks Vandermonde V, dengan V[i, j] = u_i^j (kolom ke-j berpadanan dengan a_j):
           ukuran V = 12 x 12

Kolom u^0 sampai u^5:
            u^0       u^1       u^2       u^3       u^4       u^5
  i=0 1.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00
  i=1 1.000e+00 9.086e-02 8.255e-03 7.501e-04 6.815e-05 6.192e-06
  i=2 1.000e+00 1.821e-01 3.317e-02 6.041e-03 1.100e-03 2.004e-04
  i=3 1.000e+00 2.721e-01 7.403e-02 2.014e-02 5.480e-03 1.491e-03
  i=4 1.000e+00 3.640e-01 1.325e-01 4.824e-02 1.756e-02 6.392e-03
  i=5 1.000e+00 4.543e-01 2.064e-01 9.379e-02 4.261e-02 1.936e-02
  i=6 1.000e+00 5.453e-01 2.973e-01 1.621e-01 8.841e-02 4.821e-02
  i=7 1.000e+00 6.376e-01 4.065e-01 2.592e-01 1.652e-01 1.053e-01
  i=8 1.000e+00 7.267e-01 5.281e-01 3.838e-01 2.789e-01 2.027e-01
  i=9 1.000e+00 8.174e-01 6.682e-01 5.462e-01 4.465e-01 3.650e-01
 i=10 1.000e+00 9.088e-01 8.260e-01 7.507e-01 6.823e-01 6.201e-01
 i=11 1.000e+00 1.000e+00 1.000e+00 1.000e+00 1.000e+00 1.000e+00

Kolom u^6 sampai u^11:
            u^6       u^7       u^8       u^9      u^10      u^11
  i=0 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00 0.000e+00
  i=1 5.626e-07 5.112e-08 4.644e-09 4.220e-10 3.834e-11 3.483e-12
  i=2 3.650e-05 6.647e-06 1.211e-06 2.205e-07 4.015e-08 7.313e-09
  i=3 4.057e-04 1.104e-04 3.003e-05 8.172e-06 2.223e-06 6.050e-07
  i=4 2.327e-03 8.469e-04 3.083e-04 1.122e-04 4.085e-05 1.487e-05
  i=5 8.796e-03 3.996e-03 1.816e-03 8.249e-04 3.748e-04 1.703e-04
  i=6 2.629e-02 1.433e-02 7.817e-03 4.262e-03 2.324e-03 1.267e-03
  i=7 6.716e-02 4.282e-02 2.730e-02 1.741e-02 1.110e-02 7.076e-03
  i=8 1.473e-01 1.070e-01 7.777e-02 5.652e-02 4.107e-02 2.985e-02
  i=9 2.984e-01 2.439e-01 1.994e-01 1.630e-01 1.332e-01 1.089e-01
 i=10 5.636e-01 5.122e-01 4.655e-01 4.231e-01 3.845e-01 3.495e-01
 i=11 1.000e+00 1.000e+00 1.000e+00 1.000e+00 1.000e+00 1.000e+00

Langkah 5. Tuliskan sistem V a = y, dengan a = [a_0 ... a_n]^T tak diketahui dan y = [y_0 ... y_n]^T ketinggian titik interpolasi:
           y = [1435.2, 1527.6, 1684.4, 1927.1, 2199.4, 2445.6, 2720.8, 2889.1, 2941.1, 3050.2, 3137.4, 3209.5]

Langkah 6. Periksa kondisi sistem: bilangan kondisi cond(V) = 8.82e+08.
           Semakin besar nilainya, semakin sensitif koefisien a terhadap galat pembulatan.

Langkah 7. Selesaikan V a = y (numpy.linalg.solve) sehingga diperoleh koefisien:
  j                a_j
  0     1.43519200e+03
  1    -1.79824693e+04
  2     5.87609916e+05
  3    -7.37692519e+06
  4     5.03449191e+07
  5    -2.07929845e+08
  6     5.48932665e+08
  7    -9.46977930e+08
  8     1.06232557e+09
  9    -7.46511828e+08
 10     2.98387388e+08
 11    -5.17618636e+07

Langkah 8. Polinomial interpolasi hasil:
           P(u) = (1.435192e+03) + (-1.798247e+04) u + (5.876099e+05) u^2 + ... + (-5.176186e+07) u^11

Langkah 9. Verifikasi bahwa kurva melewati semua titik interpolasi:
           maks |V a - y| = 8.965e-08 m;  maks |P(x_i) - y_i| = 1.311e-07 m.

Langkah 10. Contoh penaksiran pada titik uji pertama (evaluasi bersarang / Horner):
           x = 1.1002 km  ->  u = 0.135534  ->  P(u) = 1621.6054 mdpl
           ketinggian asli = 1591.6 mdpl;  galat absolut = 30.0474 m.
```

## 7. Langkah perhitungan Newton selisih terbagi
```
Langkah 1. Titik interpolasi: 12 titik (x_i, y_i), sama dengan yang dipakai Metode Langsung.
Langkah 2. Selisih terbagi orde 0: f[x_i] = y_i.
Langkah 3. Selisih terbagi orde k: f[x_i..x_(i+k)] = (f[x_(i+1)..x_(i+k)] - f[x_i..x_(i+k-1)]) / (x_(i+k) - x_i).
           Tabel lengkap tersimpan di hasil/tabel_selisih_terbagi.csv.
Langkah 4. Koefisien Newton b_k = baris pertama tabel, yaitu f[x_0..x_k]:
           b0=1435.19, b1=125.283, b2=58.3733, b3=10.7441, b4=-12.7989, b5=4.22018, b6=-0.310136, b7=-0.523107, b8=0.354898, b9=-0.130299, b10=0.0318782, b11=-0.00513092
Langkah 5. P(x) = b_0 + b_1(x-x_0) + b_2(x-x_0)(x-x_1) + ... + b_n(x-x_0)...(x-x_(n-1)).
Langkah 6. Contoh pada x = 1.1002 km (evaluasi bersarang): P(x) = 1621.6054 mdpl; ketinggian asli 1591.6 mdpl.
```

## 8. Langkah perhitungan interpolasi linear
```
Langkah 1. Titik interpolasi yang sama menghasilkan 11 selang; tiap selang punya gradien m_i = (y_(i+1) - y_i)/(x_(i+1) - x_i).
Langkah 2. Untuk x yang dicari, tentukan selang [x_i, x_(i+1)] yang mengapit x.
Langkah 3. P1(x) = y_i + m_i (x - x_i).
Langkah 4. Contoh pada x = 1.1002 km: selang ke-1 [0.7376; 1.4785], m = 211.5864 mdpl/km, P1(x) = 1604.3330 mdpl; ketinggian asli 1591.6 mdpl.
```

## 9. Kemiringan jalur (dari selang antartitik interpolasi)
- Selang paling curam: km 3,69–4,43, kemiringan rata-rata **37,3%** (275,1 m dalam 738 m jarak horizontal).
- Selang paling landai: km 5,18–5,90, kemiringan **7,2%**.

## 10. Validasi ketinggian terhadap acuan
| Sumber            | Titik                                    | Ketinggian acuan (m) | Ketinggian lintasan (m) | Selisih (m) |
|:------------------|:-----------------------------------------|---------------------:|------------------------:|------------:|
| Titik penanda GPX | BASECAMP LAWU CETHO                      |              1.436,2 |                 1.435,2 |        -1,0 |
| Titik penanda GPX | BATAS HUTAN SABANA                       |              2.844,1 |                 2.844,1 |         0,0 |
| Titik penanda GPX | CANDI KETHEK                             |              1.498,2 |                 1.498,4 |         0,2 |
| Titik penanda GPX | GUPAKAN MENJANGAN                        |              2.937,9 |                 2.938,0 |         0,1 |
| Titik penanda GPX | HARGO DALEM                              |              3.143,7 |                 3.142,4 |        -1,3 |
| Titik penanda GPX | PASAR DIENG                              |              3.120,3 |                 3.119,8 |        -0,5 |
| Titik penanda GPX | PATIRTAN SAPTA RESI                      |              1.574,5 |                 1.574,1 |        -0,4 |
| Titik penanda GPX | POS 1 MBAH BRANTI                        |              1.684,2 |                 1.684,4 |         0,2 |
| Titik penanda GPX | POS 2 BRAKSENG                           |              1.923,0 |                 1.920,1 |        -2,9 |
| Titik penanda GPX | POS 3 CEMORO DOWO                        |              2.170,2 |                 2.163,2 |        -7,0 |
| Titik penanda GPX | POS 4 PENGGIK                            |              2.463,8 |                 2.462,2 |        -1,6 |
| Titik penanda GPX | POS 5 BULAK PEPERANGAN                   |              2.889,3 |                 2.888,5 |        -0,8 |
| Titik penanda GPX | POS REGISTRASI                           |              1.460,5 |                 1.461,1 |         0,6 |
| Titik penanda GPX | PUNCAK HARGO DUMILAH                     |              3.210,8 |                 3.209,5 |        -1,3 |
| DataGunung        | Basecamp Candi Cetho (DataGunung)        |              1.463,0 |                 1.435,2 |       -27,8 |
| DataGunung        | Puncak Lawu / Hargo Dumilah (DataGunung) |              3.265,0 |                 3.209,5 |       -55,5 |

## 11. Kesimpulan
1. **Akurasi pada titik uji.** Metode paling akurat adalah **Linear** (RMSE 21,785 m), diikuti Newton (25,178 m) dan Langsung (x mentah) (25,178 m).
2. **Akurasi pada seluruh titik rekaman.** Urutan dari yang terkecil galatnya: Linear (17,207 m), Newton (48,603 m), Langsung (x mentah) (48,603 m).
3. **Newton vs Metode Langsung.** Keduanya secara teori menghasilkan polinomial yang sama. Hasil numerik: praktis identik (selisih di bawah 1 mikrometer) pada x mentah (selisih maks 4,87e-07 m, bilangan kondisi 2,18e+13); dengan x ternormalisasi selisih maks 1,55e-06 m (bilangan kondisi 8,82e+08).
4. **Perilaku kurva.** Galat maksimum Newton (227,51 m) terletak di dekat ujung jalur (km 0,24), sesuai dengan fenomena Runge pada polinomial orde tinggi. Interpolasi linear tidak berosilasi; galat maksimumnya 59,74 m (km 2,66), tetapi kurvanya patah di tiap titik interpolasi.
5. **Waktu hitung.** Linear 0,0317 ms, Newton 0,0491 ms, Langsung 0,0496 ms (rata-rata 200 kali pengulangan).
6. **Kemiringan.** Selang tercuram berada pada km 3,69–4,43 dengan kemiringan rata-rata 37,3%.
7. **Keterbatasan.** Ketinggian GPS mengandung derau sehingga interpolasi yang melewati titik data ikut menyalin derau; jumlah titik uji kecil; jarak yang dipakai adalah jarak horizontal; rekaman berhenti di bawah puncak resmi.

### Kesimpulan umum
- **Newton** dan **Metode Langsung** menghasilkan kurva yang sama (RMSE sama: 48,603 m pada seluruh titik rekaman); perbedaannya hanya pada cara menghitung koefisien. Newton lebih stabil, sedangkan Metode Langsung bergantung pada kondisi matriks Vandermonde.
- **Interpolasi linear** memberi galat paling kecil pada data ini (RMSE 17,207 m pada seluruh titik rekaman; 21,785 m pada titik uji).
- Polinomial orde tinggi melewati semua titik interpolasi tetapi dapat menyimpang jauh di antaranya (terutama di ujung jalur), sedangkan interpolasi linear lebih andal untuk menggambar profil ketinggian jalur pendakian ini.
- Untuk pemakaian praktis: gunakan interpolasi linear untuk profil jalur; gunakan Newton bila memerlukan kurva polinomial yang mulus; gunakan Metode Langsung terutama untuk memperlihatkan hubungan dengan matriks Vandermonde dan masalah kondisinya.
