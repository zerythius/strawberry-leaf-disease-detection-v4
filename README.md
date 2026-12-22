# BerryScan · Skrining kondisi tanaman stroberi

MobileNetV2 mengklasifikasikan satu foto daun, bunga, atau buah. Aplikasi Streamlit dan skrip offline memakai TFLite serta modul bersama `inferensi.py`. Hasil merupakan petunjuk awal. Beberapa penyebab dapat menghasilkan gejala serupa.

Aplikasi memakai `run_9kelas_v4` dengan ambang penerimaan 80,01%. Buka **Panduan** untuk cara memotret atau **Pustaka** untuk mengenali gejala. **Riwayat** menyimpan maksimal 10 pemeriksaan di tab dan hilang saat halaman dimuat ulang. Foto unggahan diproses di server Streamlit. Aplikasi tidak menuliskannya ke disk.

## Streamlit Community Cloud

1. Di [Streamlit Community Cloud](https://share.streamlit.io/), buat aplikasi dari repositori `zerythius/strawberry-leaf-disease-detection-v4`.
2. Pilih cabang `main`, berkas utama `app.py` dan Python 3.12 pada pengaturan lanjutan. Aplikasi tidak memerlukan secrets.
3. Setelah aplikasi terbuka, pilih contoh paling kiri untuk melihat hasil antraknosa dan contoh paling kanan untuk memeriksa alur foto ulang.

Model, label, dan kalibrasi sudah disertakan. Foto contoh berasal dari kolase audit [dataset penelitian](https://www.kaggle.com/datasets/nizier193/strawberry-disease-classification). Contoh hanya untuk demonstrasi fungsi. Ilustrasi dekoratif di beranda dibuat dengan AI dan tidak digunakan sebagai data latih.

## Struktur dan urutan kelas

```text
strawberry-leaf-disease-detection/
├── app.py
├── inferensi.py
├── uji_lapangan.py
├── model_stroberi_mobilenetv2_v4.ipynb
├── requirements.txt          (aplikasi web)
├── requirements-train.txt    (pelatihan dan uji lapangan)
└── stroberi/
    ├── dataset/
    │   ├── healthy/
    │   ├── angular_leafspot/
    │   ├── anthracnose_fruit_rot/
    │   ├── blossom_blight/
    │   ├── calciumdeficiency/
    │   ├── gray_mold/
    │   ├── leaf_scorch/
    │   ├── leaf_spot/
    │   ├── powdery_mildew_fruit/
    │   └── bukan_stroberi/        (opsional)
    ├── field_test/               (subfolder sama untuk foto berlabel)
    └── output/
        ├── run_5kelas_v2/
        └── run_9kelas_v4/        (hasil pelatihan)
            ├── model_stroberi.keras   (lokal)
            ├── model_stroberi.tflite
            ├── labels.json
            ├── calibration.json
            └── model_card.md          (lokal)
```

Urutan di atas menentukan indeks softmax, dimulai dari 0. Sembilan kelas utama meliputi sehat, bercak bersudut, antraknosa buah, hawar bunga, kekurangan kalsium, kapang abu-abu, gosong daun, bercak daun dan embun tepung buah. Embun tepung **daun** pada model lama adalah kategori lain.

Gunakan JPG/JPEG, PNG, BMP atau WebP. Hilangkan folder negatif bila tidak digunakan. Jika ada, isi dengan beragam objek di luar kategori, termasuk tanaman lain dan latar kebun. Folder kosong memicu kesalahan. Model tanpa contoh negatif tetap dapat memberi skor tinggi pada objek asing. Bahkan dengan kelas negatif, penolakan tidak terjamin.

## Instalasi dan aplikasi

Gunakan Python 3.11 atau 3.12 64-bit. Jalankan dari root repo di PowerShell.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Di Linux atau WSL2, ganti dua baris pertama dengan `python3 -m venv .venv` lalu `source .venv/bin/activate`. Di Windows native gunakan CPU. Untuk GPU NVIDIA gunakan Colab atau WSL2 dengan lingkungan TensorFlow GPU yang sesuai. Aplikasi menyediakan unggah foto dan kamera. Akses kamera dari HP memerlukan izin browser dan biasanya HTTPS.

Prioritas paket lengkap adalah `run_9kelas_v4`, `run_v4`, lalu `run_5kelas_v2`. Paket baru harus memuat TFLite, label dan kalibrasi dari run yang sama. Paket lama tanpa kalibrasi memakai T=1 dan ambang 0,60. Perhatikan nama run di layar. Inferensi memakai RGB setelah koreksi EXIF, resize bilinear Pillow, float32 [1,224,224,3] pada 0–255. Normalisasi ke [-1,1] ada di model. Softmax [1,K] dikalibrasi dengan softmax(log(p)/T). Skor di bawah ambang mendapat status tidak yakin. Prediksi negatif di atas ambang ditolak.

## Melatih model

Untuk pelatihan atau uji lapangan, gunakan lingkungan Python tersendiri dan pasang dependensi dengan `python -m pip install -r requirements-train.txt`. Untuk menguji aplikasi saja, jalankan `python -m unittest discover -s tests -v` di lingkungan web.

1. Masukkan foto satu sumber ke folder sesuai kelas. Pisahkan foto lapangan independen sejak awal. Usahakan ada contoh sehat setiap organ dan variasi latar dalam tiap kelas. Hindari satu sesi atau tanaman muncul di beberapa set.
2. Di VS Code buka notebook dengan kernel .venv. Di Colab pilih runtime GPU, taruh `inferensi.py` dan `stroberi/dataset` di MyDrive. Bila berada di subfolder, sesuaikan PROJECT pada sel pertama. Colab menyalin dataset ke ruang lokal baru tiap kali sel pertama dijalankan. Sediakan ruang disk yang cukup. Bobot ImageNet membutuhkan internet saat unduhan pertama.
3. Sesuaikan SOURCE dengan asal dan lisensi dataset. Jalankan sel 1–4. Baca resolusi.csv, rusak.csv, konflik.csv dan split.csv di WORK. Audit kelompok lintas label sebelum lanjut. Jika memperbaiki data, jalankan kembali dari awal.
4. dHash 64-bit meliputi mirror, flip dan kombinasinya. Foto dengan jarak Hamming ≤4 disatukan secara transitif. StratifiedGroupKFold menargetkan 70/15/15 sambil menjaga kelompok utuh. Persentase aktual dapat berbeda. Minimal tiga kelompok independen per kelas diperlukan dan belum tentu cukup untuk split yang layak. Foto satu tanaman dari sudut berbeda bisa lolos dHash. Verifikasi identitas sesi secara manual jika tersedia.
5. Jalankan sel berikutnya. Turunkan BATCH jika memori terbatas. Crop, JPEG, perubahan resolusi, warna, flip, rotasi, cutout dan noise hanya diterapkan ke train. Bobot sampel berasal dari distribusi train. Kedua tahap menggunakan label smoothing 0,1. Head dilatih hingga 10 epoch, lalu 30 lapisan terakhir kecuali BatchNorm hingga 20 epoch. EarlyStopping dan ReduceLROnPlateau memantau loss validasi. Bobot tahap terbaik dipulihkan.
6. Temperature meminimalkan NLL validasi. Mulai 0,60, pilih cakupan tertinggi yang memberi akurasi validasi setidaknya 97% di antara prediksi yakin. Bila gagal, pilih akurasi tertinggi lalu cakupan terbesar. Bila tidak ada skor memenuhi batas, ambang tetap 0,60. Periksa target_met dan coverage. Cakupan kecil membuat estimasi rapuh.
7. Konversi float32 diuji pada **semua** gambar test. Jika top-1 tidak cocok 100%, lihat paritas.csv di WORK. Sel ekspor menghentikan proses sebelum publikasi. Jangan lanjutkan manual setelah error. Skor bisa sedikit berbeda di perangkat lain.
8. Tinjau evaluasi.csv, robustness.csv, gradcam.png dan model_card.md. Grad-CAM menyorot kontribusi positif untuk kelas sebenarnya. Periksa apakah fokus jatuh pada gejala. Simulasi gangguan tidak menggantikan uji kebun. Paket lama dengan nama sama dicadangkan dengan akhiran waktu. Dari Colab salin folder run baru ke stroberi/output lokal.

## Evaluasi lapangan tanpa internet

Pasang dependensi dan salin model sebelum ke kebun. Letakkan foto berlabel di `stroberi/field_test/<nama_kelas>/`. Gunakan foto dari tanaman, kebun atau waktu berbeda yang belum dipakai dalam pelatihan, pemilihan model atau kalibrasi. Catat label bersama penyuluh. Jalankan salah satu perintah berikut.

```bash
python uji_lapangan.py
python uji_lapangan.py --model stroberi/output/run_9kelas_v4/model_stroberi.tflite --images stroberi/field_test --out hasil_uji.csv --png hasil_cm.png
```

Gunakan perintah kedua untuk memastikan run baru yang dinilai. Opsi --labels dan --calib menimpa lokasi file pendamping. Opsi --threshold menerima 0,60 hingga 1 (gunakan titik desimal). File langsung di root foto memperoleh prediksi tanpa ikut evaluasi. Nama subfolder yang tidak dikenali menghentikan proses untuk mencegah penilaian sebagian tanpa disadari.

| Hasil | Isi |
|---|---|
| hasil_uji.csv | Prediksi per foto, skor, status dan tiga kelas teratas |
| hasil_uji_metrik.csv | Precision, recall, F1 dan jumlah foto per kelas. Baris macro memuat rata-rata kelas yang memiliki foto, accuracy total, coverage dan accuracy_confident |
| hasil_cm.png | Baris label sebenarnya, kolom prediksi |

Semua foto berlabel valid masuk metrik utama, termasuk prediksi ragu dan kelas negatif. Coverage menghitung proporsi skor yang mencapai ambang, termasuk penolakan negatif yang yakin. Jika tidak ada label, hanya CSV prediksi dibuat. Pakai nama keluaran berbeda untuk setiap sesi agar hasil terdahulu tidak tertimpa.

## Privasi dan rujukan

Lisensi MIT pada LICENSE berlaku untuk kode. Hak atas dataset, bobot dan foto lapangan perlu diperiksa terpisah. Jangan unggah foto tanpa izin. Git mengabaikan data mentah, file Keras, CSV dan PNG lokal. Untuk repo lama, .gitignore tidak menghapus file yang sudah dilacak. Tinjau dengan `git ls-files stroberi/field_test stroberi/dataset "*.keras" "*.csv"` sebelum publikasi.

Panduan gejala dan tindakan awal mengacu pada [University of Minnesota Extension](https://extension.umn.edu/agriculture/specialty-crops/commercial-fruit-production/strawberry-farming/strawberry-diseases-in-minnesota), [diagnostik bercak daun](https://apps.extension.umn.edu/garden/diagnose/plant/fruit/strawberry/leavesspots.html), [UC IPM untuk embun tepung](https://ipm.ucanr.edu/agriculture/strawberry/powdery-mildew/) dan [UC ANR untuk kekurangan kalsium](https://www.ucanr.edu/site/strawberry-disorders-identification-management/calcium-deficiency).
