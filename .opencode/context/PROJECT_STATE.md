# PROJECT_STATE

Terakhir diperbarui: 2026-12-27

## Identitas
- Proyek: **Jajanin Bandung** — direktori kuliner personal Bandung Raya (`src/data/site.ts`, resmi ditetapkan di `D-025`).
- Root: `D:\Project\Kuliner`
- Repo: branch `main`, remote `origin` = https://github.com/syuhadaThemySabri/jajaninbandung.git.
- Rencana utama: `PROJECT_PLAN_DIREKTORI_KULINER_BANDUNG_RAYA.md` (salinan aktif + addendum di `docs/PROJECT_PLAN.md`).
- Arah desain & kalibrasi suara: `docs/DESIGN.md` (disetujui pemilik proyek pada `D-019` dan `D-021`).

## Stack
- Astro 5 (`astro` ^5.16.0) + Content Layer (`glob` loader & Zod `astro/zod`) + TypeScript + paket font lokal OFL (`@fontsource-variable/fraunces`, `@fontsource-variable/plus-jakarta-sans`) + GitHub Pages (`base: '/jajaninbandung'`).
- Terverifikasi di mesin: Python 3.15.0, Node v24.22.0, npm 12.2.3.

## Fase
- Sprint 0: selesai dan disetujui (`8b4ddde`).
- Sprint 1: selesai dan tampilan disetujui (`40a7441`).
- Sprint 2: selesai dan gaya bahasa baru disetujui (`eecfeb1`).
- Sprint 3: selesai dan disetujui (`673c9d0`).
- Sprint 4: selesai dan disetujui (`0edf7af`, plus perbaikan top bar 1 baris di Mode Siang/Malam pada `7cc814c`).
- Sprint 5: selesai dan disetujui (`592a4c1`).
- Sprint 6: selesai dan disetujui (`db77240`).
- Sprint 7: selesai (`22e4b28`).
- Sprint 8 (Tahap 1 — Sinkronisasi Data): selesai pada 2026-12-23 (`scripts/sync_from_excel.py` & `scripts/verify_places.mjs` dibangun; 68 dari 74 tempat sudah tersinkron dari Excel dengan tautan Google Maps valid ke status `published` & `verified`, 8 nama tempat dikoreksi, 6 tempat tanpa link Maps tetap aman di `needs_review`).
- Sprint 8 (Tahap 3 — Penyelesaian 6 entri tersisa): selesai pada 2026-12-26 (`D-024`: 3 tempat dihapus dari daftar aktif yaitu `d-okeh`, `reds-dipo-seafood`, dan `taiyaki-bungeoppang`; 3 tempat lainnya yaitu `lomie-telkom`, `mie-baso-pangsit-miskam`, dan `baso-tahu-pak-ade` resmi `published` memakai patokan lokasi catatan awal dengan penanda jujur `unverified`). Total **71 dari 71 tempat aktif kini `published`**.
- Sprint 8 (Peluncuran & Identitas Final): selesai pada 2026-12-26 (`D-025`: nama resmi **Jajanin Bandung** & favicon baru; `D-026`: palet Hero Teal + Pastel).
- Visual Refresh "Buku Saku Kuliner Bandung" (`D-027`): selesai pada 2026-12-27. Palet beralih ke **Warm Paper** (Mode Siang) & **Warm Dark** (Mode Malam), sentuhan taktil zine/buku saku (SVG grain, dashed/double hairline, hard offset shadow, monospace `tabular-nums`, indeks tipografi), header mobile 1 baris, filter `/direktori/` ringkas dengan horizontal chip kategori, kartu indeks seimbang dengan thumbnail kotak ringan (`-thumb.webp`), halaman internal `/komponen/` dihapus dari publik/build, serta sinkronisasi copy kondisional di seluruh halaman.

## Struktur saat ini
- `astro.config.mjs`, `package.json`, `package-lock.json`, `tsconfig.json`, `.github/workflows/deploy.yml`.
- `src/content.config.ts`: definisi koleksi `places` dan `stories`.
- `src/data/`: `site.ts`, `categories.ts`, `tags.ts`, `schemas.ts`, `validatePlaces.ts`.
- `src/content/places/`: 85 file Markdown (`<id>.md`): **85 `published`** (**82 `verified`** dengan titik Google Maps + `addressText` sesuai `D-023`, dan **3 `unverified`** dengan pengecualian `allowPublishWithoutMaps: true` sesuai `D-024`), tersebar di **19 area populer**, **29 tempat** memuat galeri foto/video teroptimasi (`public/images/places/`) plus thumbnail kotak ringan (`-thumb.webp`) untuk foto sampul kartu.
- `src/content/stories/`: 5 artikel cerita panjang (`mie-123.md`, `bakmi-aseu.md`, `tsukamie-noodle-bar.md`, `mie-baso-pangsit-miskam.md`, `mie-baso-bintang-avon.md`) berstatus `published`.
- `src/components/`: `SiteHeader.astro`, `SiteFooter.astro`, `TagBadge.astro`, `LocationMeta.astro`, `VerdictStrip.astro`, `PlaceCard.astro`, `CategoryCard.astro`, `SearchFilterBar.astro`, `StateNotice.astro`, `BackToTop.astro`.
- `src/layouts/BaseLayout.astro`, `src/styles/global.css`.
- `src/pages/`: `index.astro`, `direktori.astro`, `cerita/index.astro`, `cerita/[slug].astro` (5 rute statis), `kategori/[id].astro` (9 rute statis), `tempat/[slug].astro` (85 rute statis `published`), `tentang.astro`, `sitemap.xml.ts`, `404.astro` (`/komponen/` sudah dihapus dari publik).
- `public/`: `favicon.svg`, `robots.txt`, `.nojekyll`.
- `dokumentasi/`: 85 folder khusus per tempat (`dokumentasi/<slug>/foto/` dan `dokumentasi/<slug>/review.md`); file mentah di `foto/` diabaikan `.gitignore`, sementara hasil optimasi (`npm run optimize:media`) disimpan di `public/images/places/`.
- `scripts/`: `sprint0_build_inventory.py`, `sprint0_verify_inventory.py`, `sprint2_migrate_places.py`, `sprint2_verify_migration.mjs`, `export_maps_workbook.py`, `sync_from_excel.py`, `apply_resolved_areas.py`, `sync_place_folders.mjs`, `optimize_media.py`, `watch_place_folders.mjs`, `verify_places.mjs`, `sprint7_audit.mjs`.
- `docs/`: `PROJECT_PLAN.md`, `DESIGN.md`, `DATA_AUDIT.md`, `OPEN_QUESTIONS.md`.

## Fakta terverifikasi
- `npm run optimize:media` -> 143 foto WebP proporsional utuh (0 crop, maks 1800px, total 25.26 MB, maks 456.3 KB/foto) + 29 thumbnail sampul kotak (`320x320` `-thumb.webp`) + 7 video MP4 pada 29 tempat (`1187.51 MB -> 121.42 MB`, hemat `89.8%`).
- `npm run verify:places` -> OK (85 file valid: 85 published, 0 needs_review, 82 URL Google Maps unik).
- `npm run build` (`astro check && astro build`) -> `0 errors, 0 warnings, 0 hints`; membangun **104 halaman HTML** + `/sitemap.xml` (halaman `/komponen/` tidak ter-publish).
- `npm run audit:site` -> `Audit Sprint 7 OK`: **104 halaman HTML valid**, **3.484 tautan/aset internal utuh**, 103 URL di `sitemap.xml`, `robots.txt` & `.nojekyll` tersedia, 0 em dash, 0 broken link, 0 referensi `/komponen/`.
- Verifikasi interaktif headless Chromium pada `375x812` dan `1440x900` (Mode Siang & Mode Malam): restore filter & scroll pada browser Back dan tombol `← Kembali`, tombol mengambang `↑ Atas`, tutup drawer saat tap di luar header, active nav `Direktori` di `/tempat/*` & `/kategori/*`, chip pindah kategori cepat, placeholder utuh di `375px`, dan galeri foto `/tempat/bakmi-abud/` tampil mulus tanpa kotak kosong putih.

## Isu dan pertanyaan terbuka
- Lihat `docs/OPEN_QUESTIONS.md` bagian Masih terbuka (4 butir, tidak memblokir Sprint 4). Pengisian `mapsLinks` dapat ditahan sementara dan dicicil saat pemilik siap mempublikasikan listing (`D-021`).

## Aturan aktif
- Tidak mengarang data. Push setiap perubahan ke GitHub (`origin/main`). Antislop mode `DURING` dan kalibrasi suara `Review panjang.txt` (`D-019`) aktif tanpa karakter em dash.
