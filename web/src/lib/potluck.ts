// Build-time loader: reads challenges/, submissions/ and social/ from the repo root.
import { existsSync, readdirSync, readFileSync, statSync } from 'node:fs';
import { join, resolve } from 'node:path';
import { marked } from 'marked';

export const ROOT = resolve(process.env.POTLUCK_ROOT ?? join(process.cwd(), '..'));
export const REPO = 'nitya/model-potluck';
export const GITHUB = `https://github.com/${REPO}`;
export const HASHTAG = '#ModelPotluck';
// Media synced by scripts/sync-assets.mjs before dev/build.
const MEDIA_DIR = join(process.cwd(), 'public', 'media');

const read = (p: string) => readFileSync(p, 'utf8');
const json = (p: string) => JSON.parse(read(p));
const dirs = (p: string) =>
  existsSync(p) ? readdirSync(p).filter((d) => statSync(join(p, d)).isDirectory()).sort() : [];

export type Learn = { what: string; how: string; when: string };
export type SubFile = { key: string; name: string; kind: 'image' | 'video' | 'audio' | 'markdown' | 'json' | 'code' | 'html' | 'other'; url: string; html?: string; text?: string };
export type Submission = {
  id: string;
  folder: string;
  submitter: string;
  created: string;
  models: string[];
  score?: number;
  passed?: boolean;
  verdict?: string;
  judge: Record<string, number>;
  checks: Record<string, number>;
  reasons: Record<string, string>;
  prompt?: string;
  files: SubFile[];
  seconds?: number;
};
export type Post = { id: string; title: string; headline: string[]; eyebrow?: string; video?: string; vertical?: string; caption?: string };
export type Season = {
  id: string;
  number: number;
  title: string;
  emoji: string;
  theme: string;
  tagline: string;
  start?: string;
  end?: string;
  challenges: string[];
  bonus: string[];
};
export type Challenge = {
  id: string;
  day: number;
  label: string;
  bonus: boolean;
  season?: Season;
  slug: string;
  title: string;
  emoji: string;
  tagline: string;
  model: string;
  recipe: string;
  brief: string;
  learn: Learn;
  criteria: string[];
  rulesHtml: string;
  medium: 'image' | 'video' | 'speech' | 'text' | 'code';
  submissions: Submission[];
  best?: Submission;
  post?: Post;
  preview?: string;
  hero?: string;
  cover: { src: string; alt: string; kind: 'solution' | 'social' | 'banner' };
};

const mdInline = (s: string) => marked.parseInline(s) as string;
const fixLinks = (html: string) =>
  html.replace(/href="(?:\.\.\/)+([^"]+)"/g, (_, rel) => `href="${GITHUB}/blob/main/${rel}"`);
export const md = (s: string) => fixLinks(marked.parse(s) as string);

function section(src: string, heading: RegExp): string {
  const parts = src.split(/^## /m);
  const hit = parts.find((p) => heading.test(p.split('\n')[0]));
  return hit ? hit.split('\n').slice(1).join('\n').trim() : '';
}

function tableValue(src: string, label: string): string {
  const row = src.split('\n').find((l) => l.includes(`**${label}**`));
  return row ? row.split('|').filter(Boolean).pop()!.trim() : '';
}

const kindOf = (name: string): SubFile['kind'] => {
  if (/\.(png|jpe?g|webp|gif)$/i.test(name)) return 'image';
  if (/\.(mp4|webm)$/i.test(name)) return 'video';
  if (/\.(wav|mp3)$/i.test(name)) return 'audio';
  if (/\.md$/i.test(name)) return 'markdown';
  if (/\.json$/i.test(name)) return 'json';
  if (/\.html$/i.test(name)) return 'html';
  if (/\.(py|js|ts)$/i.test(name)) return 'code';
  return 'other';
};

function loadSubmission(cid: string, folder: string, mediaBase: string): Submission | undefined {
  const dir = join(ROOT, 'submissions', cid, folder);
  const metaPath = join(dir, 'meta.json');
  if (!existsSync(metaPath)) return undefined;
  const m = json(metaPath);
  const ev = m.evaluation ?? {};
  const files: SubFile[] = Object.entries<string>(m.files ?? {}).map(([key, name]) => {
    const kind = kindOf(name);
    const f: SubFile = { key, name, kind, url: `${mediaBase}submissions/${cid}/${folder}/${name}` };
    const p = join(dir, name);
    if (existsSync(p) && kind === 'markdown') f.html = md(read(p));
    if (existsSync(p) && (kind === 'json' || kind === 'code')) {
      const t = read(p);
      f.text = kind === 'json' ? JSON.stringify(JSON.parse(t), null, 2) : t;
      if (f.text.length > 6000) f.text = f.text.slice(0, 6000) + '\n…';
    }
    if (kind === 'html') f.url = `${GITHUB}/blob/main/submissions/${cid}/${folder}/${name}`;
    return f;
  });
  const seconds = (m.usage ?? []).reduce((a: number, u: { seconds?: number }) => a + (u.seconds ?? 0), 0) || m.seconds;
  return {
    id: m.submission_id ?? folder,
    folder,
    submitter: m.submitter ?? 'anonymous',
    created: m.created_utc ?? '',
    models: m.models ?? (m.model ? [m.model] : []),
    score: ev.score,
    passed: ev.passed,
    verdict: ev.verdict,
    judge: ev.judge ?? {},
    checks: ev.checks ?? {},
    reasons: ev.reasons ?? {},
    prompt: m.prompt,
    files,
    seconds: typeof seconds === 'number' ? Math.round(seconds * 10) / 10 : undefined,
  };
}

const MEDIUM: [RegExp, Challenge['medium']][] = [
  [/LTX|video|Sora|Veo/i, 'video'],
  [/Transcribe|Realtime|Voice|speech/i, 'speech'],
  [/Image|FLUX|MAI-Image/i, 'image'],
  [/Code/i, 'code'],
];

export function loadSeasons(): { current?: Season; seasons: Season[] } {
  const file = join(ROOT, 'challenges', 'seasons.json');
  if (!existsSync(file)) return { seasons: [] };
  const data = json(file);
  const seasons: Season[] = (data.seasons ?? []).map((s: Season) => ({ ...s, challenges: s.challenges ?? [], bonus: s.bonus ?? [] }));
  return { current: seasons.find((s) => s.id === data.current) ?? seasons.at(-1), seasons };
}

export function loadChallenges(mediaBase: string): Challenge[] {
  const { seasons } = loadSeasons();
  const posts = existsSync(join(ROOT, 'social', 'posts'))
    ? readdirSync(join(ROOT, 'social', 'posts')).filter((f) => f.endsWith('.json'))
    : [];
  const socialOut = join(ROOT, 'social', 'output');
  const captions = join(ROOT, 'social', 'captions');
  const previews = existsSync(join(ROOT, 'social', 'preview')) ? readdirSync(join(ROOT, 'social', 'preview')) : [];

  return dirs(join(ROOT, 'challenges'))
    .filter((d) => existsSync(join(ROOT, 'challenges', d, 'challenge.md')))
    .map((id) => {
      const src = read(join(ROOT, 'challenges', id, 'challenge.md'));
      const titleLine = src.match(/^# (.+)$/m)?.[1] ?? id;
      const emoji = titleLine.match(/(\p{Extended_Pictographic}[\uFE0F\u200D\p{Extended_Pictographic}]*)\s*$/u)?.[1] ?? '🍲';
      const title = titleLine.replace(emoji, '').replace(/^(Day \d+|Bonus):\s*/, '').trim();
      const tagline = (src.match(/^> (.+)$/m)?.[1] ?? '').replace(/^\S+\s+/, '').replace(/^\*|\*$/g, '');
      const learnSrc = section(src, /learn/i);
      const pick = (k: string) => mdInline(learnSrc.match(new RegExp(`\\*\\*${k}:\\*\\*\\s*(.+)`))?.[1] ?? '');
      const model = tableValue(src, 'Guest model');
      const day = Number(id.match(/^[a-z]+-(\d+)/)?.[1] ?? 0);
      const slug = id.replace(/^[a-z]+-\d+-/, '');
      const season = seasons.find((s) => s.challenges.includes(id) || s.bonus.includes(id));
      const bonus = !!season?.bonus.includes(id);

      const subs = dirs(join(ROOT, 'submissions', id))
        .map((f) => loadSubmission(id, f, mediaBase))
        .filter((s): s is Submission => !!s)
        .sort((a, b) => (b.score ?? -1) - (a.score ?? -1));

      const postFile = posts.find((p) => p.replace(/\.json$/, '') === `${String(day).padStart(2, '0')}-${slug}`);
      let post: Post | undefined;
      if (postFile) {
        const p = json(join(ROOT, 'social', 'posts', postFile));
        const base = postFile.replace(/\.json$/, '');
        const cap = join(captions, `${base}.md`);
        post = {
          id: base,
          title: p.title,
          headline: p.headline ?? [],
          eyebrow: p.eyebrow,
          video: existsSync(join(socialOut, `${base}.mp4`)) ? `${mediaBase}social/${base}.mp4` : undefined,
          vertical: existsSync(join(socialOut, `${base}-vertical.mp4`)) ? `${mediaBase}social/${base}-vertical.mp4` : undefined,
          caption: existsSync(cap) ? read(cap) : undefined,
        };
      }
      const preview = previews.find((f) => f === `${id}.html`);
      const best = subs[0];
      const hero = subs.flatMap((s) => s.files).find((f) => f.kind === 'image')?.url;
      const poster = post?.video && existsSync(join(MEDIA_DIR, 'social', `${post.id}.mp4.jpg`)) ? `${post.video}.jpg` : undefined;
      const cover: Challenge['cover'] = hero
        ? { src: hero, alt: `Our solution for ${title}`, kind: 'solution' }
        : poster
          ? { src: poster, alt: `${title}: a frame from the social post`, kind: 'social' }
          : { src: `${mediaBase}banner.png`, alt: '#ModelPotluck banner: a festive table of dishes from many cultures', kind: 'banner' };

      return {
        id,
        day,
        label: bonus ? 'Bonus' : `Day ${day}`,
        bonus,
        season,
        slug,
        title,
        emoji,
        tagline,
        model,
        recipe: `${GITHUB}/blob/main/recipes/${id}/${id}.ipynb`,
        brief: md(section(src, /challenge/i)),
        learn: { what: pick('WHAT'), how: pick('HOW'), when: pick('WHEN') },
        criteria: [...section(src, /judge/i).matchAll(/^- `([^`]+)`/gm)].map((m) => m[1]),
        rulesHtml: md(section(src, /house rules/i)),
        medium: MEDIUM.find(([re]) => re.test(model))?.[1] ?? 'text',
        submissions: subs,
        best,
        post,
        preview: preview ? `${mediaBase}social/preview/${preview}` : undefined,
        hero,
        cover,
      } satisfies Challenge;
    })
    .sort((a, b) => a.day - b.day);
}

export const issueUrl = (template: 'bring-a-dish' | 'try-this', cid?: string) =>
  `${GITHUB}/issues/new?template=${template}.yml${cid ? `&title=${encodeURIComponent(`[${cid}] `)}` : ''}`;

export const pretty = (k: string) => k.replace(/_/g, ' ');
