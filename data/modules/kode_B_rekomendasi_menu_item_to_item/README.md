# Dataset Kode B — Rekomendasi Menu (Recommender Item-to-Item)
- **Modul:** Rekomendasi menu pendamping
- **Jenis:** Recommender Item-to-Item (Co-occurrence Cosine Similarity + Lift Ratio + Cross-Category)
- **Status:** **Tidak dipakai di produksi.** Aplikasi memakai mesin rekomendasi berbasis kurasi pemilik, aturan peran kategori, dan terlaris; pembelian bersama dari pesanan nyata menyala otomatis setelah datanya cukup (lihat `rencana-rekomendasi.md` di workspace tim).

## Keterbatasan penting

Keranjang belanja di folder ini **sintetis** dan dibangkitkan `scripts/build_module_b_and_d.py`. Generator memasangkan setiap menu utama dengan 3 minuman dan 3 pendamping "favorit" lewat **rumus indeks** (`bev_ids[idx % n]`, `side_ids[(idx * 2 + 1) % n]`, ...), lalu memakai pasangan itu pada sekitar 78% pesanan. Akibatnya:

1. **Evaluasinya sirkular.** Data uji dibuat oleh generator yang sama dengan data latih, sehingga `HitRate@3` 58% dan cakupan katalog 96% mengukur seberapa baik model menemukan kembali rumus generator, bukan perilaku pelanggan.
2. **Pasangannya tidak bermakna secara kuliner.** Urutan menu di katalog yang menentukan pasangan, misalnya rekomendasi untuk "Air Mineral Botol" adalah Ayam Bakar Tok, Bakwan Jagung, Gurame Goreng Asam Pedas, dan Mie Kuah Seafood.
3. **Belum ada data pesanan nyata** dengan lebih dari satu menu yang cukup untuk melatih ulang.

Metodenya (lift, cosine, bonus beda kategori) tetap relevan dan dipakai lagi pada data nyata.

## Rencana evaluasi dengan data nyata

Setelah tiap tenant mengumpulkan sekitar 300 pesanan berisi minimal 2 menu (90 hari), jalankan `scripts/evaluate_recommendation.py` di repo `dicoding-capstone-ai`:

- pembagian **kronologis** (latih sebelum tanggal batas, uji sesudahnya), uji leave-one-out per menu pada pesanan uji;
- bandingkan **terlaris**, **aturan kategori**, **pembelian bersama**, dan **gabungan** dengan HitRate@3, HitRate@5, dan cakupan katalog;
- dampak ke penjualan dinilai dari perbandingan **holdout** (10% sesi tanpa rekomendasi) di dasbor Asisten AI, bukan dari angka offline saja.

Hasil itu menggantikan `evaluasi_recommender_3_metode.csv` sebagai bukti untuk laporan.

## Daftar File di Folder Ini (data sintetis)
1. `menu_top_recommendations.csv`: Top-5 rekomendasi pendamping per menu dari data sintetis (`menu_id`, `rank`, `recommended_menu_id`, `recommended_menu_name`, `cosine_similarity`, `lift`). **Jangan dipakai sebagai kurasi produksi.**
2. `menu_cooccurrence_pairs.csv`: 4.168 pasangan item-to-item (`co_occurrence_count`, `support`, `confidence`, `lift`, `cosine_similarity`, `hybrid_score`).
3. `recommender_baskets_train.csv` (1.613 struk, 80% awal) & `recommender_baskets_test.csv` (404 struk, 20% akhir): pembagian kronologis keranjang sintetis.
4. `menu_items_clean.csv` & `order_items_clean.csv`: katalog 199 menu dan baris item pesanan (sintetis).
5. `evaluasi_recommender_3_metode.csv`: perbandingan *Global Best-Sellers*, *FP-Growth*, dan *Item-to-Item Hybrid* pada data sintetis (lihat keterbatasan di atas).
