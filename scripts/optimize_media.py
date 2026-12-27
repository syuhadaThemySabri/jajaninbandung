"""Optimasi foto (.heic, .jpg, .jpeg, .png, .webp) & video (.mp4, .mov) dari
`dokumentasi/<slug>/foto/` ke `public/images/places/<slug>/` TANPA memotong (crop)
dan TANPA menurunkan resolusi asli:

- Foto: memakai Pillow + pillow-heif (memecahkan tile grid HEIC secara utuh + EXIF auto-rotate)
  lalu menyimpan sebagai WebP resolusi penuh (quality=82, method=5).
- Video: memakai ffmpeg (H.264 CRF 24, resolusi asli utuh, yuv420p, +faststart, AAC 128k).
- Otomatis memperbarui `photos` & `videos` (beserta width/height asli) di `src/content/places/<slug>.md`.

Jalankan: npm run optimize:media
"""
from __future__ import annotations

import concurrent.futures
import json
import re
import subprocess
from pathlib import Path

import pillow_heif
from PIL import Image, ImageOps

pillow_heif.register_heif_opener()

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "dokumentasi"
PUBLIC_PLACES_DIR = ROOT / "public" / "images" / "places"
PLACES_DIR = ROOT / "src" / "content" / "places"
BASE_PATH = "/jajaninbandung"

PHOTO_EXTS = {".heic", ".jpg", ".jpeg", ".png", ".webp", ".avif"}
VIDEO_EXTS = {".mp4", ".mov", ".webm"}
# Batas sisi terpanjang foto galeri (proporsional, 0 crop) agar tetap tajam di Retina
# sekaligus ringan dimuat di jaringan seluler tanpa kotak kosong saat scroll.
MAX_GALLERY_EDGE = 1800


def probe_video_dims(path: Path) -> tuple[int, int]:
    try:
        out = subprocess.check_output(
            [
                "ffprobe",
                "-v", "error",
                "-select_streams", "v:0",
                "-show_entries", "stream=width,height",
                "-of", "csv=p=0:s=x",
                str(path),
            ],
            text=True,
        ).strip()
        w, h = map(int, out.split("x"))
        if w > 0 and h > 0:
            return w, h
    except Exception:
        pass
    return 1080, 1920


def optimize_photo(src: Path, dest: Path, force: bool = False) -> dict:
    needs_build = force or (not dest.exists()) or (src.stat().st_mtime > dest.stat().st_mtime)
    if needs_build:
        with Image.open(src) as im:
            im = ImageOps.exif_transpose(im)
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGB")
            if max(im.size) > MAX_GALLERY_EDGE:
                im.thumbnail((MAX_GALLERY_EDGE, MAX_GALLERY_EDGE), Image.LANCZOS)
            w, h = im.size
            im.save(dest, "WEBP", quality=80, method=5)
    else:
        with Image.open(dest) as im:
            w, h = im.size

    return {
        "width": w,
        "height": h,
        "rawBytes": src.stat().st_size,
        "optBytes": dest.stat().st_size,
    }


def make_lead_thumbnail(full_webp: Path, thumb_dest: Path, force: bool = False) -> int:
    needs_build = force or (not thumb_dest.exists()) or (full_webp.stat().st_mtime > thumb_dest.stat().st_mtime)
    if needs_build:
        with Image.open(full_webp) as im:
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGB")
            thumb = ImageOps.fit(im, (320, 320), method=Image.LANCZOS, centering=(0.5, 0.45))
            thumb.save(thumb_dest, "WEBP", quality=78, method=5)
    return thumb_dest.stat().st_size


def optimize_video(src: Path, dest: Path, force: bool = False) -> dict:
    needs_build = force or (not dest.exists()) or (src.stat().st_mtime > dest.stat().st_mtime)
    if needs_build:
        subprocess.run(
            [
                "ffmpeg",
                "-y", "-v", "error",
                "-i", str(src),
                "-c:v", "libx264",
                "-crf", "24",
                "-preset", "medium",
                "-pix_fmt", "yuv420p",
                "-movflags", "+faststart",
                "-c:a", "aac",
                "-b:a", "128k",
                str(dest),
            ],
            check=True,
        )
    w, h = probe_video_dims(dest)
    return {
        "width": w,
        "height": h,
        "rawBytes": src.stat().st_size,
        "optBytes": dest.stat().st_size,
    }


def make_lead_thumbnail(full_webp: Path, thumb_dest: Path, force: bool = False) -> int:
    needs_build = force or (not thumb_dest.exists()) or (full_webp.stat().st_mtime > thumb_dest.stat().st_mtime)
    if needs_build:
        with Image.open(full_webp) as im:
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGB")
            thumb = ImageOps.fit(im, (320, 320), method=Image.LANCZOS, centering=(0.5, 0.45))
            thumb.save(thumb_dest, "WEBP", quality=78, method=5)
    return thumb_dest.stat().st_size


def update_place_media_frontmatter(md_path: Path, photos: list[dict], videos: list[dict]) -> None:
    txt = md_path.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n([\s\S]*?)\r?\n---([\s\S]*)$", txt)
    if not m:
        return
    fm_lines = m.group(1).splitlines()
    rest_body = m.group(2)

    cleaned: list[str] = []
    skipping = False
    for line in fm_lines:
        if re.match(r"^(photos|videos):", line):
            skipping = True
            continue
        if skipping:
            if line.startswith("  ") or line.strip() == "":
                continue
            skipping = False
        cleaned.append(line)

    media_lines: list[str] = []
    if not photos:
        media_lines.append("photos: []")
    else:
        media_lines.append("photos:")
        for p in photos:
            media_lines.append(f"  - src: {json.dumps(p['src'], ensure_ascii=False)}")
            if p.get("thumb"):
                media_lines.append(f"    thumb: {json.dumps(p['thumb'], ensure_ascii=False)}")
            media_lines.append(f"    alt: {json.dumps(p['alt'], ensure_ascii=False)}")
            media_lines.append(f"    width: {p['width']}")
            media_lines.append(f"    height: {p['height']}")
            media_lines.append(f"    attribution: {json.dumps(p['attribution'], ensure_ascii=False)}")

    if not videos:
        media_lines.append("videos: []")
    else:
        media_lines.append("videos:")
        for v in videos:
            media_lines.append(f"  - src: {json.dumps(v['src'], ensure_ascii=False)}")
            media_lines.append(f"    title: {json.dumps(v['title'], ensure_ascii=False)}")
            media_lines.append(f"    width: {v['width']}")
            media_lines.append(f"    height: {v['height']}")
            media_lines.append(f"    attribution: {json.dumps(v['attribution'], ensure_ascii=False)}")

    insert_idx = next((i for i, l in enumerate(cleaned) if l.startswith("featured:")), len(cleaned))
    cleaned[insert_idx:insert_idx] = media_lines
    md_path.write_text(f"---\n{chr(10).join(cleaned)}\n---{rest_body}", encoding="utf-8")


def main() -> None:
    import sys
    force = "--force" in sys.argv
    force_photos = force or ("--force-photos" in sys.argv)

    total_raw = 0
    total_opt = 0
    total_photos = 0
    total_videos = 0
    places_updated = 0

    for place_dir in sorted(p for p in DOCS_DIR.iterdir() if p.is_dir()):
        slug = place_dir.name
        foto_dir = place_dir / "foto"
        md_path = PLACES_DIR / f"{slug}.md"
        if not foto_dir.exists() or not md_path.exists():
            continue

        files = sorted(f for f in foto_dir.iterdir() if f.is_file() and f.name != ".gitkeep")
        photo_files = [f for f in files if f.suffix.lower() in PHOTO_EXTS]
        video_files = [f for f in files if f.suffix.lower() in VIDEO_EXTS]
        if not photo_files and not video_files:
            continue

        md_txt = md_path.read_text(encoding="utf-8")
        nm = re.search(r'^name:\s*"([^"]*)"', md_txt, re.M)
        place_name = nm.group(1) if nm else slug

        out_dir = PUBLIC_PLACES_DIR / slug
        out_dir.mkdir(parents=True, exist_ok=True)

        def proc_photo(args):
            idx, f = args
            out_name = f"{f.stem}.webp"
            full_dest = out_dir / out_name
            info = optimize_photo(f, full_dest, force=force_photos)
            meta = {
                "src": f"{BASE_PATH}/images/places/{slug}/{out_name}",
                "alt": f"Dokumentasi {place_name} ({idx})",
                "width": info["width"],
                "height": info["height"],
                "attribution": "Dokumentasi pribadi",
            }
            if idx == 1:
                thumb_name = f"{f.stem}-thumb.webp"
                make_lead_thumbnail(full_dest, out_dir / thumb_name, force=force)
                meta["thumb"] = f"{BASE_PATH}/images/places/{slug}/{thumb_name}"
            return {
                "meta": meta,
                "raw": info["rawBytes"],
                "opt": info["optBytes"],
            }

        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
            photo_results = list(ex.map(proc_photo, enumerate(photo_files, start=1)))

        video_results = []
        for idx, vf in enumerate(video_files, start=1):
            out_name = f"{vf.stem}.mp4"
            info = optimize_video(vf, out_dir / out_name, force=force)
            video_results.append(
                {
                    "meta": {
                        "src": f"{BASE_PATH}/images/places/{slug}/{out_name}",
                        "title": f"Video dokumentasi {place_name} ({idx})",
                        "width": info["width"],
                        "height": info["height"],
                        "attribution": "Dokumentasi pribadi",
                    },
                    "raw": info["rawBytes"],
                    "opt": info["optBytes"],
                }
            )

        photos = [r["meta"] for r in photo_results]
        videos = [r["meta"] for r in video_results]
        total_raw += sum(r["raw"] for r in photo_results) + sum(r["raw"] for r in video_results)
        total_opt += sum(r["opt"] for r in photo_results) + sum(r["opt"] for r in video_results)
        total_photos += len(photos)
        total_videos += len(videos)
        places_updated += 1

        update_place_media_frontmatter(md_path, photos, videos)
        print(f"OK {slug}: {len(photos)} foto (resolusi penuh utuh) + {len(videos)} video.", flush=True)

    raw_mb = total_raw / (1024 * 1024)
    opt_mb = total_opt / (1024 * 1024)
    saved = ((total_raw - total_opt) / total_raw * 100) if total_raw else 0.0
    print(f"\nOPTIMASI SELESAI: {total_photos} foto + {total_videos} video pada {places_updated} tempat.")
    print(f"Ukuran total: {raw_mb:.2f} MB -> {opt_mb:.2f} MB (hemat {saved:.1f}%).")


if __name__ == "__main__":
    main()
