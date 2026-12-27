# DESIGN.md: Arah Visual Direktori Kuliner Personal Bandung Raya

Dokumen ini menetapkan identitas visual, sistem warna, tipografi, ritme tata letak, dan standar aksesibilitas situs sebelum komponen penuh dibangun pada Sprint 3. Seluruh aturan di dokumen ini tunduk pada filter `antislop` (mode `DURING`).

## 1. Karakter dan Kepribadian Produk

- **Esensi:** Catatan meja makan Bandung yang jujur, hangat, dan tertata rapi.
- **Tujuh kata kunci pemilik proyek:**
  1. **Minimalis:** ruang kosong dipakai sebagai pemisah struktur, tanpa dekorasi tempelan atau tumpukan efek.
  2. **Homey:** latar kertas hangat (*unbleached paper*) dan tinta kopi sangrai, bukan putih klinis atau abu-abu dingin.
  3. **Open-minded:** tata letak inklusif yang merangkul warung tenda kaki lima hingga *roastery* modern dengan derajat kerapian yang setara.
  4. **Cheerful:** sentuhan aksen hangat kunyit madu dan terakota sambal yang segar tanpa terasa kekanak-kanakan atau silau.
  5. **Trustworthy:** kontras teks tingkat tinggi (WCAG AAA pada teks utama dan sekunder), pemisahan jelas antara fakta terverifikasi dan catatan sementara, tanpa rating palsu atau klaim hiperbolis.
  6. **Culinary & Appetizing:** palet diambil dari bahan kuliner Nusantara (kertas menu, kopi hitam, sambal terakota, daun kemangi, dan kunyit madu) yang membangkitkan selera makan secara alami.
- **Target pembaca:** lintas kalangan dan kelompok usia (mahasiswa, wisatawan keluarga, hingga pembaca lansia) yang membuka situs dari ponsel di jalan maupun dari layar laptop di rumah.

## 2. Design Read dan Tiga Dial

> Reading this as: personal culinary directory and editorial pocket guide for all-ages Bandung food seekers, in a warm minimalist print-menu visual language, dial `ENERGY 2 / RHYTHM 2 / MOTION 1`.

Dial: `ENERGY 2 / RHYTHM 2 / MOTION 1`

- **ENERGY 2 (Balanced):** sambutan hangat lewat tipografi judul serif lembut dan warna kertas kuliner, namun tetap tenang agar daftar tempat makan menjadi fokus utama.
- **RHYTHM 2 (Consistent with deliberate breaks):** daftar kategori dan listing memakai kisi (*grid*) yang konsisten serta mudah dipindai semua umur, diselingi variasi komposisi editorial (blok pengantar asimetris dan pita catatan kurasi) agar halaman tidak terasa seperti cetakan template seragam.
- **MOTION 1 (Calm, state feedback only):** hanya transisi umpan balik interaksi instan (`:hover`, `:focus-visible`, `:active`) tanpa animasi mengambang, tanpa *scroll-jacking*, dan patuh penuh pada `prefers-reduced-motion: reduce`.

## 3. Sistem Warna (Terverifikasi WCAG AA/AAA — Diperbarui `D-027` "Buku Saku Kuliner")

Palet menggunakan nuansa hangat **Kertas & Kuliner ("Buku Saku Kuliner Bandung")** sesuai `D-027`, mendukung **Mode Siang (Warm Paper)** dan **Mode Malam (Warm Dark / Roasted Espresso)** dengan penyimpanan preferensi lintas halaman tanpa *flash of wrong theme* (`R-21`, `R-34`). Seluruh pasangan teks, tombol, lencana, dan batas interaktif terverifikasi lulus WCAG AA/AAA.

### 3.1 Tema Terang (Default: Mode Siang — Warm Paper)

| Peran Token | Hex | Pasangan Latar/Teks | Rasio Kontras | Alasan Satu Baris (`R-31`) |
|---|---|---|---|---|
| `--bg-canvas` | `#F6F1E7` | Teks `#1E1B18` | **15.14:1** (AAA) | Warna kertas buku hangat dengan tekstur *paper grain* SVG super tipis (2-3% opacity). |
| `--bg-surface` | `#EFE7D6` | Teks `#1E1B18` | **13.97:1** (AAA) | Permukaan header, panel filter, dan blok status yang lembut tanpa kesan flat. |
| `--bg-card` | `#FFFDF8` | Teks `#1E1B18` | **16.71:1** (AAA) | Kartu indeks buku saku yang cerah dengan *hard offset shadow* (`2px 2px 0`). |
| `--ink-primary` | `#1E1B18` | Di atas `#F6F1E7` | **15.14:1** (AAA) | Tinta charcoal-espresso hangat, tidak sekaku hitam murni. |
| `--ink-secondary` | `#5C544B` | Di atas `#F6F1E7` / `#EFE7D6` | **6.68:1** / **6.16:1** (AA+/AAA) | Metadata lokasi dan catatan tetap tajam bagi pembaca muda hingga lansia. |
| `--brand-terracotta` | `#B63D25` | Teks `#FFFDF8` / di atas `#F6F1E7` | **5.70:1** / **5.06:1** (AA) | Terakota/sambal hangat (disetel dari `#C84B31` agar teks tautan di atas kanvas & surface tetap lulus WCAG AA >= 4.5:1). |
| `--brand-terracotta-hover` | `#9A341F` | Teks `#FFFDF8` | **7.28:1** (AAA) | Mempertegas kondisi hover/aktif pada tombol utama dan chip aktif. |
| `--brand-kemangi` | `#2D5A43` | Di atas `#E4EFE8` | **7.18:1** (AAA) | Hijau pinus/daun untuk kategori, indeks tipografi, dan status terverifikasi. |
| `--accent-kunyit` | `#8F4B08` | Di atas `#FBF0DD` | **5.96:1** (AA) | Aksen kunyit hangat untuk penanda review panjang. |
| `--border-interactive` | `#7E7264` | Di atas `#EFE7D6` / `#FFFDF8` | **3.93:1** / **4.71:1** (>3:1 UI) | Batas kartu, input, dan chip melampaui standar kontras WCAG 1.4.11 (3:1). |
| `--border-subtle` | `#DDD3C2` | Pemisah dekoratif non-interaktif | N/A (dekoratif) | Garis putus-putus (`dashed`) dan *double hairline* editorial antar seksi. |

### 3.2 Tema Gelap (Mode Malam — Warm Dark / Roasted Espresso)

| Peran Token | Hex | Pasangan Latar/Teks | Rasio Kontras | Alasan Satu Baris (`R-31`) |
|---|---|---|---|---|
| `--bg-canvas` | `#161412` | Teks `#EFEAE0` | **15.46:1** (AAA) | Gelap hangat espresso yang tenang di mata untuk pembaca malam hari. |
| `--bg-surface` | `#1C1916` | Teks `#EFEAE0` | **14.53:1** (AAA) | Panel header dan filter terangkat halus di atas kanvas malam. |
| `--bg-card` | `#201D1A` | Teks `#EFEAE0` | **13.84:1** (AAA) | Bidang kartu buku saku malam dengan border hangat `#35302B`. |
| `--ink-primary` | `#EFEAE0` | Di atas `#161412` | **15.46:1** (AAA) | Putih kertas hangat (*off-white*) yang nyaman dibaca tanpa silau. |
| `--ink-secondary` | `#B5ACA0` | Di atas `#161412` / `#201D1A` | **8.27:1** / **7.40:1** (AAA) | Metadata dan alamat tetap mudah dibaca di layar redup. |
| `--brand-terracotta` | `#E06B52` | Teks `#161412` / di atas `#161412` | **5.99:1** / **5.99:1** (AA) | Terakota hangat menyala lembut untuk tombol utama dan tautan di mode malam. |
| `--brand-kemangi` | `#7FB095` | Di atas `#1E3328` | **6.12:1** (AA) | Hijau sage/daun terang untuk indeks, kategori, dan status lokasi. |
| `--accent-kunyit` | `#E5AE58` | Di atas `#362916` | **7.73:1** (AAA) | Aksen kunyit lembut untuk sorotan review panjang dan fokus keyboard. |
| `--border-interactive` | `#8F8478` | Di atas `#1C1916` / `#201D1A` | **4.65:1** / **4.43:1** (>3:1 UI) | Menjamin batas tombol, kartu, dan input tetap tegas di mode malam. |

## 4. Tipografi dan Keterbacaan Lintas Usia (`R-06`, `R-31`)

Menggunakan paket font lokal *open-source* (OFL) melalui Fontsource agar situs **100% bebas permintaan jaringan pihak ketiga** (cepat di sinyal seluler dan tanpa biaya):

1. **Judul & Tajuk Editorial: `Fraunces Variable`** (fallback: `Georgia, 'Times New Roman', serif`)
   - *Alasan:* serif humanis berlekuk hangat seperti buku menu kedai klasik Bandung, memberi karakter kuliner yang akrab dan mudah dikenali walau nama situs diganti (`R-20`).
2. **Teks Isi, Navigasi, & Data Lokasi: `Plus Jakarta Sans Variable`** (fallback: `'Segoe UI', system-ui, -apple-system, sans-serif`)
   - *Alasan:* dirancang dengan bukaan huruf lebar (*open counters*) dan pembeda karakter yang jelas untuk Bahasa Indonesia, sehingga nama jalan dan catatan lokasi mudah dibaca oleh pengguna muda maupun orang tua.
3. **Skala Ukuran Responsif (`clamp()`):**
   - Teks isi dasar minimal `1rem` (16px) di ponsel hingga `1.0625rem` (17px) di desktop dengan `line-height: 1.65`, mendukung perbesaran teks hingga 200% tanpa terpotong (`antislop-human`).
   - Panjang baris baca dibatasi maksimal `65ch` agar mata tidak lelah mengikuti kalimat panjang.

## 5. Motif Identitas, Tata Letak Mobile, dan Komponen (`R-03`, `R-05`, `R-11`, `R-12`)

- **Motif Identitas ("Garis Buku Menu"):** pembatas bagian menggunakan garis ganda editorial tipis (garis utama `2px` dipadu garis halus `1px` berjarak `3px`) serta penomoran indeks tabular (`01`, `02`, dst.) pada daftar kategori, menggantikan ikon generik atau emoji dekoratif (`R-04`).
- **Radius Sudut Bertingkat (`R-11`):**
  - Kartu & panel: `10px` (ramah dan tidak kaku, namun tetap terasa seperti kartu catatan).
  - Tombol & kolom input: `8px` (jelas dibedakan dari kartu dan tidak membuat semua elemen berbentuk kapsul/pil).
  - Tag keterangan kecil: `4px` (tegas sebagai label informasi, bukan tombol).
- **Bayangan Hemat (`R-12`):** kartu duduk rata di atas kanvas dengan batas tegas `1px`; bayangan lembut hanya muncul pada kondisi interaktif atau elemen melayang agar hierarki tetap bersih.
- **Reflow Tiga Tahap (`antislop-layoutmobile`):**
  1. **Ponsel sempit (`< 640px`):** satu kolom penuh, ukuran sasaran sentuh minimal `44 x 44 px` dengan jarak antar-kontrol minimal `8px` hingga `12px`, navigasi ringkas tanpa menu hamburger tersembunyi tanpa label.
  2. **Tablet & ponsel lebar (`640px` s.d. `1023px`):** kisi 2 kolom proporsional agar kartu tidak melar berlebihan seperti satu kolom yang ditarik lebar.
  3. **Desktop (`>= 1024px`):** kontainer terpusat maksimal `72rem` (1152px) dengan kisi 3 kolom untuk daftar kategori/listing serta komposisi pengantar 2 kolom asimetris.
- **Kartu Tanpa Foto:** dirancang utuh sejak awal mengandalkan hierarki nama tempat, label kategori, dan petunjuk jalan, tanpa kotak gambar kosong atau ilustrasi tempelan (`R-22`, `R-38`).

## 6. Suara dan Gaya Bahasa (Voice Calibration dari `Review panjang.txt`)

Acuan utama gaya tulisan situs berasal dari sampel asli pemilik proyek di `Review panjang.txt` dan `KULINERIKUY.txt`, disaring dengan `antislop-copywriting`:

- **Sudut pandang orang pertama yang akrab:** gunakan sapaan percakapan sehari-hari (`gue` dan `lu`, kata sambung natural seperti `udah`, `ga`, `kalo`, `sampe`, `cobain`, `patokan`, `nyempil`, `tendaan`) layaknya memberi rekomendasi langsung ke teman yang mau main ke Bandung.
- **Jujur apa adanya, tanpa bahasa brosur:** hindari istilah kaku atau birokratis (seperti *boga bahari*, *kudapan*, *pemilik proyek*, *dalam antrean teks*, *naik tayang*, *sajian internasional*) maupun pujian berlebihan. Kalau data lokasi belum lengkap atau review panjang baru ada lima, sebutkan secara terus terang.
- **Tetap ramah dan jelas untuk semua umur:** kalimat percakapan tetap harus rapi tanda bacanya, mudah ditangkap maksudnya oleh pembaca muda maupun orang tua, serta tidak memakai singkatan yang membingungkan pada tombol navigasi dan label utama.
- **Variasi panjang kalimat & catatan kurung seperlunya:** kombinasikan kalimat pendek yang langsung ke poin dengan kalimat penjelas praktis, tanpa karakter em dash (`R-02`) dan tanpa pola klise AI (*"bukan sekadar X, melainkan Y"*).

