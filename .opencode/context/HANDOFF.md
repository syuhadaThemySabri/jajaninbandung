# HANDOFF

## 1. Project Context
Direktori kuliner personal Bandung Raya (**Jajanin Bandung**). Astro 5 + Content Layer + GitHub Pages (`base: '/jajaninbandung'`), statis, gratis, mobile-first, ramah lintas usia. Root `D:\Project\Kuliner`. Rencana di `docs/PROJECT_PLAN.md`, arah desain & suara tulisan di `docs/DESIGN.md`.

## 2. Current Status
**Jajanin Bandung** (`D-025`) dengan tampilan **Buku Saku Kuliner Bandung** (`D-027`, palet Warm Paper & Warm Dark lulus WCAG AA/AAA) sudah aktif di `https://syuhadathemysabri.github.io/jajaninbandung/`. Seluruh **85 tempat aktif 100% `published`** (82 dengan titik Google Maps terverifikasi + 3 dengan patokan catatan awal), tersebar di 19 area populer dan 9 kategori (`Mie dan Bakso`, `Baso Tahu dan Batagor`, dst.), lengkap dengan 5 artikel cerita panjang dan **143 foto + 29 thumbnail kartu + 7 video teroptimasi** (`1187.51 MB -> 260.30 MB`) pada **29 tempat**. Halaman internal `/komponen/` sudah dihapus dari publik dan output build.

## 3. Verified Findings
- `npm run optimize:media` -> OK (143 foto WebP proporsional utuh maks 1800px = 25.26 MB + 29 thumbnail kotak 320x320 `-thumb.webp` + 7 video MP4 pada 29 tempat; 1187.51 MB -> 121.42 MB, hemat 89.8%).
- `npm run verify:places` -> OK (85 file valid: 85 published, 0 needs_review, 82 URL Maps unik).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints`; membangun **104 halaman HTML** + `/sitemap.xml`.
- `npm run audit:site` -> OK (104 halaman HTML valid, 3.484 tautan/aset utuh, 103 URL di `sitemap.xml`, 0 em dash, 0 broken link, 0 referensi `/komponen/`).
- Headless Chromium (`375x812`, `1440x900`, Mode Siang & Mode Malam) -> restore scroll + filter di `/direktori/` & `/kategori/*`, tombol `← Kembali` sadar konteks, `↑ Atas`, tutup drawer tap luar, active nav parent state, quick category switcher, placeholder utuh di `375px`, dan pemuatan foto galeri mulus.

## 4. Work in Progress
Tidak ada. Visual refresh Buku Saku Kuliner (`D-027`) dan sinkronisasi konten tuntas.

## 5. Pending Work
- LOW (pemeliharaan & update konten bertahap oleh pemilik): tambah Rating Pribadi & Dateng Lagi (`VerdictStrip`), tempat baru, review panjang baru, atau dokumentasi foto/video baru.

## 6. Constraints dan Asumsi
- Jangan mengarang alamat, koordinat, jam buka, harga, rating, foto, ulasan, wilayah, atau tautan peta.
- Hanya listing `published` dengan `visited: true` dan minimal satu `mapsLinks` terverifikasi (`https://...`) yang boleh tampil di direktori publik (`D-008`, `D-009`).
- Gaya bahasa mengikuti bagian 6 `docs/DESIGN.md` (`D-019`, tanpa em dash).
- Push setiap perubahan ke GitHub (`origin/main`).

## 7. Next Action
Tunggu keputusan pemilik soal nama publik final (Sprint 8) atau pembaruan konten bertahap (rating/repeat order, foto, atau tempat/cerita baru).
