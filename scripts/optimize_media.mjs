/**
 * Optimasi otomatis foto (.heic, .jpg, .jpeg, .png, .webp) & video (.mp4, .mov)
 * dari `dokumentasi/<slug>/foto/` ke `public/images/places/<slug>/` memakai ffmpeg,
 * lalu otomatis mendaftarkan `photos` & `videos` ke `src/content/places/<slug>.md`.
 *
 * - Foto -> WebP max 1600px, quality 84 (tajam di HP & desktop, ukuran ~95% lebih kecil)
 * - Video -> H.264 MP4 max 1280px, CRF 24, +faststart, AAC 96k (halus & cepat streaming)
 * - File mentah di `dokumentasi/<slug>/foto/` tetap utuh (tidak dihapus/ditimpa).
 *
 * Jalankan: npm run optimize:media
 */
import { execFile } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { promisify } from 'node:util';

const execFileAsync = promisify(execFile);

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, '..');
const DOCS_DIR = path.join(ROOT, 'dokumentasi');
const PUBLIC_PLACES_DIR = path.join(ROOT, 'public', 'images', 'places');
const PLACES_DIR = path.join(ROOT, 'src', 'content', 'places');
const BASE_PATH = '/jajaninbandung';

const PHOTO_EXTS = new Set(['.heic', '.jpg', '.jpeg', '.png', '.webp', '.avif']);
const VIDEO_EXTS = new Set(['.mp4', '.mov', '.webm']);

async function probeDimensions(filePath) {
  try {
    const { stdout } = await execFileAsync('ffprobe', [
      '-v', 'error',
      '-select_streams', 'v:0',
      '-show_entries', 'stream=width,height',
      '-of', 'csv=p=0:s=x',
      filePath,
    ]);
    const [w, h] = stdout.trim().split('x').map(Number);
    if (w > 0 && h > 0) return { width: w, height: h };
  } catch {
    // fallback below
  }
  return { width: 1200, height: 900 };
}

async function optimizePhoto(src, dest) {
  const needsBuild =
    !fs.existsSync(dest) || fs.statSync(src).mtimeMs > fs.statSync(dest).mtimeMs;
  if (needsBuild) {
    await execFileAsync('ffmpeg', [
      '-y', '-v', 'error',
      '-i', src,
      '-vf', "scale='min(1600,iw)':'min(1600,ih)':force_original_aspect_ratio=decrease",
      '-c:v', 'libwebp',
      '-quality', '84',
      '-compression_level', '6',
      dest,
    ]);
  }
  const dims = await probeDimensions(dest);
  return { ...dims, rawBytes: fs.statSync(src).size, optBytes: fs.statSync(dest).size };
}

async function optimizeVideo(src, dest) {
  const needsBuild =
    !fs.existsSync(dest) || fs.statSync(src).mtimeMs > fs.statSync(dest).mtimeMs;
  if (needsBuild) {
    await execFileAsync('ffmpeg', [
      '-y', '-v', 'error',
      '-i', src,
      '-vf', "scale='if(gt(iw,ih),min(1280,iw),-2)':'if(gt(iw,ih),-2,min(1280,ih))'",
      '-c:v', 'libx264',
      '-crf', '24',
      '-preset', 'medium',
      '-pix_fmt', 'yuv420p',
      '-movflags', '+faststart',
      '-c:a', 'aac',
      '-b:a', '96k',
      dest,
    ]);
  }
  const dims = await probeDimensions(dest);
  return { ...dims, rawBytes: fs.statSync(src).size, optBytes: fs.statSync(dest).size };
}

function updatePlaceMediaFrontmatter(mdPath, photos, videos) {
  let txt = fs.readFileSync(mdPath, 'utf-8');
  const m = txt.match(/^---\r?\n([\s\S]*?)\r?\n---([\s\S]*)$/);
  if (!m) return;
  const fmLines = m[1].split(/\r?\n/);
  const restBody = m[2];

  // Strip existing photos and videos blocks
  const cleaned = [];
  let skipping = false;
  for (const line of fmLines) {
    if (/^(photos|videos):/.test(line)) {
      skipping = true;
      continue;
    }
    if (skipping) {
      if (line.startsWith('  ') || line.trim() === '') continue;
      skipping = false;
    }
    cleaned.push(line);
  }

  // Build new YAML blocks for photos and videos
  const mediaLines = [];
  if (photos.length === 0) {
    mediaLines.push('photos: []');
  } else {
    mediaLines.push('photos:');
    for (const p of photos) {
      mediaLines.push(`  - src: ${JSON.stringify(p.src)}`);
      mediaLines.push(`    alt: ${JSON.stringify(p.alt)}`);
      mediaLines.push(`    width: ${p.width}`);
      mediaLines.push(`    height: ${p.height}`);
      mediaLines.push(`    attribution: ${JSON.stringify(p.attribution)}`);
    }
  }

  if (videos.length === 0) {
    mediaLines.push('videos: []');
  } else {
    mediaLines.push('videos:');
    for (const v of videos) {
      mediaLines.push(`  - src: ${JSON.stringify(v.src)}`);
      mediaLines.push(`    title: ${JSON.stringify(v.title)}`);
      mediaLines.push(`    width: ${v.width}`);
      mediaLines.push(`    height: ${v.height}`);
      mediaLines.push(`    attribution: ${JSON.stringify(v.attribution)}`);
    }
  }

  // Insert right before `featured:` (or at end of frontmatter)
  const insertIdx = cleaned.findIndex((l) => l.startsWith('featured:'));
  if (insertIdx >= 0) {
    cleaned.splice(insertIdx, 0, ...mediaLines);
  } else {
    cleaned.push(...mediaLines);
  }

  const out = `---\n${cleaned.join('\n')}\n---${restBody}`;
  fs.writeFileSync(mdPath, out, 'utf-8');
}

async function runPool(tasks, concurrency = 4) {
  const results = [];
  let idx = 0;
  async function worker() {
    while (idx < tasks.length) {
      const myIdx = idx++;
      results[myIdx] = await tasks[myIdx]();
    }
  }
  await Promise.all(Array.from({ length: Math.min(concurrency, tasks.length) }, worker));
  return results;
}

async function main() {
  // Bersihkan file non-webp/non-mp4 sisa salinan mentah bila ada
  if (fs.existsSync(PUBLIC_PLACES_DIR)) {
    for (const dir of fs.readdirSync(PUBLIC_PLACES_DIR)) {
      const sub = path.join(PUBLIC_PLACES_DIR, dir);
      if (!fs.statSync(sub).isDirectory()) continue;
      for (const f of fs.readdirSync(sub)) {
        const ext = path.extname(f).toLowerCase();
        if (ext !== '.webp' && ext !== '.mp4') {
          fs.unlinkSync(path.join(sub, f));
        }
      }
    }
  }

  const placeDirs = fs
    .readdirSync(DOCS_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory())
    .map((d) => d.name)
    .sort();

  let totalRawBytes = 0;
  let totalOptBytes = 0;
  let totalPhotos = 0;
  let totalVideos = 0;
  const updatedPlaces = [];

  for (const slug of placeDirs) {
    const fotoDir = path.join(DOCS_DIR, slug, 'foto');
    const mdPath = path.join(PLACES_DIR, `${slug}.md`);
    if (!fs.existsSync(fotoDir) || !fs.existsSync(mdPath)) continue;

    const files = fs
      .readdirSync(fotoDir, { withFileTypes: true })
      .filter((f) => f.isFile() && f.name !== '.gitkeep')
      .map((f) => f.name)
      .sort();

    const photoFiles = files.filter((f) => PHOTO_EXTS.has(path.extname(f).toLowerCase()));
    const videoFiles = files.filter((f) => VIDEO_EXTS.has(path.extname(f).toLowerCase()));
    if (photoFiles.length === 0 && videoFiles.length === 0) continue;

    const mdTxt = fs.readFileSync(mdPath, 'utf-8');
    const nameMatch = mdTxt.match(/^name:\s*"([^"]*)"/m);
    const placeName = nameMatch ? nameMatch[1] : slug;

    const outDir = path.join(PUBLIC_PLACES_DIR, slug);
    fs.mkdirSync(outDir, { recursive: true });

    const photoTasks = photoFiles.map((fname, idx) => async () => {
      const base = path.parse(fname).name;
      const outName = `${base}.webp`;
      const info = await optimizePhoto(path.join(fotoDir, fname), path.join(outDir, outName));
      totalRawBytes += info.rawBytes;
      totalOptBytes += info.optBytes;
      totalPhotos += 1;
      return {
        src: `${BASE_PATH}/images/places/${slug}/${outName}`,
        alt: `Dokumentasi ${placeName} (${idx + 1})`,
        width: info.width,
        height: info.height,
        attribution: 'Dokumentasi pribadi',
      };
    });

    const videoTasks = videoFiles.map((fname, idx) => async () => {
      const base = path.parse(fname).name;
      const outName = `${base}.mp4`;
      const info = await optimizeVideo(path.join(fotoDir, fname), path.join(outDir, outName));
      totalRawBytes += info.rawBytes;
      totalOptBytes += info.optBytes;
      totalVideos += 1;
      return {
        src: `${BASE_PATH}/images/places/${slug}/${outName}`,
        title: `Video dokumentasi ${placeName} (${idx + 1})`,
        width: info.width,
        height: info.height,
        attribution: 'Dokumentasi pribadi',
      };
    });

    const photos = await runPool(photoTasks, 4);
    const videos = await runPool(videoTasks, 2);

    updatePlaceMediaFrontmatter(mdPath, photos, videos);
    updatedPlaces.push(`${slug} (${photos.length} foto, ${videos.length} video)`);
    console.log(`OK ${slug}: ${photos.length} foto + ${videos.length} video teroptimasi.`);
  }

  const rawMB = (totalRawBytes / (1024 * 1024)).toFixed(2);
  const optMB = (totalOptBytes / (1024 * 1024)).toFixed(2);
  const savedPct = totalRawBytes > 0 ? (((totalRawBytes - totalOptBytes) / totalRawBytes) * 100).toFixed(1) : '0';
  console.log(
    `\nOPTIMASI SELESAI: ${totalPhotos} foto + ${totalVideos} video pada ${updatedPlaces.length} tempat.`
  );
  console.log(`Ukuran total: ${rawMB} MB -> ${optMB} MB (hemat ${savedPct}%).`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
