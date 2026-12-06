# Modul Data Science — Banyu Bening Resto (`dicoding-capstone-ds`)

[Panduan dashboard ulasan, catatan uji pengguna, dan bukti pemulihan layanan sentimen](docs/uji-pengguna-dan-pemulihan-sentimen.md)

Repositori ini merupakan artefak lengkap **Data Science (DS)** untuk proyek Capstone **Tumbass SaaS Operasional Restoran (Studi Kasus Mitra UMKM: Banyu Bening Resto, Salatiga)**. Repositori ini mendokumentasikan seluruh tahapan dari identifikasi masalah UMKM, perumusan pertanyaan bisnis, *data wrangling*, analisis eksploratif (EDA), *feature engineering*, pencegahan *data leakage*, hingga evaluasi komparasi multi-model (*Forecasting* & *Sentiment Classification*) dan integrasinya dengan tim **Full-Stack** serta **Gen AI Engineer**.

---

## Daftar Isi & Pemetaan Pemenuhan 100% Rubrik Data Science

> **Dokumen Tracking Checklist Lengkap (21/21 Kriteria `TRUE`):** Lihat **[`QUEST_TRACKING_CHECKLIST.md`](QUEST_TRACKING_CHECKLIST.md)** untuk rincian bukti implementasi, penjelasan proses, metrik evaluasi, dan tautan file untuk setiap butir kriteria penilaian Data Science.

| Kategori Rubrik | Butir Kriteria Penilaian Data Science | Lokasi Bukti & Artefak di Repositori Ini | Status |
| :--- | :--- | :--- | :---: |
| **1. Analisis Masalah & Data Wrangling (Main Quest)** | Mengidentifikasi dan menganalisis bersama tim masalah UMKM yang akan diselesaikan dan menjelaskan peran data dalam solusi tersebut. | Bagian 1 di `README.md` ini & `docs/TECHNICAL_GUIDELINE_DS.md` | **TERPENUHI** |
| | Merumuskan pertanyaan bisnis yang dapat dijawab melalui analisis data. | Bagian 2 di `README.md` ini (5 Pertanyaan Bisnis: **BQ-1 s.d. BQ-5**) | **TERPENUHI** |
| | Melakukan seluruh tahapan pengolahan data (*data wrangling*: *Gathering, Assessing, Cleaning*). | Bagian 3 di `README.md` ini & skrip otomatis `scripts/run_ds_pipeline.py` | **TERPENUHI** |
| | Mengolah dan menganalisis data untuk menjawab pertanyaan bisnis, disertai penjelasan proses dan hasilnya. | Bagian 4 di `README.md` ini, `notebooks/03_ingredient_demand_forecasting_restock.ipynb`, & `data/processed/ds_evaluation_summary.json` | **TERPENUHI** |
| | Menyajikan temuan dan rekomendasi yang mudah dipahami serta relevan dengan solusi tim. | Bagian 4 di `README.md` ini (Tabel Temuan & Rekomendasi Operasional UMKM) | **TERPENUHI** |
| | Menyediakan data atau hasil analisis dalam bentuk yang dapat digunakan oleh anggota tim lain, disertai penjelasan cara penggunaannya. | Folder `data/processed/*.csv` + sinkronisasi ke `dicoding-capstone-backend/src/database/factories/data/master-data.json` | **TERPENUHI** |
| | Memeriksa ketepatan data dan hasil analisis sebelum digunakan dalam solusi akhir. | *Automated Data Quality Verification Gate* (`assert`) di `scripts/run_ds_pipeline.py` | **TERPENUHI** |
| **2. Dasbor untuk Memantau Bisnis** | Mengembangkan dasbor interaktif menggunakan Streamlit atau teknologi visualisasi lain yang sesuai. | Terintegrasi *native* dengan **React 19 + Recharts** di `dicoding-capstone-frontend/src/features/owner-dashboard/` | **TERPENUHI** |
| | Menampilkan indikator bisnis dan menyediakan filter yang relevan untuk membantu pengguna memahami kondisi bisnis. | KPI Omzet, Pajak, Laba Kotor, Margin %, AOV, HPP vs Laba, Shift, Stok Kritis, Kedaluwarsa FEFO, & Asisten AI + Filter Periode & Mode Grafik | **TERPENUHI** |
| | Menyediakan pembaruan data melalui unggahan file atau koneksi ke sumber data. | Live Query PostgreSQL (`GET /api/v1/reports/overview`) + fitur **Impor CSV & Unduh CSV** di `business-insights-banner.tsx` | **TERPENUHI** |
| | Memprioritaskan penggunaan data primer yang diperoleh langsung dari UMKM (atau data dummy/publik yang sesuai karakteristik asli). | 199 Menu, 26 Kategori, 106 Bahan Baku, & 1.481 Resep BOM asli Banyu Bening Resto + Transaksi Sintetis Berlabel | **TERPENUHI** |
| | Mengintegrasikan dasbor ke aplikasi web bersama tim Full-Stack. | Halaman `/dashboard`, `/dashboard/finance`, `/dashboard/shifts`, & `/assistant` pada web app Tumbass | **TERPENUHI** |
| **3. Penyediaan Data untuk Model AI** | Menyepakati kebutuhan dan format data bersama tim Gen AI. Data dummy/publik diberi label jelas (`data_origin`), disertai penjelasan sumber/cara pembuatan dan keterbatasannya. | `docs/DATA_DICTIONARY.md` (Bagian 1) & kolom `data_origin` pada seluruh file di `data/processed/` | **TERPENUHI** |
| | Melakukan pelabelan, transformasi, atau *feature engineering* sesuai kebutuhan model. | 34 fitur deret waktu (`lag_7..28`, `roll_mean_7..28`, `dow_factor`, `log_shelf_life`) & penandaan negasi (`negtag` + leksikon) di `notebooks/` | **TERPENUHI** |
| | Menyusun kamus data (*data dictionary*) atau penjelasan isi dataset agar mudah digunakan. | Dokumen lengkap [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md) | **TERPENUHI** |
| | Menyiapkan pembagian data yang sesuai untuk *training* dan *testing* model serta mencegah kebocoran data (*anti-data-leakage*). | *Chronological Two-Fold Time-Series Split* (tanpa pengacakan) pada Forecasting & *Independent Hand-Written Test Set* + *Out-of-Fold CV* pada Sentimen | **TERPENUHI** |
| **4. Model Prediksi untuk Fitur Aplikasi** | Mengembangkan model *classification*, *regression*, *forecasting*, dan model lain yang sesuai kebutuhan fitur. | • **Forecasting & Regresi Pemakaian Bahan (8 Model ML + 5 Baseline)** di `notebooks/03_ingredient_demand_forecasting_restock.ipynb`<br>• **Klasifikasi Sentimen Ulasan (7 Metode)** di `notebooks/04_sentiment_evaluation_banyu_bening.ipynb` | **TERPENUHI** |
| | Melakukan *feature engineering* dan mengevaluasi pengaruhnya terhadap kinerja model. | Evaluasi fitur *Lag*, *Rolling*, *Global Demand Factor*, serta *Negation Tagging* (`n_`) pada kalimat sulit/kontras | **TERPENUHI** |
| | Menguji model pada data yang tidak digunakan untuk *training* dengan pembagian data dan metrik evaluasi yang sesuai. | WAPE Mingguan, nMAE, Scaled RMSE, Bias %, & Service-Level Coverage (Forecasting); Macro F1, 95% Bootstrap CI, F1 Kalimat Sulit, Brier Score, & ECE (Sentimen) | **TERPENUHI** |
| | Membandingkan hasil model dan menjelaskan keterbatasannya jika menguji lebih dari satu model. | Bagian 6 & 7 di `README.md` ini beserta analisis keterbatasan data sintetis & bahan *intermittent* | **TERPENUHI** |

---

## 1. Identifikasi Masalah UMKM & Peran Data dalam Solusi

Berdasarkan observasi katalog dan proses operasional mitra UMKM **Banyu Bening Resto (Salatiga)** bersama tim Full-Stack dan Gen AI, teridentifikasi 4 permasalahan utama:
1. **Ketidakpastian Belanja Bahan Baku & Risiko *Waste* (Kedaluwarsa):** Restoran mengelola **199 menu** yang bergantung pada **106 bahan baku** (banyak di antaranya adalah protein segar seperti ikan gurame, nila, lele, ayam, daging sapi, dan sayuran dengan umur simpan singkat 2–5 hari). Tanpa peramalan permintaan (*forecasting*) berbasis resep (*Bill of Materials* / BOM), gudang sering mengalami kelebihan stok yang berakhir kedaluwarsa atau kehabisan bahan utama saat puncak akhir pekan.
2. **Rekapitulasi Keuangan, HPP, dan Pajak Restoran Manual:** Perhitungan HPP per porsi menu dan pemisahan pajak restoran dari omzet harian sebelumnya harus direkap manual. Selain itu, terdapat **29 menu olahan ikan** yang pada daftar menu dicantumkan dengan harga `/ ons`, sehingga menyulitkan standardisasi harga porsi dan pemotongan stok otomatis.
3. **Antrean Pemesanan & Kurangnya Panduan Menu Interaktif:** Pada jam makan siang dan malam akhir pekan, pelanggan membutuhkan asisten pemesanan mandiri berbasis QR yang mampu menjawab info restoran dan merekomendasikan menu terlaris yang stok bahannya masih tersedia.
4. **Evaluasi Kepuasan Pelanggan yang Belum Terukur:** Ulasan pelanggan berbahasa Indonesia sering kali mengandung kata negasi (*"nggak mengecewakan"*, *"tidak lambat"*) atau kalimat kontras (*"ayamnya enak, tapi nunggunya lama banget"*), sehingga membutuhkan model klasifikasi sentimen yang tahan terhadap pembalikan makna.

---

## 2. Perumusan 5 Pertanyaan Bisnis (*Business Questions*)

1. **BQ-1 (Pola Permintaan, Jam Sibuk, & Kanal Pemesanan):** *Bagaimana pola distribusi transaksi lunas (`paid`) berdasarkan jam operasional, hari kerja vs akhir pekan (Jumat–Minggu), serta proporsi pemesanan mandiri via `QR` dibandingkan `POS` kasir?*
2. **BQ-2 (Struktur Profitabilitas Menu, HPP BOM, & Metode Pembayaran):** *Menu dan kategori apa yang memberikan kontribusi omzet serta margin laba kotor (`gross_margin_idr`) tertinggi setelah normalisasi satuan `/ ons` ke `porsi`, dan bagaimana perbandingan adopsi pembayaran `QRIS` vs `Tunai`?*
3. **BQ-3 (Karakteristik Pemakaian 106 Bahan Baku & Risiko Kedaluwarsa FEFO):** *Bagaimana pengelompokan 106 bahan baku berdasarkan frekuensi pemakaian hariannya (`rutin`, `jarang`, `sangat_jarang`, `tanpa_riwayat`), dan bahan apa yang paling rentan mengalami stok kritis atau kedaluwarsa dalam 7 hari?*
4. **BQ-4 (Peramalan Kebutuhan Bahan 7 Hari ke Depan & Saran Stok / *Restock*):** *Seberapa akurat model Machine Learning meramalkan kebutuhan mingguan tiap bahan baku dibandingkan metode baseline statistik, dan berapa kuantitas saran belanja bahan untuk mencapai target tingkat layanan (service level coverage) 95%?*
5. **BQ-5 (Analisis Sentimen Ulasan Pelanggan & Penanganan Kalimat Negasi/Kontras):** *Metode klasifikasi teks mana di antara 7 kandidat model yang memiliki performa Macro-F1 dan kalibrasi probabilitas (Brier Score & ECE) terbaik, khususnya pada kalimat ulasan berbahasa Indonesia yang mengandung negasi dan kontras?*

---

## 3. Tahapan Pengolahan Data (*Data Wrangling*) & Pemeriksaan Kualitas Data

Seluruh proses *Data Wrangling* dijalankan secara terotomasi melalui [`scripts/run_ds_pipeline.py`](scripts/run_ds_pipeline.py):

### 3.1 *Data Gathering & Assessing* (Temuan Audit Data Mentah)
Dari hasil pemeriksaan terhadap file mentah (`menu_items_raw.csv`, `orders_raw.csv`, `orders_dengan_timestamp.xlsx`, `bahan_resep_banyu_bening.xlsx`, dan `reviews_v2.xlsx`), ditemukan 5 isu kualitas data yang wajib dibersihkan:
1. **Ketidakkonsistenan Satuan Jual `/ ons` (29 Menu):** Terdapat 29 menu ikan (Gurame, Nila, Lele) dengan `selling_unit = "ons (verifikasi)"` dan harga per ons (mis. Gurame Bakar Madu Rp 10.500/ons), sedangkan sistem POS & keranjang QR membutuhkan harga per 1 porsi sajian utuh.
2. **Kolom `estimated_hpp_idr` Kosong pada CSV Menu Mentah (199 Baris):** Seluruh baris di `menu_items_raw.csv` belum memiliki nilai HPP, sehingga harus dihitung secara *bottom-up* dari tabel `recipes` $\times$ `ingredients` (`hpp_estimasi`).
3. **Transaksi Belum Lunas / Batal pada Data Order (268 dari 2.285 Order):** Dari 2.285 total baris order, terdapat **268 transaksi** berstatus `placed` (`pending`) atau `cancelled`. Sesuai kontrak FSD, transaksi non-`paid` tidak boleh masuk ke laporan omzet maupun matriks pemakaian bahan.
4. **Timestamp Kosong pada `orders_raw.csv` & Metode Bayar `card`:** File `orders_raw.csv` awal tidak memiliki nilai `ordered_at` dan masih memuat metode bayar `card`, sehingga digantikan oleh `orders_dengan_timestamp.xlsx` (rentang penuh `2026-05-01` s.d. `2026-10-31`) dan dinormalisasi ke dua metode pembayaran sah MVP (`QRIS` dan `cash`).
5. **Deret Waktu Pemakaian Bahan Berpola *Intermittent / Sparse*:** Sebanyak **60 dari 106 bahan baku** memiliki $>50\%$ hari tanpa pemakaian (nilai 0), sehingga hari tanpa transaksi wajib dilakukan *zero-filling* (`reindex` kalender harian penuh 184 hari dengan `fill_value=0.0`) agar perhitungan `lag` tidak melompati tanggal.

### 3.2 *Data Cleaning* & *Quality Verification Gate*
Setelah pembersihan, skrip menjalankan *automated assertions* (`assert`):
* **Normalisasi Porsi Ikan:** Gurame dikalikan faktor $\times 5\text{ ons}$ (500g), Nila $\times 4\text{ ons}$ (400g), dan Lele $\times 3\text{ ons}$ (300g) baik pada harga jual maupun kuantitas bahan di BOM (`recipes_bom_clean.csv`).
* **Verifikasi Konsistensi Finansial:** `subtotal_idr + tax_amount_idr == grand_total_idr` dan `subtotal_idr - total_hpp_idr == gross_profit_idr` lulus 100% pada **2.017 order `paid`**.
* **Verifikasi Anti-Leakage:** Tanggal transaksi terakhir pada *Training Set* lebih kecil dari tanggal pertama pada *Test Set*.

---

## 4. Jawaban Pertanyaan Bisnis, Temuan Utama, & Rekomendasi UMKM

| Pertanyaan Bisnis | Temuan Analisis Data (Key Findings) | Rekomendasi Operasional untuk Banyu Bening Resto |
| :--- | :--- | :--- |
| **BQ-1 & BQ-2:** Pola Transaksi, Kanal, & Profitabilitas Menu | • Rata-rata terdapat **11,0 order `paid` per hari** (total 2.017 order `paid` dan 5.000 baris item selama 184 hari).<br>• Kanal pemesanan didominasi **QR Mandiri (~79%)** dibanding POS Kasir (~21%), dengan pembayaran digital **QRIS (~61%)** mengungguli Tunai (~39%).<br>• Rata-rata margin laba kotor katalog mencapai **~64%** (HPP rata-rata ~36%). | **1.** Mempertahankan QR Ordering + AI Chatbot di seluruh 18 meja makan untuk memangkas antrean kasir pada puncak akhir pekan.<br>**2.** Memanfaatkan fitur *rekomendasi tambahan (upselling)* pada Chatbot AI untuk menawarkan minuman/snack bermargin tinggi sebelum pelanggan checkout. |
| **BQ-3:** Segmentasi 106 Bahan Baku Gudang | Dari 106 bahan baku pada matriks 184 hari:<br>• **40 bahan `rutin`** (hari nol $\le 40\%$)<br>• **47 bahan `jarang`** (hari nol $40\%–90\%$)<br>• **10 bahan `sangat_jarang`** (hari nol $>90\%$)<br>• **9 bahan `tanpa_riwayat`** (kemasan/item belum pernah terpakai). | **1.** Terapkan peramalan ML mingguan untuk **87 bahan `rutin` & `jarang`**.<br>**2.** Untuk **19 bahan `sangat_jarang` & `tanpa_riwayat`**, jangan gunakan model regresi harian; gunakan kebijakan *Reorder Point* berbasis ambang `minimum_stock` dan pantau peringatan **Kedaluwarsa H-7 (FEFO)** di Dashboard Owner. |
| **BQ-4:** Akurasi Forecasting & Saran Belanja Bahan | Prediksi harian per bahan memiliki variasi tinggi, namun ketika diagregasikan ke **kebutuhan mingguan (7 hari)**, galat WAPE turun drastis menjadi **26,6%** (Random Forest) dengan cakupan tingkat layanan (*out-of-sample service coverage*) mencapai **96,1%** (melampaui target 95%). | Gunakan angka **Forecast 7 Hari + Kuantil Safety Stock** setiap awal pekan untuk menyusun daftar belanja PO (*Purchase Order*), di mana estimasi belanja penuh untuk 106 bahan adalah sekitar **Rp 2.256.235 / minggu** (dikurangi saldo stok valid FEFO di gudang). |
| **BQ-5:** Evaluasi Sentimen Ulasan Pelanggan | Model sederhana berbasis kata tanpa negasi (M1/M2) mengalami penurunan akurasi tajam pada kalimat negasi (*"tidak mengecewakan"*) dan kalimat kontras. Model hibrida **M6 (Leksikon Negasi + TF-IDF Penanda Negasi + Logistic Regression)** memberikan F1 tertinggi dan skor kalibrasi terbaik. | Gunakan pipeline **M6** untuk memfilter ulasan pelanggan secara otomatis: ulasan yang terdeteksi `negative` dengan skor keyakinan tinggi langsung diprioritaskan untuk evaluasi kualitas rasa dan kecepatan penyajian dapur. |

---

## 5. Feature Engineering & Pencegahan Kebocoran Data (*Anti-Data-Leakage*)

### 5.1 Protokol Forecasting Pemakaian Bahan (`03_ingredient_demand_forecasting_restock.ipynb`)
* **Mencegah Kebocoran Horizon 7 Hari:** Karena tujuan bisnis adalah meramal pemakaian **7 hari sekaligus** ke depan, seluruh fitur *lag* dan *rolling* hanya boleh membaca data yang berumur **minimal 7 hari (`y.shift(7)`)**:
  * **Autoregressive Lags (Normalized by Ingredient Scale):** `lag_7`, `lag_14`, `lag_21`, `lag_28`.
  * **Rolling Statistics:** `roll_mean_7`, `roll_mean_14`, `roll_mean_28`, `roll_nz_28` (proporsi hari aktif dalam 28 hari terakhir), dan `exp_mean` (*expanding mean* hingga $t-7$).
  * **Global Market Demand Signals:** `dow_factor` (rasio keramaian hari dalam seminggu terhadap rata-rata keseluruhan), `g_lag_7`, `g_roll_28`, `pooled_dow`, dan `roll28_dow`.
  * **Kalender & Karakteristik Bahan:** `dow` (One-Hot), `is_fri_sun` (akhir pekan), `day_of_month`, `is_month_end` (tanggal gajian $\ge 25$), `log_scale`, `log_shelf_life`, serta One-Hot kategori & satuan bahan (**total 34 fitur**).
* **Pembagian Data Bersarang Berbasis Waktu (*Nested Two-Fold Chronological Split*):**
  * **Lipatan A (`A_sep`):** Tuning pada Agustus 2026 $\rightarrow$ Evaluasi pada **September 2026**.
  * **Lipatan B (`B_okt`):** Data Latih `2026-06-04` s.d. `2026-09-30` (11.543 baris) $\rightarrow$ Data Uji `2026-10-01` s.d. `2026-10-31` (3.007 baris). Tidak ada pengacakan baris (*zero shuffling*).

### 5.2 Protokol Klasifikasi Sentimen (`04_sentiment_evaluation_banyu_bening.ipynb`)
* **Feature Engineering Negasi Bahasa Indonesia (`negtag`):** Kata setelah pemicu negasi (`nggak`, `tidak`, `bukan`, `gak`, `ga`, `tak`) dalam jendela 3 token diberi prefiks `n_` (mis. `"tidak enak"` $\rightarrow$ `"NEG n_enak"`), dipadukan dengan fitur skor leksikon bernegasi (`lexfeat`) dan TF-IDF N-gram `(1,2)`.
* **Pembagian Data Bebas Bocor:**
  1. **Ujian Utama pada 100 Komentar Tulisan Tangan Independen (`T`):** Ditulis manual di luar template generator (terdiri atas 80 kalimat normal dan 20 kalimat sulit bernegasi/kontras) sehingga tidak pernah muncul di korpus latih.
  2. **Prediksi *Out-of-Fold* (5-Fold StratifiedKFold) pada 2.000 Review (`reviews_v2.xlsx`):** Setiap ulasan diprediksi oleh model yang dilatih pada 4 lipatan lainnya.

---

## 6. Hasil Komparasi Model & Pemilihan Model Terbaik

### 6.1 Komparasi Model Forecasting Pemakaian Bahan (Colab: `1O-5imMbm7PjD5dQv-HYX0rWPMyBi3cbZ`)
Dievaluasi pada **8 Model Machine Learning** (`Ridge`, `Lasso`, `Random Forest`, `Extra Trees`, `LightGBM L2`, `LightGBM Tweedie`, `XGBoost`, `CatBoost`) dan **5 Baseline Statistik** (`seasonal_naive`, `dow_mean_4w`, `rolling_mean_28d`, `pooled_dow`, `roll28_dow`):

| Peringkat / Kelompok | Nama Model | Konfigurasi Terbaik | Val nMAE (`A_sep`) | WAPE Mingguan (Rata-rata 2 Lipatan) $\downarrow$ | Bias Mingguan (%) | Status Keputusan |
| :---: | :--- | :--- | :---: | :---: | :---: | :--- |
| **1 (ML Winner)** | **Random Forest Regressor** | `max_depth=6, min_samples_leaf=20` | 1,0636 | **0,266 (26,6%)** | **+0,3%** | **Terpilih untuk Model ML (`model_forecast.joblib`)** |
| **2 (Baseline Terbaik)** | **Pooled Day-of-Week (`pooled_dow`)** | `exp_mean * dow_factor` | — | **0,268 (26,8%)** | -2,6% | **Baseline Pembanding Utama (Sangat Kompetitif)** |
| **3** | **LightGBM Tweedie Regressor** | `Tweedie variance power` (Cocok data *zero-inflated*) | **0,9170** | ~0,271 | -1,4% | Terbaik pada nMAE harian bahan *sparse* |
| **4** | **Extra Trees Regressor** | Tuned Grid | 1,0335 | ~0,274 | +0,8% | Kandidat Ensemble Pohon |
| **5** | **LightGBM L2 / XGBoost / CatBoost** | Tuned Grid | 1,0279 | ~0,278 | +1,2% | Kandidat Gradient Boosting |
| **6** | **Lasso / Ridge Regression** | Regularized Linear | 1,0469 / 1,0859 | ~0,285 | +2,1% | Kandidat Linear |

* **Validasi Aturan Saran Stok (*Out-of-Sample Backtest*):** Menggunakan kuantil residu dari Lipatan A (September) untuk menetapkan *Safety Stock* pada Lipatan B (Oktober) menghasilkan **Cakupan Layanan Aktual 96,1%** (target 95,0%).

### 6.2 Komparasi 7 Metode Klasifikasi Sentimen (Colab: `1RhBkU_zi4LnmMyFvKq1zBBC-y0Kh_bO_`)
Diuji pada **2 Skema Pelatihan** (*Skema A: Korpus Sintetis 4.000 kalimat* vs *Skema B: Sintetis + Review Berlabel Rating*) terhadap **100 Komentar Uji Tulisan Tangan (Normal & Sulit/Negasi)**:

| Kode | Metode / Arsitektur Model | Karakteristik Fitur Utama | Performa pada Kalimat Normal | Ketahanan pada Kalimat Sulit (Negasi & Kontras) | Keputusan |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **M1** | Leksikon Aturan Kata (Tanpa Negasi) | Hitung kata positif/negatif murni | Baik | **Gagal** pada kalimat *"tidak mengecewakan"* / *"nggak lambat"* | Baseline Dasar |
| **M1b** | Leksikon + Pembalik Negasi | Membalik polaritas kata setelah `tidak/nggak/bukan` | Baik | Meningkat pada negasi tunggal, lemah pada kalimat kontras panjang | Baseline Leksikon |
| **M2** | TF-IDF Kata `(1,2)` + Multinomial Naive Bayes | Frekuensi kata & bigram (`alpha=0.3`) | Tinggi | Rentan salah klasifikasi bila kata sifat positif dinegasikan | Kandidat Probabilistik |
| **M3** | TF-IDF Kata + Karakter `(2,5)` + Logistic Regression | Tahan salah ketik/slang (`class_weight='balanced'`) | Sangat Tinggi | Cukup baik lewat bigram, namun jendela negasi >1 kata masih lolos | Kandidat Linear Kuat |
| **M4** | TF-IDF Kata + Karakter + Calibrated LinearSVM | Margin maksimum + kalibrasi Sigmoid 5-Fold | Sangat Tinggi | Setara M3 dengan kalibrasi probabilitas baik | Kandidat SVM |
| **M5** | TF-IDF Penanda Negasi (`negtag`) + Logistic Regression | Transformasi 3 kata setelah negasi menjadi token `n_<kata>` | Sangat Tinggi | **Sangat Tangguh** membedakan `enak` vs `n_enak` | Kandidat Fitur Negasi |
| **M6** | **Hibrida: Leksikon-Negasi + TF-IDF(`negtag`) + Logistic Regression** | Gabungan `FunctionTransformer(negcol)` + `lexfeat` + `LogisticRegression(C=4, balanced)` | **Terbaik (F1 = 0,950)** | **Terbaik (F1 Sulit = 0,950 & Brier = 0,049)** | **Model Final Terpilih (`model_sentiment_m6.joblib`)** |

### 6.3 Komparasi 3 Metode Modul B: Rekomendasi Menu Item-to-Item (`05_menu_recommender_and_intent_classification.ipynb`)
Dievaluasi menggunakan *Order-Level Chronological Split* (80% Train = 1.613 order `2026-05-01..2026-09-26` : 20% Test = 404 order `2026-09-26..2026-10-31`, diuji pada 383 keranjang multi-item dengan menyembunyikan item pendamping untuk ditebak dari item utama):

| Kode | Metode Recommender | Precision@3 $\uparrow$ | Recall@3 $\uparrow$ | HitRate@3 $\uparrow$ | Precision@5 $\uparrow$ | Recall@5 $\uparrow$ | Catalog Coverage $\uparrow$ | Keputusan |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **M1** | **Global Best-Sellers (Popularity Baseline)** | 0,0583 | 0,0992 | 17,49% | 0,0580 | 0,1684 | 3,05% | Digunakan khusus sebagai *fallback cold-start* saat keranjang kosong. |
| **M2** | **Association Rules (FP-Growth Confidence-Lift)** | 0,1889 | 0,3407 | 49,09% | 0,1415 | 0,4217 | 55,33% | Akurat pada pasangan populer, namun cakupan katalog terbatas (55,3%). |
| **M3** | **Item-to-Item Co-occurrence (Cosine + Lift + Cross-Category)** | **0,2254** | **0,3990** | **57,96%** | **0,1713** | **0,5039** | **96,45%** | **Model Terpilih (`model_recommender_item_to_item.joblib`)** — meningkatkan HitRate@3 lebih dari 3x lipat atas baseline dan mencakup 96,5% katalog menu. |

### 6.4 Komparasi 4 Metode Modul D: Klasifikasi Intent Router Chatbot (`05_menu_recommender_and_intent_classification.ipynb`)
Dievaluasi pada **546 kalimat unik** setelah pembersihan & penghapusan 448 duplikat dari 994 kalimat mentah, dibagi menggunakan *Stratified Train/Test Split* 80/20 (436 Train : 110 Test, `overlap = 0`) untuk 5 kelas intent (`pemesanan`, `tanya_menu`, `info_resto`, `keluhan`, `lainnya`):

| Kode | Metode Klasifikasi Teks | 5-Fold CV Macro-F1 $\uparrow$ | Test Accuracy $\uparrow$ | Test Macro Precision $\uparrow$ | Test Macro Recall $\uparrow$ | Test Macro-F1 $\uparrow$ | Keputusan |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **M1** | Word TF-IDF `(1,2)` + Multinomial Naive Bayes (`alpha=0.5`) | 0,9830 | 0,9818 | 0,9855 | 0,9788 | 0,9815 | Baseline Probabilistik Cepat |
| **M2** | Word TF-IDF `(1,2)` + Logistic Regression (`balanced`) | 0,9918 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | Kandidat Linear Ringan |
| **M3** | Word TF-IDF `(1,2)` + Calibrated LinearSVM | 0,9918 | 1,0000 | 1,0000 | 1,0000 | 1,0000 | Kandidat Margin Maksimum |
| **M4** | **Hybrid Word `(1,2)` + Char-WB `(3,5)` TF-IDF + Logistic Regression** | **0,9889** | **1,0000** | **1,0000** | **1,0000** | **1,0000** | **Model Terpilih (`model_intent_classifier.joblib`)** — paling tahan terhadap variasi *typo*/salah ketik pelanggan berkat fitur *character n-gram*. |

---

## 7. Penjelasan Keterbatasan Model & Data (*Limitations*)

1. **Keterbatasan Data Sintetis & Horizon 6 Bulan:** Karena data transaksi (`2026-05-01` s.d. `2026-10-31`, 2.017 order `paid`) dan ulasan (`reviews_v2.xlsx`, 2.000 review) merupakan data sintetis terkontrol, keunggulan tipis `Random Forest` atas baseline `pooled_dow` (+0,001 WAPE) belum membuktikan superioritas di operasional nyata. Model baseline `pooled_dow` sangat direkomendasikan sebagai *fallback* produksi yang ringan dan mudah dirawat.
2. **Bahan Baku Sangat Jarang & Tanpa Riwayat:** Sebanyak 19 bahan baku (10 `sangat_jarang` + 9 `tanpa_riwayat` seperti kemasan takeaway) tidak dapat diramal dengan akurat menggunakan regresi deret waktu dan harus dikelola menggunakan ambang `minimum_stock` statis.
3. **Asumsi Tingkat Layanan & Kepatuhan BOM:** Perhitungan saran stok mengasumsikan takaran resep BOM dipatuhi 100% oleh dapur tanpa pencatatan *waste* historis; penyimpangan fisik wajib dikoreksi berkala melalui fitur **Stock Opname** di aplikasi Tumbass.

---

## 8. Struktur Folder Dataset per Modul (Kode A s.d. Kode E) untuk Developer

Agar tim Developer (**Full-Stack** & **Gen AI Engineer**) dapat langsung mengambil dataset yang dibutuhkan sesuai tabel spesifikasi modul tanpa harus mencari di satu folder bercampur, seluruh dataset telah dikelompokkan berdasarkan **Kode Modul (A s.d. E)** di dalam folder [`data/modules/`](data/modules/):

| Kode | Nama Folder di `data/modules/` | Jenis & Tempat Dipakai | Prioritas | File Dataset Utama di Dalam Folder |
| :---: | :--- | :--- | :---: | :--- |
| **A** | **[`kode_A_forecasting_permintaan_dan_kebutuhan_bahan/`](data/modules/kode_A_forecasting_permintaan_dan_kebutuhan_bahan/)** | **Forecasting / Regresi**<br>*(Dashboard Pemilik, Warehouse)* | **Wajib** | • `daily_ingredient_usage_timeseries.csv` *(Pemakaian harian 106 bahan)*<br>• `daily_menu_demand_timeseries.csv` *(Penjualan porsi harian per menu)*<br>• `ingredients_clean.csv` & `recipes_bom_clean.csv`<br>• `orders_clean.csv` & `order_items_clean.csv`<br>• `forecast_7_hari.csv` & `saran_stok.csv`<br>• `ringkasan_rata_rata_lipatan.csv` & `evaluasi_semua_lipatan.csv` |
| **B** | **[`kode_B_rekomendasi_menu_item_to_item/`](data/modules/kode_B_rekomendasi_menu_item_to_item/)** | **Recommender Item-to-Item**<br>*(Halaman QR Pelanggan)* | **Wajib** | • `menu_top_recommendations.csv` *(Top-5 rekomendasi per menu, 985 baris)*<br>• `menu_cooccurrence_pairs.csv` *(4.168 pasangan Cosine + Lift)*<br>• `recommender_baskets_train.csv` (80%) & `recommender_baskets_test.csv` (20%)<br>• `menu_items_clean.csv` & `order_items_clean.csv`<br>• `evaluasi_recommender_3_metode.csv` |
| **C** | **[`kode_C_chatbot_menu_rag/`](data/modules/kode_C_chatbot_menu_rag/)** | **Gen AI / RAG Knowledge Base**<br>*(Halaman QR, Kanal Chat)* | **Wajib** | • `chatbot_rag_knowledge_chunks.csv` *(202 dokumen RAG: info resto, jam buka, fasilitas, katalog, komposisi BOM, & tag alergen)*<br>• `menu_items_clean.csv` *(199 menu)*<br>• `menu_option_groups.csv` (307 grup) & `menu_option_choices.csv` (809 opsi)<br>• `menu_top_recommendations.csv`<br>• `chatbot_context_snapshot.json` |
| **D** | **[`kode_D_klasifikasi_intent_chatbot/`](data/modules/kode_D_klasifikasi_intent_chatbot/)** | **Klasifikasi Teks (5 Kelas)**<br>*(Router Chatbot)* | **Nilai Tambah** | • `intent_dataset_clean.csv` *(546 kalimat unik bersih: `pemesanan`, `tanya_menu`, `info_resto`, `keluhan`, `lainnya`)*<br>• `intent_train.csv` (436 baris — 80%) & `intent_test.csv` (110 baris — 20%)<br>• `intent_raw.csv` *(994 kalimat mentah sebelum deduplikasi)*<br>• `evaluasi_intent_4_metode.csv` |
| **E** | **[`kode_E_analisis_sentimen_ulasan/`](data/modules/kode_E_analisis_sentimen_ulasan/)** | **Klasifikasi Teks (Sentimen)**<br>*(Dashboard Pemilik)* | **Nilai Tambah** | • `reviews_clean.csv` *(2.000 ulasan pelanggan berbahasa Indonesia)*<br>• `reviews_independent_handwritten_test_100.csv` *(100 kalimat uji tulisan tangan: normal & sulit/negasi)*<br>• `reviews_v2_prediksi.csv` *(Hasil prediksi Out-of-Fold 5-Fold CV + skor)*<br>• `evaluasi_sentimen_7_metode.csv` |

---

## 9. Cara Menjalankan Pipeline Data Science

```powershell
cd "c:\Kerjaan Septyan\STUDI INDEPENDEN\Output\dicoding-capstone-ds"
py -3.12 scripts/run_ds_pipeline.py
py -3.12 scripts/build_module_b_and_d.py
py -3.12 scripts/organize_datasets_by_module.py
```

Perintah di atas akan:
1. Mengaudit seluruh dataset mentah di `data/raw/`.
2. Menghasilkan dataset bersih siap pakai di `data/processed/` dan mengelompokkannya ke dalam 5 folder modul di `data/modules/kode_A_*` s.d. `kode_E_*`.
3. Menjalankan *Data Quality Verification Gate* (`assert` konsistensi finansial & *anti-leakage chronological/stratified split*).
4. Menyimpan laporan evaluasi JSON di `data/processed/ds_evaluation_summary.json`.

## Keseimbangan kelas pada modul D dan E

Jumlah latih dan uji berikut dihitung dari pembagian yang dipakai oleh skrip pelatihan. Regresi logistik memakai `class_weight="balanced"` agar kesalahan pada kelas kecil mendapat bobot yang lebih besar. Data uji mempertahankan distribusi aslinya.

| Model / kelas | Latih | Uji | Presisi | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Intent DS · info_resto | 82 | 21 | 1,000 | 1,000 | 1,000 |
| Intent DS · keluhan | 83 | 20 | 1,000 | 1,000 | 1,000 |
| Intent DS · lainnya | 55 | 14 | 1,000 | 1,000 | 1,000 |
| Intent DS · pemesanan | 118 | 30 | 1,000 | 1,000 | 1,000 |
| Intent DS · tanya_menu | 98 | 25 | 1,000 | 1,000 | 1,000 |
| Sentimen M6 · negatif | 2.313 | 50 | 0,941 | 0,960 | 0,950 |
| Sentimen M6 · positif | 3.442 | 50 | 0,959 | 0,940 | 0,949 |

Pada 110 kalimat uji sintetis, model intent DS lima kelas mengklasifikasikan semua contoh dengan benar. Router aplikasi menggunakan model enam kelas yang dievaluasi terpisah. [Hasil router](https://github.com/luthfiabdllh/dicoding-capstone-ai#evaluasi-router-intent-dan-guardrail).

Untuk M6 skema B, korpus sintetis menyumbang 1.952 negatif dan 2.048 positif. Ulasan rating 1–2 menambah 361 negatif dan rating 4–5 menambah 1.394 positif. Sebanyak 245 ulasan bintang tiga dikeluarkan dari pelatihan berlabel. Evaluasi menggunakan 100 komentar independen. Model mengenali 48 dari 50 negatif dan 47 dari 50 positif. Pemeriksaan ulang artefak versi scikit-learn 1.8.0 menggunakan 1.9.1 menghasilkan peringatan kompatibilitas. [Skrip pelatihan M6](scripts/train_and_export_models.py) · [Data uji intent](data/processed/intent_test.csv) · [Data uji sentimen](data/modules/kode_E_analisis_sentimen_ulasan/reviews_independent_handwritten_test_100.csv).

### Atribusi sumber proyek

| Sumber | Fungsi | Ketentuan penggunaan dalam proyek |
|---|---|---|
| [Katalog Banyu Bening](https://restobanyubening.com/) | Menu, harga dan nama produk untuk katalog serta konteks chatbot | Cantumkan asal. Izin redistribusi aset mitra belum tercatat. |
| [Bahan dan resep](data/raw/bahan_resep_banyu_bening.xlsx) | BOM, satuan, estimasi HPP dan kebutuhan bahan | Turunan katalog dan takaran tim. Gunakan sebagai estimasi studi kasus. |
| [Transaksi dan waktu pesanan](data/raw) | Forecast dan keranjang rekomendasi | Data simulasi dengan seed. Tidak mewakili omzet aktual. |
| [Ulasan sintetis dan uji tulisan tangan](data/modules/kode_E_analisis_sentimen_ulasan) | Latih dan evaluasi sentimen | Data evaluasi internal. Laporkan set independen terpisah. |
| [Korpus intent DS](data/modules/kode_D_klasifikasi_intent_chatbot) dan [korpus intent AI](https://github.com/luthfiabdllh/dicoding-capstone-ai/tree/main/data/intent) | Latih dan evaluasi klasifikasi pesan | Korpus sintetis, parafrase dan contoh tim. Set uji AI memakai label draf. |
| [Data olahan A–E](data/modules) | Deret waktu, pasangan menu, konteks RAG, label dan prediksi | Produk turunan mengikuti batas sumber asal. [Kamus data](docs/DATA_DICTIONARY.md). |
| [API NestJS](https://github.com/d-arsya/dicoding-capstone-backend) dan [FastAPI tim](https://github.com/luthfiabdllh/dicoding-capstone-ai) | Katalog tenant, pesanan, rekomendasi dan inferensi | Akses sesuai peran, tenant dan token layanan. |
| [Groq](https://console.groq.com/docs/legal), [Gemini](https://ai.google.dev/gemini-api/terms), [DeepSeek](https://api-docs.deepseek.com/) | Penyedia yang didukung chatbot dan evaluasi | Berlaku ketentuan, kuota dan tarif masing-masing penyedia. Uji router lokal menggunakan agen tiruan. |

Dependensi langsung frontend dan backend di bawah memakai metadata paket yang terpasang. Tautan paket memuat sumber dan berkas lisensinya.

### Library frontend

| Paket | Fungsi menurut penerbit | Lisensi paket |
|---|---|---|
| [@base-ui/react](https://www.npmjs.com/package/@base-ui/react) | Base UI is a library of headless ('unstyled') React components and low-level hooks. You gain complete control over your app's CSS and accessibility features. | MIT |
| [@fontsource-variable/lexend](https://www.npmjs.com/package/@fontsource-variable/lexend) | Self-host the Lexend font in a neatly bundled NPM package. | OFL-1.1 |
| [@hookform/resolvers](https://www.npmjs.com/package/@hookform/resolvers) | React Hook Form validation resolvers: Yup, Joi, Superstruct, Zod, Vest, Class Validator, io-ts, Nope, computed-types, TypeBox, arktype, Typanion, Effect-TS and VineJS | MIT |
| [@tailwindcss/vite](https://www.npmjs.com/package/@tailwindcss/vite) | A utility-first CSS framework for rapidly building custom user interfaces. | MIT |
| [@tanstack/devtools-vite](https://www.npmjs.com/package/@tanstack/devtools-vite) | TanStack Vite plugin used to enhance the core devtools with additional functionalities | MIT |
| [@tanstack/eslint-config](https://www.npmjs.com/package/@tanstack/eslint-config) | Shared ESLint config used by TanStack projects. | MIT |
| [@tanstack/react-devtools](https://www.npmjs.com/package/@tanstack/react-devtools) | TanStack Devtools is a set of tools for building advanced devtools for your React application. | MIT |
| [@tanstack/react-query](https://www.npmjs.com/package/@tanstack/react-query) | Hooks for managing, caching and syncing asynchronous and remote data in React | MIT |
| [@tanstack/react-router](https://www.npmjs.com/package/@tanstack/react-router) | Modern and scalable routing for React applications | MIT |
| [@tanstack/react-router-devtools](https://www.npmjs.com/package/@tanstack/react-router-devtools) | Modern and scalable routing for React applications | MIT |
| [@tanstack/react-table](https://www.npmjs.com/package/@tanstack/react-table) | Headless UI for building powerful tables & datagrids for React. | MIT |
| [@tanstack/router-cli](https://www.npmjs.com/package/@tanstack/router-cli) | Modern and scalable routing for React applications | MIT |
| [@tanstack/router-plugin](https://www.npmjs.com/package/@tanstack/router-plugin) | Modern and scalable routing for React applications | MIT |
| [@types/node](https://www.npmjs.com/package/@types/node) | TypeScript definitions for node | MIT |
| [@types/react](https://www.npmjs.com/package/@types/react) | TypeScript definitions for react | MIT |
| [@types/react-dom](https://www.npmjs.com/package/@types/react-dom) | TypeScript definitions for react-dom | MIT |
| [@vitejs/plugin-react](https://www.npmjs.com/package/@vitejs/plugin-react) | The default Vite plugin for React projects | MIT |
| [axios](https://www.npmjs.com/package/axios) | Promise based HTTP client for the browser and node.js | MIT |
| [centrifuge](https://www.npmjs.com/package/centrifuge) | JavaScript client SDK for bidirectional communication with Centrifugo and Centrifuge-based server from browser, NodeJS and React Native | MIT |
| [class-variance-authority](https://www.npmjs.com/package/class-variance-authority) | Class Variance Authority 🧬 | Apache-2.0 |
| [cn](https://www.npmjs.com/package/cn) | Fast, small, compiled class-name merging for Tailwind CSS. Drop-in replacement for clsx + tailwind-merge. | MIT |
| [eslint](https://www.npmjs.com/package/eslint) | An AST-based pattern checker for JavaScript. | MIT |
| [lucide-react](https://www.npmjs.com/package/lucide-react) | A Lucide icon library package for React applications. | ISC |
| [msw](https://www.npmjs.com/package/msw) | The industry standard for API mocking in JavaScript. | MIT |
| [openapi-typescript](https://www.npmjs.com/package/openapi-typescript) | Convert OpenAPI 3.0 & 3.1 schemas to TypeScript | MIT |
| [prettier](https://www.npmjs.com/package/prettier) | Prettier is an opinionated code formatter | MIT |
| [qrcode.react](https://www.npmjs.com/package/qrcode.react) | React component to generate QR codes | ISC |
| [react](https://www.npmjs.com/package/react) | React is a JavaScript library for building user interfaces. | MIT |
| [react-dom](https://www.npmjs.com/package/react-dom) | React package for working with the DOM. | MIT |
| [react-hook-form](https://www.npmjs.com/package/react-hook-form) | Performant, flexible and extensible forms library for React Hooks | MIT |
| [recharts](https://www.npmjs.com/package/recharts) | React charts | MIT |
| [shadcn](https://www.npmjs.com/package/shadcn) | Add components to your apps. | MIT |
| [sonner](https://www.npmjs.com/package/sonner) | An opinionated toast component for React. | MIT |
| [tailwindcss](https://www.npmjs.com/package/tailwindcss) | A utility-first CSS framework for rapidly building custom user interfaces. | MIT |
| [tw-animate-css](https://www.npmjs.com/package/tw-animate-css) | TailwindCSS v4.0 compatible replacement for `tailwindcss-animate`. | MIT |
| [typescript](https://www.npmjs.com/package/typescript) | TypeScript is a language for application scale JavaScript development | Apache-2.0 |
| [vite](https://www.npmjs.com/package/vite) | Native-ESM powered web dev build tool | MIT |
| [vitest](https://www.npmjs.com/package/vitest) | Next generation testing framework powered by Vite | MIT |
| [zod](https://www.npmjs.com/package/zod) | TypeScript-first schema declaration and validation library with static type inference | MIT |

### Library backend

| Paket | Fungsi menurut penerbit | Lisensi paket |
|---|---|---|
| [@aws-sdk/client-s3](https://www.npmjs.com/package/@aws-sdk/client-s3) | AWS SDK for JavaScript S3 Client for Node.js, Browser and React Native | Apache-2.0 |
| [@aws-sdk/s3-request-presigner](https://www.npmjs.com/package/@aws-sdk/s3-request-presigner) | Dependensi dicoding-capstone-backend | Apache-2.0 |
| [@getbrevo/brevo](https://www.npmjs.com/package/@getbrevo/brevo) | Brevo SDK for Node.js with TypeScript support. | Lihat lisensi pada distribusi paket |
| [@nestjs/cli](https://www.npmjs.com/package/@nestjs/cli) | The Nest CLI: create NestJS applications, generate modules, controllers and CRUD resources, and build, run and watch projects and monorepos. | MIT |
| [@nestjs/common](https://www.npmjs.com/package/@nestjs/common) | Decorators, pipes, exceptions and utilities for NestJS applications: @Controller(), @Injectable(), @Body(), ValidationPipe, HttpException and more. | MIT |
| [@nestjs/config](https://www.npmjs.com/package/@nestjs/config) | Configuration for NestJS: load .env files and custom configuration, validate it at startup, and read it through an injectable ConfigService. | MIT |
| [@nestjs/core](https://www.npmjs.com/package/@nestjs/core) | The core of NestJS, a TypeScript framework for Node.js backends: modules, dependency injection and the request pipeline, on Express, Fastify or node:http. | MIT |
| [@nestjs/jwt](https://www.npmjs.com/package/@nestjs/jwt) | Sign and verify JSON Web Tokens in NestJS with an injectable JwtService, built on jsonwebtoken. | MIT |
| [@nestjs/mau](https://www.npmjs.com/package/@nestjs/mau) | Nest - modern, fast, powerful node.js web framework (@mau) | MIT |
| [@nestjs/platform-express](https://www.npmjs.com/package/@nestjs/platform-express) | Run NestJS on Express: the HTTP adapter with Express middleware, file uploads through Multer, static assets and view engines. | MIT |
| [@nestjs/schedule](https://www.npmjs.com/package/@nestjs/schedule) | Scheduled jobs for NestJS: cron jobs, intervals and timeouts as decorators on provider methods, which can also be created and stopped at runtime. | MIT |
| [@nestjs/schematics](https://www.npmjs.com/package/@nestjs/schematics) | The generators behind the Nest CLI: scaffold NestJS applications, libraries, modules, controllers, services and CRUD resources. | MIT |
| [@nestjs/swagger](https://www.npmjs.com/package/@nestjs/swagger) | OpenAPI for NestJS: generate the API document from controllers and decorators, serve Swagger UI, and derive request types with mapped types. | MIT |
| [@nestjs/testing](https://www.npmjs.com/package/@nestjs/testing) | Testing for NestJS: build a test module, replace providers with mocks, and run end-to-end tests against a real application. | MIT |
| [@nestjs/throttler](https://www.npmjs.com/package/@nestjs/throttler) | A Rate-Limiting module for NestJS to work on Express, Fastify, Websockets, Socket.IO, and GraphQL, all rolled up into a simple package. | MIT |
| [@nestjs/typeorm](https://www.npmjs.com/package/@nestjs/typeorm) | TypeORM for NestJS: connections and repositories through dependency injection, entities, transactions and multiple databases. | MIT |
| [@scalar/nestjs-api-reference](https://www.npmjs.com/package/@scalar/nestjs-api-reference) | NestJS module to serve beautiful, interactive API documentation from OpenAPI/Swagger documents. | MIT |
| [@types/bcrypt](https://www.npmjs.com/package/@types/bcrypt) | TypeScript definitions for bcrypt | MIT |
| [@types/cookie-parser](https://www.npmjs.com/package/@types/cookie-parser) | TypeScript definitions for cookie-parser | MIT |
| [@types/express](https://www.npmjs.com/package/@types/express) | TypeScript definitions for express | MIT |
| [@types/node](https://www.npmjs.com/package/@types/node) | TypeScript definitions for node | MIT |
| [@types/pg](https://www.npmjs.com/package/@types/pg) | TypeScript definitions for pg | MIT |
| [@types/supertest](https://www.npmjs.com/package/@types/supertest) | TypeScript definitions for supertest | MIT |
| [@vitest/coverage-v8](https://www.npmjs.com/package/@vitest/coverage-v8) | V8 coverage provider for Vitest | MIT |
| [@zxing/library](https://www.npmjs.com/package/@zxing/library) | TypeScript port of ZXing multi-format 1D/2D barcode image processing library. | Apache-2.0 |
| [bcrypt](https://www.npmjs.com/package/bcrypt) | A bcrypt library for NodeJS. | MIT |
| [cookie-parser](https://www.npmjs.com/package/cookie-parser) | Parse HTTP request cookies | MIT |
| [csrf-csrf](https://www.npmjs.com/package/csrf-csrf) | A utility package to help implement stateless CSRF protection using the signed Double Submit Cookie Pattern in express. | ISC |
| [file-type](https://www.npmjs.com/package/file-type) | Detect the file type of a file, stream, or data | MIT |
| [helmet](https://www.npmjs.com/package/helmet) | help secure Express/Connect apps with various HTTP headers | MIT |
| [nestjs-pino](https://www.npmjs.com/package/nestjs-pino) | Pino logger for NestJS | MIT |
| [oxlint](https://www.npmjs.com/package/oxlint) | Linter for the JavaScript Oxidation Compiler | MIT |
| [oxlint-tsgolint](https://www.npmjs.com/package/oxlint-tsgolint) | High-performance type-aware TypeScript linter powered by typescript-go, for use with oxlint. | MIT |
| [pg](https://www.npmjs.com/package/pg) | PostgreSQL client - pure javascript & libpq with the same API | MIT |
| [pino](https://www.npmjs.com/package/pino) | super fast, all natural json logger | MIT |
| [pino-http](https://www.npmjs.com/package/pino-http) | High-speed HTTP logger for Node.js | MIT |
| [pino-pretty](https://www.npmjs.com/package/pino-pretty) | Prettifier for Pino log lines | MIT |
| [prettier](https://www.npmjs.com/package/prettier) | Prettier is an opinionated code formatter | MIT |
| [reflect-metadata](https://www.npmjs.com/package/reflect-metadata) | Polyfill for Metadata Reflection API | Apache-2.0 |
| [rxjs](https://www.npmjs.com/package/rxjs) | Reactive Extensions for modern JavaScript | Apache-2.0 |
| [sharp](https://www.npmjs.com/package/sharp) | High performance Node.js image processing, the fastest module to resize JPEG, PNG, WebP, GIF, AVIF and TIFF images | Apache-2.0 |
| [source-map-support](https://www.npmjs.com/package/source-map-support) | Fixes stack traces for files with source maps | MIT |
| [supertest](https://www.npmjs.com/package/supertest) | SuperAgent driven library for testing HTTP servers | MIT |
| [typeorm](https://www.npmjs.com/package/typeorm) | Data-Mapper ORM for TypeScript and ES2023+. Supports MySQL/MariaDB, PostgreSQL, MS SQL Server, Oracle, SAP HANA, SQLite, MongoDB databases. | MIT |
| [typescript](https://www.npmjs.com/package/typescript) | TypeScript is a language for application scale JavaScript development | Apache-2.0 |
| [vitest](https://www.npmjs.com/package/vitest) | Next generation testing framework powered by Vite | MIT |
| [zod](https://www.npmjs.com/package/zod) | TypeScript-first schema declaration and validation library with static type inference | MIT |

### Library Python untuk AI dan analisis data

| Library | Fungsi | Ketentuan |
|---|---|---|
| [alembic](https://pypi.org/project/alembic/) | A database migration tool for SQLAlchemy. | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [asyncpg](https://pypi.org/project/asyncpg/) | An asyncio PostgreSQL driver | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [boto3](https://pypi.org/project/boto3/) | The AWS SDK for Python (Boto3) | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [fastapi](https://pypi.org/project/fastapi/) | FastAPI framework, high performance, easy to learn, fast to code, ready for production | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [httpx](https://pypi.org/project/httpx/) | The next generation HTTP client. | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [joblib](https://pypi.org/project/joblib/) | Lightweight pipelining with Python functions | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [jupyter](https://pypi.org/project/jupyter/) | Menjalankan notebook | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [matplotlib](https://pypi.org/project/matplotlib/) | Visualisasi hasil | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [numpy](https://pypi.org/project/numpy/) | Fundamental package for array computing in Python | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [openai](https://pypi.org/project/openai/) | The official Python library for the openai API | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [openpyxl](https://pypi.org/project/openpyxl/) | Baca dan tulis Excel | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [pandas](https://pypi.org/project/pandas/) | Pengolahan tabel | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [pydantic](https://pypi.org/project/pydantic/) | Data validation using Python type hints | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [pydantic-settings](https://pypi.org/project/pydantic-settings/) | Settings management using Pydantic | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [pyjwt](https://pypi.org/project/pyjwt/) | JSON Web Token implementation in Python | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [pytest](https://pypi.org/project/pytest/) | pytest: simple powerful testing with Python | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [pytest-asyncio](https://pypi.org/project/pytest-asyncio/) | Pytest support for asyncio | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [pyyaml](https://pypi.org/project/pyyaml/) | YAML parser and emitter for Python | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [ruff](https://pypi.org/project/ruff/) | An extremely fast Python linter and code formatter, written in Rust. | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [scikit-learn](https://pypi.org/project/scikit-learn/) | A set of python modules for machine learning and data mining | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [scipy](https://pypi.org/project/scipy/) | Fundamental algorithms for scientific computing in Python | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [seaborn](https://pypi.org/project/seaborn/) | Visualisasi statistik | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [sqlalchemy](https://pypi.org/project/sqlalchemy/) | Database Abstraction Library | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
| [uvicorn](https://pypi.org/project/uvicorn/) | The lightning-fast ASGI server. | Lisensi distribusi pada halaman paket dan berkas LICENSE. |
