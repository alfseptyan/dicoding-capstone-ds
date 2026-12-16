# Monitoring mingguan pemakaian bahan

Gunakan Python 3.10 atau lebih baru dari direktori repo DS. Tidak ada paket tambahan. Proses ini berjalan sesuai permintaan dan tidak terhubung otomatis ke produksi.

## Latihan

```powershell
python -B -m unittest discover -s scripts -p test_monitor_forecast.py
python scripts/monitor_forecast.py data/monitoring_demo/forecast.json data/monitoring_demo/actual.csv laporan-demo
```

Buka laporan-demo/2026-11-02-contoh.html. Dari lima bahan, empat dapat dinilai. TEH hanya punya enam hari. BERAS dan AYAM masing-masing meleset 70 g ke arah berlawanan sehingga WAPE 10% dan bias 0%. Pemakaian BOTOL nol sehingga persentase tidak terdefinisi. Angka latihan terpisah dari WAPE eksperimen ekspor 49,45%.

## Siklus operasional Banyu Bening

1. Dengan izin pengelola, simpan hasil forecast tujuh hari sebelum hari pertama periode target, misalnya setiap Minggu malam WIB untuk Senin hingga Minggu. Arsipkan satu berkas asli per restoran, versi dan periode di penyimpanan terbatas di luar git. Gunakan struktur [contoh](../data/monitoring_demo/forecast.json). Isi source dengan operasional, tenant dengan UUID restoran, captured_at dengan waktu pencatatan asli beserta offset dan forecast dengan objek respons data berisi modelVersion, dates, items. Tiap item memerlukan id atau ingredientId, unit atau baseUnit dan weeklyTotal. Jangan simpan kredensial. Jangan buat ulang prediksi setelah hasil penjualan diketahui.
2. Setelah tujuh hari tutup dan impor seluruh transaksi selesai, jalankan [kueri baca saja](../scripts/actual_usage.sql) dengan parameter UUID restoran dan tanggal mulai. Ekspor CSV sesuai [contoh](../data/monitoring_demo/actual.csv). Pastikan koneksi menggunakan akses baca terbatas untuk restoran tersebut. Data berasal dari takaran resep saat transaksi lunas, sehingga bahan terbuang dan penyesuaian opname tidak masuk. Jika ada gangguan impor, jangan anggap hari itu nol. Tunda evaluasi atau hilangkan baris hari yang belum lengkap. Jangan gabungkan periode atau satuan yang berubah.
3. Jalankan `python scripts/monitor_forecast.py snapshot.json aktual.csv hasil` di folder data privat menggunakan path ke skrip repo. Gunakan folder keluaran berbeda untuk setiap restoran dan versi. Eksekusi ulang untuk periode yang sama memperbarui laporan HTML dan JSON. Angka tanpa tujuh baris harian dikeluarkan dari skor. Bandingkan jumlah bahan dinilai dengan seluruh bahan pada snapshot. Periksa actual_only pada JSON untuk bahan di luar prediksi.
4. Bandingkan hasil antarpekan per satuan dan versi dengan cakupan bahan yang sama. WAPE = 100 × jumlah selisih absolut total mingguan per bahan / jumlah pemakaian. Bias menggunakan selisih bertanda (prediksi dikurangi aktual). MAE adalah rata-rata selisih absolut per bahan dalam satuan aslinya. Jika total aktual nol, baca MAE. Jangan merata-ratakan persen lintas satuan untuk membandingkannya dengan skor eksperimen.
5. Setiap pekan DS dan Admin meninjau selisih terbesar, hari libur, perubahan resep, stok habis dan promo. Catat penyebab dan keputusan belanja. Jika bias terus searah, bandingkan kandidat model dengan model aktif pada periode tertutup yang sama sebelum mengganti model. Tetapkan ambang peringatan bersama Owner setelah beberapa minggu observasi.

