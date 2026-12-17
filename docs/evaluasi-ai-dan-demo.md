# Evaluasi lima modul AI
Hasil ini berasal dari pengujian internal. Wawancara dan menu Banyu Bening menjadi acuan kebutuhan. Transaksi, ulasan dan percakapan uji tidak mewakili perilaku pelanggan nyata.

## A   Prediksi kebutuhan bahan
Dari 2.017 transaksi lunas sintetis Mei–Oktober 2026, tim menguji prediksi tujuh hari pada dua periode, September dan Oktober. WAPE mingguan Random Forest **49,45%** dibandingkan metode pola hari dalam sepekan (pooled_dow) **50,92%**. Galat turun 1,47 poin persentase. Angka ini merangkum beberapa satuan. Periksa hasil per bahan sebelum mengambil keputusan belanja.

## B   Rekomendasi menu
Pada 378 keranjang uji sintetis berisi beberapa menu, model menerima item pertama. HitRate@3 mengukur seberapa sering tiga saran teratas memuat minimal satu item lain dari keranjang yang sama. Hasilnya **57,94%** untuk item-to-item, **49,21%** untuk FP-Growth dan **17,46%** untuk menu terpopuler. Dampak pada penjualan belum diukur.

## C   Chatbot menu
Laporan tim pada 6 Desember 2026 mencatat **10/10 pertanyaan katalog** dan **10/10 pertanyaan di luar konteks** lulus dengan DeepSeek Flash. Tim menggunakan pertanyaan buatan, katalog uji dan kriteria per skenario. Sebagai pembanding sederhana, aturan yang menerima semua pertanyaan hanya tepat pada 10 dari 20 keputusan cakupan. Ini pembanding teoretis untuk pemilahan topik. Belum ada uji kualitas jawaban model tanpa konteks pada set yang sama.

## D   Klasifikasi maksud pesan
Pada 130 pesan uji sintetis dengan label sementara, model layanan enam kelas mencapai **macro-F1 0,858** dan akurasi **89,23%** saat diuji ulang. Untuk pelabelan setelah percakapan, catatan tim menunjukkan macro-F1 0,88 dengan aturan dan model, serta 0,96 setelah menambahkan LLM. Eksperimen DS lima kelas terpisah mencapai 1,0000 dibanding Naive Bayes 0,9806 pada 110 pesan uji. Angka lima kelas tidak mengukur kinerja router enam kelas.

## E   Analisis sentimen ulasan
Tim melatih M6 skema B dengan 4.000 kalimat sintetis dan 1.755 ulasan sintetis berlabel berdasarkan rating. Pada 100 komentar positif dan negatif yang ditulis terpisah oleh penguji, macro-F1 mencapai **0,9500** dibanding leksikon tanpa negasi **0,8292**. Pada 20 kalimat sulit, F1 masing-masing 0,9499 dan 0,4792. Uji ini tidak mengukur kelas netral.

[Prediksi](https://github.com/alfseptyan/dicoding-capstone-ds/blob/main/models/ringkasan_rata_rata_lipatan.csv) · [Rekomendasi](https://github.com/alfseptyan/dicoding-capstone-ds/blob/main/models/evaluasi_recommender_3_metode.csv) · [Chatbot](https://github.com/luthfiabdllh/dicoding-capstone-testing/blob/main/reports/evaluation-evidence.md) · [Intent layanan](https://github.com/luthfiabdllh/dicoding-capstone-ai/blob/main/docs/intent/model-card.md) · [Intent DS](https://github.com/alfseptyan/dicoding-capstone-ds/blob/main/models/evaluasi_intent_4_metode.csv) · [Sentimen](https://github.com/alfseptyan/dicoding-capstone-ds/blob/main/models/evaluasi_sentimen_7_metode.csv)

# Demo UMKM dalam enam menit
**Tujuan**   Tunjukkan kepada Bapak Sakbani bagaimana satu pesanan dari meja tercatat di kasir dan dapat ditelusuri hingga stok dan laporan harian tanpa mengetik ulang.

## Persiapan sebelum bertemu PIC
Gunakan restoran uji dan tiga sesi terpisah untuk pelanggan, kasir dan pemilik. Siapkan satu meja aktif, satu menu dengan resep dan stok cukup, serta pembayaran tunai simulasi. Catat tanggal, harga, stok, omzet, pajak dan HPP awal. Hindari transaksi lain selama demonstrasi.

**Cek chatbot.** Pada lingkungan uji, ubah harga satu menu, tandai habis, lalu tanyakan lagi di percakapan yang sama. Cocokkan jawaban dengan katalog dan pastikan menu habis tidak masuk keranjang. Pulihkan harga dan ketersediaan, lalu tanyakan ulang. Simpan bukti tanpa token.

## 00.00–01.30   Septyan dan pelanggan
“Pak, biasanya setelah pelanggan memesan, bagian mana yang masih perlu dicatat ulang?” Buka QR meja dan tanyakan harga serta ketersediaan menu pilihan. Tanyakan juga “Bagaimana cuaca di Tokyo?” Tunjukkan bahwa asisten kembali ke topik restoran dan keranjang tetap sama.

## 01.30–03.00   Arsyad sebagai kasir
Tambahkan satu menu dan tunjukkan rekomendasi pendamping. Lanjutkan tanpa tambahan agar hitungan mudah diperiksa. Kirim pesanan tunai. Di kasir, cocokkan nomor meja, menu, jumlah dan total. Konfirmasi, catat pembayaran, selesaikan pesanan dan buka nota. Bacakan nomor pesanan.

## 03.00–04.30   Fitra sebagai pemilik
Buka laporan tanggal yang sama. Bandingkan perubahan stok dengan resep dan selisih omzet dengan subtotal. Untuk transaksi tanpa diskon, total nota sama dengan subtotal ditambah pajak. Laba kotor adalah subtotal dikurangi HPP. Tunjukkan prediksi tujuh hari untuk bahan terkait dan jelaskan bahwa hasilnya masih perlu dibandingkan dengan pemakaian nyata.

## 04.30–05.30   Rofif dan Luthfi
Kirim satu ulasan uji dari pesanan tadi. Buka halaman Ulasan dan cocokkan teks serta label sentimennya. Jelaskan bahwa klasifikasi maksud membantu asisten memilih alur percakapan, sedangkan sentimen membantu pemilik meninjau pengalaman pelanggan.

## 05.30–06.00   Septyan dan PIC
“Pak, apakah rekap ini sudah cukup untuk menutup penjualan hari ini? Bagian mana yang masih perlu Bapak cek di Excel?” Catat jawaban, nomor pesanan, langkah yang membingungkan dan tindak lanjut. UAT baru dilaporkan setelah PIC benar-benar mencoba dan menilai aplikasi.

[Video demo cadangan](https://youtu.be/Lyq4My9Zmi4) · [Panduan penggunaan](https://docs.google.com/document/d/1V4QR2Y1ez1CuQLcxoXhdJS1ShA5WuExd8rEG2d14mtE/edit?usp=sharing) · [Laporan pengujian](https://luthfiabdllh.github.io/dicoding-capstone-testing/)
