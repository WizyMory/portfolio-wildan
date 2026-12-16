# Portofolio Wildan Fauzi

Situs portofolio robotika dan kecerdasan buatan. Beranda, detail proyek, dan galeri awal menggunakan isi serta gambar dari `Portofolio.pdf`. Situs dibangun dengan Python 3 tanpa paket tambahan, dipublikasikan lewat GitHub Pages, dan bisa diperbarui lewat formulir Pages CMS.

[Repo portofolio](https://github.com/WizyMory/portfolio-wildan) · [Alamat situs GitHub Pages](https://wizymory.github.io/portfolio-wildan/) · [Buka Pages CMS](https://app.pagescms.org/)

Untuk pembaruan rutin setelah CMS terhubung, mulai dari [cara menambah atau mengedit konten](#4-tambahkan-atau-edit-konten).

## 1. Buka situs di komputer

Dari terminal Linux, jalankan perintah berikut dari folder proyek.

```bash
cd /mnt/UbuntuData/portfolio-wildan
python3 tools/build.py
python3 -m http.server --bind 127.0.0.1 --directory dist 8000
```

Buka [http://127.0.0.1:8000](http://127.0.0.1:8000) di browser. Tekan Ctrl+C untuk menghentikan server. Kalau folder dipindah, sesuaikan perintah `cd`. Jalankan ulang perintah build setelah mengubah file sumber, lalu muat ulang halaman.

## 2. Publikasikan ke GitHub Pages

Bagian ini untuk aktivasi pertama atau jika pindah ke repo baru. Repo proyek ini adalah [WizyMory/portfolio-wildan](https://github.com/WizyMory/portfolio-wildan).

1. Jika menyalin proyek ke repo lain, buat [repo GitHub kosong](https://github.com/new) dengan visibilitas **Public** jika memakai GitHub Free. Folder proyek sudah punya `README.md` dan `.gitignore`.
2. Jalankan perintah di bawah dari folder proyek. Ganti `USERNAME` dan `portfolio` sesuai nama akun dan repo. Jika folder ini sudah menjadi repo Git lokal dengan commit awal, lewati `git init`, `git add`, dan `git commit`. Jika `origin` sudah ada, periksa dulu dengan `git remote -v` dan gunakan remote yang menunjuk repo portofolio.

   ```bash
   git init -b main
   git add .
   git commit -m "Build robotics portfolio"
   git remote add origin https://github.com/USERNAME/portfolio.git
   git push -u origin main
   ```

3. Buka repo di GitHub. Pilih **Settings → Pages → Build and deployment → Source → GitHub Actions**.
4. Buka **Actions → Deploy portfolio to GitHub Pages → Run workflow**, pilih **main**, lalu klik **Run workflow**. Ini juga bisa dipakai kalau push pertama sempat gagal karena GitHub Pages belum aktif.
5. Setelah workflow berhasil, buka **Settings → Pages → Visit site**. Repo `portfolio` memakai alamat `https://USERNAME.github.io/portfolio/`. Repo bernama `USERNAME.github.io` memakai alamat `https://USERNAME.github.io/`. Situs mendukung keduanya.

Repo publik dan situs memuat foto, keterangan proyek, serta tautan kontak dari portofolio. Periksa informasi yang ingin kamu tampilkan sebelum push pertama. [Panduan GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## 3. Hubungkan Pages CMS

1. Buka [Pages CMS](https://app.pagescms.org/) dan masuk dengan akun GitHub pemilik repo.
2. Saat diminta memasang GitHub App **Pages CMS**, pilih akun pemilik repo, lalu **Only select repositories** dan pilih repo portofolio.
3. Pilih repo portofolio dan branch **main** di Pages CMS. File `.pages.yml` sudah menyiapkan menu **Profil & Kontak**, **Proyek**, dan **Prestasi & Sertifikasi**. [Panduan Pages CMS](https://pagescms.org/docs/quick-start/)

## 4. Tambahkan atau edit konten

### Proyek

1. Pilih **Proyek**, lalu buat entri baru atau buka proyek yang mau diedit.
2. Isi judul, bidang, ringkasan kartu, dan deskripsi. Tambahkan tahun, kontribusi, teknologi, tautan demo, dan tautan kode jika ada.
3. Pilih atau unggah gambar utama. Tulis deskripsi gambar, lalu tambahkan foto dan keterangan di **Galeri** jika perlu.
4. Aktifkan **Proyek unggulan** jika ingin memprioritaskan proyek di daftar. Proyek unggulan diurutkan lebih dulu, lalu berdasarkan tahun terbaru. Proyek unggulan pertama tampil dalam kartu besar di beranda.
5. Klik **Create entry**. Pages CMS membuat nama file `.json` dari judul dan situs membuat kartu serta halaman detail untuk proyek itu.

### Prestasi atau sertifikasi

1. Pilih **Prestasi & Sertifikasi**, lalu buat entri baru.
2. Pilih **Sertifikasi** atau **Prestasi**. Isi nama, penerbit atau nama acara, dan tahun.
3. Tambahkan tanggal terbit, keterangan, foto dokumen, atau URL verifikasi jika tersedia, lalu klik **Create entry**. Pages CMS membuat nama file dari judul.

### Profil, keahlian, dan kontak

Buka **Profil & Kontak** untuk mengubah foto, perkenalan, bio, dan daftar keahlian. Kamu juga bisa mengganti email publik atau mengisi URL GitHub dan LinkedIn agar tombolnya muncul di situs.

### Setelah klik Simpan

Pages CMS mencatat perubahan sebagai commit di GitHub. Untuk perubahan yang disimpan ke **main**, buka tab **Actions** dan tunggu workflow deploy selesai, lalu buka ulang alamat situs. Masukkan tautan lengkap yang diawali `https://` dan pertahankan branch `main` sebagai branch publikasi.

Untuk mengunggah foto, gunakan pemilih gambar Pages CMS. Foto tersimpan di `assets/media/`, dan entri memakai jalur `/media/nama-file.webp`. Jika CMS belum terhubung, kamu bisa menyunting file JSON di folder `content/` melalui GitHub atau editor lokal, lalu commit ke `main`.

## Struktur proyek

| Lokasi | Isi |
| --- | --- |
| `content/profile.json` | Profil, kontak, dan keahlian |
| `content/projects/` | Satu file JSON per proyek |
| `content/certificates/` | Satu file JSON per prestasi atau sertifikasi |
| `assets/` | CSS dan foto |
| `templates/` | Tata letak beranda, kartu, dan halaman detail |
| `.pages.yml` | Formulir dan folder media Pages CMS |
| `.github/workflows/deploy.yml` | Build dan deploy otomatis |
| `dist/` | Hasil build yang diunggah oleh workflow |

### Kalau pembaruan belum muncul

- **Repo belum terlihat di CMS** — cek apakah GitHub App Pages CMS diberi akses ke repo itu dan branch **main** berisi `.pages.yml`.
- **Entry extension does not match its content schema** — muat ulang Pages CMS pada branch **main** agar formulir memakai aturan nama file terbaru. Pada formulir terbaru, nama file dibuat otomatis dari judul.
- **Situs belum berubah** — cek apakah commit Pages CMS masuk ke **main** dan apakah workflow terbaru berhasil.
- **Build gagal dengan `Media tidak ditemukan`** — buka kembali entri dan pilih gambar yang tersedia, atau kosongkan referensi gambar yang opsional. Simpan kembali untuk memicu deploy baru.
