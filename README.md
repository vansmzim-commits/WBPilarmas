# Website Pilarmas Grup

Website statis untuk **pilarmas.online**: Edu Wisata Kolam Renang, HD Star Course, Globe.Net, Hydro Pilarmas, dan Global Hospitality.

## Isi folder

| Lokasi | Isi |
|---|---|
| `index.html` dan halaman `.html` lain | Halaman website yang siap tayang |
| `assets/` | CSS, JavaScript, logo, karakter, foto, peta |
| `_sumber/build.py` | Generator halaman (Python). Ubah teks di sini, lalu jalankan ulang |
| `CNAME` | Nama domain untuk GitHub Pages |

## Mengubah isi

1. Edit `_sumber/build.py` (teks, harga, kartu program).
2. Jalankan `python3 _sumber/build.py`. Semua halaman `.html` di folder utama dibuat ulang.
3. Commit dan push.

Nomor WhatsApp admin tiap divisi ada di `assets/app.js` (objek `WA`).

## Link pendaftaran

- HD Star: https://daftarsiswahd.pilarmas.online/
- Les renang: https://daftarlesrenang.pilarmas.online/
- Global Hospitality: https://daftarsiswaghs.pilarmas.online/
- Booking rombongan sekolah, komunitas & ulang tahun: https://n8n.pilarmas.online/webhook/form/booking (tambah `?jenis=sekolah`, `?jenis=komunitas`, atau `?jenis=ultah`). Alamat diatur di konstanta `BOOKING` di `_sumber/build.py`.

## Pembayaran online (DOKU)

Kode layanan pembayaran ada di `_pembayaran/` (tidak ikut tayang). Lihat `_pembayaran/README.md`.

## Memasang di pilarmas.online

**Yang berjalan sekarang (Nov 2026):** website dilayani Caddy di VPS 202.134.242.165, folder `/var/www/pilarmas.online`. Setelah `build.py`, salin file `.html` dan `assets/` ke folder itu. Layanan pembayaran ada di `bayar.pilarmas.online` (lihat `_pembayaran/README.md`).

Alternatif:

**GitHub Pages:** Settings → Pages → Source: branch `main`, folder `/ (root)`. Domain sudah diisi lewat file `CNAME`. Di pengelola DNS domain, arahkan `pilarmas.online` (record A) ke 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153, dan `www` (CNAME) ke `<akun>.github.io`.

**VPS / hosting sendiri:** salin seluruh isi folder (kecuali `_sumber/`) ke document root web server. Tidak perlu PHP atau database.
