# Interpolasi Profil Ketinggian Jalur Pendakian Gunung Lawu via Candi Cetho

**Mata Kuliah:** Metode Numerik  
**Program Studi:** Informatika, Universitas Sebelas Maret (UNS) – PSDKU Kebumen  
**Kelompok:** 2

## Anggota Kelompok

| No. | Nama                      | NIM        |
| --: | ------------------------- | ---------- |
|   1 | IRFAN SASONGKO            | [L0325005] |
|   2 | KARINA PURNA AYUNIDA      | [L0325006] |
|   3 | NAILA ALDIRA FERISKA      | [L0325007] |
|   4 | SEPFI NANGSA RIGIANTI     | [L0325013] |
|   5 | FARADILLA ZAHROTUL ASHIFA | [L0325023] |

## Deskripsi Project

Project ini menerapkan konsep **interpolasi dalam Metode Numerik** untuk membentuk perkiraan profil ketinggian sepanjang jalur pendakian Gunung Lawu melalui Candi Cetho, Karanganyar, Jawa Tengah. Data yang digunakan berasal dari rekaman jalur GPS berformat GPX. Koordinat lintang dan bujur diolah menjadi jarak kumulatif sepanjang lintasan, sedangkan nilai elevasi digunakan sebagai data ketinggian.

Program membandingkan tiga pendekatan:

1. **Interpolasi polinomial Newton selisih terbagi** sebagai metode utama.
2. **Metode Langsung menggunakan sistem persamaan linear/matriks Vandermonde** sebagai metode pembanding.
3. **Interpolasi linear** sebagai metode pembanding.

Dari keseluruhan 652 titik rekaman GPS, program memilih 12 titik sebagai titik interpolasi untuk membentuk polinomial orde 11. Lima titik lain dipilih sebagai titik uji yang tidak digunakan dalam pembentukan model. Program juga mengevaluasi model pada titik rekaman lainnya, membandingkan hasil antar-metode, menghitung galat, mengukur waktu komputasi, serta menghasilkan grafik dan tabel keluaran.

> Catatan: interpolasi digunakan untuk memperkirakan profil elevasi berdasarkan titik-titik data. Hasilnya merupakan pendekatan numerik terhadap rekaman GPS, bukan pengukuran elevasi baru.

## Data yang Digunakan

Data utama merupakan rekaman jalur **Gunung Lawu via Candi Cetho, Karanganyar, Jawa Tengah**. Folder `DataGPX` disediakan untuk menunjukkan tahapan dan bentuk data sebelum digunakan oleh program.

| File/folder                                                       | Isi dan fungsi                                                                                                                                                                                                                                                                                                                                     |
| ----------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `DataGPX/gunung-lawu-via-candi-cetho-karanganyar-jawa-tengah.gpx` | File GPX sumber/rekaman mentah jalur pendakian. Berisi data track dan waypoint.                                                                                                                                                                                                                                                                    |
| `DataGPX/DataConvert/track_points.xlsx`                           | Hasil konversi bagian track points dari GPX ke Excel. Memuat 652 titik rekaman beserta atribut GPS.                                                                                                                                                                                                                                                |
| `DataGPX/DataConvert/tracks.xlsx`                                 | Informasi metadata track/jalur.                                                                                                                                                                                                                                                                                                                    |
| `DataGPX/DataConvert/waypoints.xlsx`                              | Hasil konversi titik penanda (waypoint) dari GPX ke Excel.                                                                                                                                                                                                                                                                                         |
| `DataGPX/DataOlahGPXGunungLawu.xlsx`                              | Data GPS yang telah disusun ke dalam tabel agar lebih mudah dibaca dan dianalisis. Sheet `Data GPS` berisi 652 titik dengan kolom waktu, latitude, longitude, elevasi, jarak antar titik, jarak kumulatif, dan perubahan elevasi. Sheet `Waypoints` berisi 14 titik penanda. Data ini masih berupa rekaman GPS; belum merupakan hasil interpolasi. |

**Perbedaan tahapan data:** file GPX merupakan sumber data awal. File dalam `DataConvert` merupakan hasil ekstraksi/konversi elemen GPX ke beberapa tabel Excel. Sementara itu, `DataOlahGPXGunungLawu.xlsx` menyajikan data track dalam format tabel yang lebih siap diperiksa dan dianalisis, tetapi 652 titiknya tetap merupakan data rekaman, bukan titik hasil interpolasi.

## Cara Kerja Program

1. **Membaca data GPX** untuk mengambil koordinat latitude, longitude, elevasi, dan waypoint.
2. **Menghitung jarak kumulatif** berdasarkan koordinat GPS menggunakan rumus Haversine. Jarak ini merupakan jarak berdasarkan koordinat lintasan, bukan jarak jalan sebenarnya.
3. **Memeriksa kualitas data**, seperti urutan jarak, titik duplikat, rentang elevasi, jarak antar titik, dan dugaan lonjakan elevasi.
4. **Memilih titik interpolasi dan titik uji.** Program memilih 12 titik interpolasi yang tersebar sepanjang lintasan dan 5 titik uji pada celah tertentu di antara titik interpolasi.
5. **Membangun model interpolasi** menggunakan Newton selisih terbagi, metode Langsung/Vandermonde, dan interpolasi linear.
6. **Mengevaluasi model** dengan membandingkan nilai taksiran dan elevasi asli pada titik uji serta titik rekaman lainnya. Evaluasi mencakup galat, perbedaan hasil, dan waktu komputasi.
7. **Membuat keluaran** berupa tabel CSV, grafik PNG, dan ringkasan hasil dalam format Markdown.

## Struktur Repository

```text
Interpolasi_GunungLawu/
├── README.md
├── DataGPX/
│   ├── DataConvert/
│   │   ├── tracks.xlsx
│   │   ├── track_points.xlsx
│   │   └── waypoints.xlsx
│   ├── DataOlahGPXGunungLawu.xlsx
│   └── gunung-lawu-via-candi-cetho-karanganyar-jawa-tengah.gpx
└── interpolasi-lawu/
    ├── main.py
    ├── requirements.txt
    ├── README.md
    ├── data/
    │   └── lawu_cetho.gpx
    ├── src/
    │   ├── config.py
    │   ├── data_prep.py
    │   ├── evaluasi.py
    │   ├── gpx_reader.py
    │   ├── langsung.py
    │   ├── linear.py
    │   ├── matriks.py
    │   ├── newton.py
    │   ├── ringkasan.py
    │   └── visualisasi.py
    ├── tests/
    │   └── test_metode.py
    └── hasil/
        ├── ringkasan.md
        ├── hasil_uji.csv
        ├── koefisien.csv
        ├── titik_terpilih.csv
        ├── tabel dan matriks CSV lainnya
        └── grafik hasil PNG
```

## Teknologi dan Library

- **Python** sebagai bahasa pemrograman.
- **NumPy** untuk pengolahan array dan operasi numerik.
- **Matplotlib** untuk pembuatan grafik.
- **GPX** sebagai format data rekaman jalur GPS.
- **Excel (XLSX)** dan **CSV** untuk penyimpanan serta pemeriksaan data dan hasil.

Daftar dependensi Python tersedia pada `interpolasi-lawu/requirements.txt`.

## Cara Menjalankan Program

Pastikan Python telah terpasang. Jalankan perintah berikut dari folder `interpolasi-lawu`:

```bash
pip install -r requirements.txt
```

Menjalankan pengujian implementasi:

```bash
python -m unittest discover -s tests -v
```

Menjalankan program utama:

```bash
python main.py
```

Menjalankan program tanpa membuka jendela grafik (file hasil tetap disimpan):

```bash
python main.py --tanpa-tampil
```

Hasil perhitungan akan disimpan di folder `interpolasi-lawu/hasil/`.

## Hasil Program

Program menghasilkan beberapa keluaran, antara lain:

- Grafik sebaran data titik GPS dan titik yang dipilih untuk interpolasi.
- Grafik perbandingan kurva Newton, metode Langsung, dan interpolasi linear.
- Grafik pembesaran bagian tertentu dari kurva.
- Grafik galat pada titik uji.
- Grafik selisih hasil Newton dan metode Langsung.
- Grafik kemiringan antar titik interpolasi.
- Tabel titik terpilih, hasil pengujian, koefisien, matriks Vandermonde, dan validasi acuan.
- Ringkasan evaluasi otomatis pada `interpolasi-lawu/hasil/ringkasan.md`.

Untuk angka hasil, nilai galat, dan kesimpulan akhir, silakan merujuk pada file keluaran di folder `interpolasi-lawu/hasil/` karena file tersebut merupakan hasil eksekusi program.

## Keterangan

Repository ini dibuat untuk memenuhi tugas/proyek Mata Kuliah **Metode Numerik**. Isi repository mencakup data sumber, tahapan konversi dan penyusunan data, kode program, pengujian, serta hasil visualisasi dan evaluasi interpolasi profil ketinggian jalur pendakian Gunung Lawu via Candi Cetho.
