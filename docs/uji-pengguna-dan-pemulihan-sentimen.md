# Menggunakan dashboard ulasan Banyu Bening

Pemilik dapat membaca ulasan dan memeriksa hasil analisis sentimen. Admin juga dapat meminta analisis ulang. Untuk mencoba panduan, gunakan akun demo dari pengelola tim pada [dashboard Banyu Bening](https://banyubening.tumbass.my.id) atau [dashboard lokal](http://banyubening.tumbass.localhost:5173/reviews).

## Tugas pengguna

1. Masuk sebagai Owner atau Admin. Buka **Ulasan**. Jika memakai tautan lokal dan dialihkan ke halaman awal setelah login, buka kembali tautan tersebut.
2. Pilih filter **Negatif**. Buka satu kartu dan cocokkan komentar dengan label yang terlihat. Jika daftar kosong, catat pesan yang muncul, kembali ke **Semua**, lalu buka satu ulasan yang tersedia.
3. Pada desktop, baca detail di panel sebelah kanan. Pada ponsel, detail muncul dari bawah. Sebutkan label yang Anda temukan dan apakah Anda perlu bantuan untuk menemukannya.
4. Jika menemukan **AI Gagal**, ulasan sudah tersedia tetapi analisisnya gagal. Admin dapat memilih **Ulangi AI**. Pesan penjadwalan berarti permintaan ulang diterima. Periksa kembali label setelah pemrosesan selesai.

### Catatan satu pengguna

Satu penguji internal dari tim DS melaporkan hasil setelah mengikuti panduan.

| Tanggal dan inisial | Peran penguji / peran akun | Perangkat dan lingkungan | Tugas terakhir yang berhasil | Bagian membingungkan atau bantuan yang diperlukan | Perbaikan panduan / hasil uji ulang |
| --- | --- | --- | --- | --- | --- |
| Dilaporkan 6 Desember 2026 | Anggota DS. Peran akun tidak dicatat. | Laptop MSI GF63 Thin. Browser dan lingkungan tidak dicatat. | Menurut penguji, berhasil mengikuti panduan sampai akhir ulasan. Label yang dibaca tidak dicatat. | “Menurut saya tidak ada langkah yang membingungkan.” | Penguji tidak mengusulkan perubahan. |

## Bukti teknis kegagalan dan pemulihan, 6 Desember 2026

| Pemeriksaan | Gangguan | Tindakan dan hasil |
| --- | --- | --- |
| Layanan sentimen FastAPI, lingkungan terisolasi | Direktori artefak sengaja belum tersedia. Prediksi untuk satu komentar sintetis mengembalikan HTTP 503 dan kode `MODEL_UNAVAILABLE`. | Pulihkan artefak M6 uji, panggil endpoint reload, cek kesiapan, lalu kirim ulang komentar yang sama. Hasil aktual: reload 200, model siap, prediksi 200 dengan label positif. Satu tes lulus. |
| Dashboard Admin, Microsoft Edge lokal | Satu kartu ulasan sintetis diberikan lewat respons API uji dengan status gagal. | Layar menampilkan **AI Gagal** dan **Ulangi AI**. Setelah klik dan respons ulang berstatus berhasil, kartu menampilkan **Positif 95%** dan tombol ulang hilang. Angka 95% adalah nilai fixture UI. |

![Kartu ulasan saat analisis gagal](sentimen-gagal.png)

![Kartu yang sama setelah respons ulang berhasil](sentimen-pulih.png)

Pada uji layanan, model benar-benar melakukan inferensi dengan artefak sintetis. Pada uji browser, login dan halaman menggunakan aplikasi lokal; respons daftar ulasan dan penjadwalan ulang dikendalikan oleh pengujian. Kedua pemeriksaan ini belum menguji satu transaksi asinkron melalui worker NestJS dari awal sampai akhir.

**Reproduksi uji layanan** dari repo AI: jalankan `python -m pytest tests/sentiment/test_recovery.py -q` pada environment proyek. Untuk uji integrasi berikutnya, gunakan satu ulasan sintetis di tenant demo, catat ID yang sama sebelum dan sesudah retry, lalu cek hasil worker serta label akhir pada dashboard.
