// Copies repo media (submissions, rendered social posts, brand, preview pages) into
// web/public/media so Astro can serve them. Source of truth stays in the repo root.
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const web = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const root = resolve(web, '..');
const media = join(web, 'public', 'media');
const MEDIA = /\.(png|jpe?g|webp|gif|mp4|webm|wav|mp3|html)$/i;

rmSync(media, { recursive: true, force: true });
mkdirSync(media, { recursive: true });

const copy = (from, to, filter = () => true) => {
  if (!existsSync(from)) return 0;
  let n = 0;
  cpSync(from, to, {
    recursive: true,
    filter: (src) => statSync(src).isDirectory() || (filter(src) && ++n > 0),
  });
  return n;
};

const counts = {
  submissions: copy(join(root, 'submissions'), join(media, 'submissions'), (f) => MEDIA.test(f)),
  social: copy(join(root, 'social', 'output'), join(media, 'social'), (f) => /\.(mp4|png|jpe?g|webp)$/i.test(f)),
  brand: copy(join(root, 'brand', 'banner.png'), join(media, 'banner.png')),
  preview: copy(join(root, 'social', 'preview'), join(media, 'social', 'preview'), (f) => f.endsWith('.html')),
};

// Preview pages reference ../../recipes/<day>/output/<file>; copy only those files.
const previewDir = join(root, 'social', 'preview');
if (existsSync(previewDir)) {
  for (const page of readdirSync(previewDir).filter((f) => f.endsWith('.html'))) {
    const html = readFileSync(join(previewDir, page), 'utf8');
    for (const [, rel] of html.matchAll(/(?:src|href)="\.\.\/\.\.\/(recipes\/[^"]+)"/g)) {
      const from = join(root, rel);
      if (existsSync(from)) {
        mkdirSync(dirname(join(media, rel)), { recursive: true });
        cpSync(from, join(media, rel));
        counts.preview++;
      }
    }
  }
}
// Poster frames (<video>.mp4.jpg) so videos show a thumbnail before playback. Needs ffmpeg; skipped if absent.
const hasFfmpeg = spawnSync('ffmpeg', ['-version']).status === 0;
const walk = (d) => readdirSync(d, { withFileTypes: true }).flatMap((e) => (e.isDirectory() ? walk(join(d, e.name)) : [join(d, e.name)]));
counts.posters = 0;
if (hasFfmpeg) {
  for (const mp4 of walk(media).filter((f) => f.endsWith('.mp4'))) {
    const at = mp4.includes(`${join(media, 'social')}`) ? '16' : '1';
    const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-ss', at, '-i', mp4, '-frames:v', '1', '-vf', 'scale=960:-2', '-q:v', '4', `${mp4}.jpg`]);
    if (r.status === 0) counts.posters++;
  }
} else console.warn('ffmpeg not found: skipping video posters');
console.log('synced media →', Object.entries(counts).map(([k, v]) => `${k}:${v}`).join(' '));
