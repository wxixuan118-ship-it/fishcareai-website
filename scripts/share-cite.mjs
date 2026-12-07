/**
 * Injects the "Share this page / Cite this page" module into the static guide
 * pages, as a one-line strip directly under the H1.
 *
 * The module gives readers a one-click way to share the page and a ready-made
 * citation plus a copy-paste HTML link — the shape of thing that earns inbound
 * links rather than asking for them.
 *
 * Idempotent: the block is wrapped in <!--sharecite:start--> / <!--sharecite:end-->
 * markers and replaced wholesale on re-run, so this is safe to run after any
 * content edit.
 *
 * Tool pages are NOT handled here. tools/aquarium-planner/ builds its body from
 * an inline script that overwrites the container on load, so its copy of this
 * module lives in that page's own render function and is baked in by
 * scripts/prerender.mjs instead.
 *
 *   npm run share-cite
 */
import { readFile, writeFile, readdir } from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';

const START = '<!--sharecite:start-->';
const END = '<!--sharecite:end-->';
const SITE = 'https://www.fishcareai.com';
const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');

const h = (s) =>
  String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const unent = (s) =>
  String(s).replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>')
    .replace(/&quot;/g, '"').replace(/&#0?39;|&apos;/g, "'").replace(/&nbsp;/g, ' ');

/**
 * @param {string} title  plain-text page title (no entities)
 * @param {string} url    absolute canonical URL
 * @param {string} noun   "guide" | "tool" — used in the heading
 */
export function shareCiteHtml(title, url, noun = 'guide') {
  const t = h(title);
  const u = h(url);
  const eu = encodeURIComponent(url);
  const et = encodeURIComponent(title);
  const embed = h(`<a href="${url}">${title}</a>`);

  return `<section class="sharecite" aria-labelledby="sharecite-heading">
  <h2 id="sharecite-heading">Share this ${noun}</h2>
  <p class="sc-hint">Found this useful? Pass it on, or cite it in your own write-up.</p>
  <div class="sc-row">
    <a class="sc-btn btn" href="https://x.com/intent/post?url=${eu}&amp;text=${et}" target="_blank" rel="noopener nofollow">Share on X</a>
    <a class="sc-btn btn" href="https://www.facebook.com/sharer/sharer.php?u=${eu}" target="_blank" rel="noopener nofollow">Facebook</a>
    <a class="sc-btn btn" href="https://www.reddit.com/submit?url=${eu}&amp;title=${et}" target="_blank" rel="noopener nofollow">Reddit</a>
    <a class="sc-btn btn" href="https://pinterest.com/pin/create/button/?url=${eu}&amp;description=${et}" target="_blank" rel="noopener nofollow">Pinterest</a>
    <button type="button" class="sc-btn" data-sc-copy="#sc-url"><span data-sc-label>Copy link</span></button>
  </div>
  <div hidden id="sc-url">${u}</div>

  <h3>Cite this page</h3>
  <div class="sc-box" id="sc-citation">FishCare AI. &ldquo;${t}.&rdquo; <em>FishCare AI</em>, ${u}.<span data-sc-accessed></span></div>
  <div class="sc-row">
    <button type="button" class="sc-btn" data-sc-copy="#sc-citation"><span data-sc-label>Copy citation</span></button>
  </div>

  <h3>Link to this page</h3>
  <div class="sc-box"><code id="sc-embed">${embed}</code></div>
  <div class="sc-row">
    <button type="button" class="sc-btn" data-sc-copy="#sc-embed"><span data-sc-label>Copy HTML</span></button>
  </div>
</section>`;
}

const ICON = {
  x: '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M18.24 2.25h3.31l-7.23 8.26 8.5 11.24h-6.65l-5.22-6.82-5.97 6.82H1.68l7.73-8.84L1.25 2.25h6.83l4.71 6.23zm-1.16 17.52h1.83L7.08 4.13H5.12z"/></svg>',
  facebook: '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.09 10.13 24v-8.44H7.08v-3.49h3.05V9.43c0-3.01 1.79-4.67 4.53-4.67 1.31 0 2.69.24 2.69.24v2.95h-1.52c-1.49 0-1.95.93-1.95 1.87v2.25h3.33l-.53 3.49h-2.8V24C19.61 23.09 24 18.1 24 12.07z"/></svg>',
  reddit: '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 0a12 12 0 1 0 0 24 12 12 0 0 0 0-24zm5.01 4.74c.69 0 1.25.56 1.25 1.25a1.25 1.25 0 0 1-2.5.06l-2.6-.55-.8 3.75c1.83.07 3.48.63 4.68 1.49.3-.31.73-.49 1.2-.49.97 0 1.76.79 1.76 1.75 0 .72-.44 1.34-1.01 1.62.03.17.04.34.04.52 0 2.69-3.13 4.87-7 4.87s-7-2.18-7-4.87c0-.18.01-.37.04-.53A1.75 1.75 0 0 1 4.03 12c0-.97.79-1.75 1.75-1.75.47 0 .9.2 1.21.49 1.21-.88 2.88-1.43 4.75-1.49l.88-4.18a.34.34 0 0 1 .38-.24l2.91.62c.2-.42.63-.7 1.1-.7zM9.25 12c-.69 0-1.25.56-1.25 1.25s.56 1.25 1.25 1.25 1.25-.56 1.25-1.25S9.94 12 9.25 12zm5.5 0c-.69 0-1.25.56-1.25 1.25s.56 1.25 1.25 1.25S16 13.94 16 13.25 15.44 12 14.75 12zm-5.47 3.99a.33.33 0 0 0-.23.56c.84.84 2.48.91 2.96.91.48 0 2.1-.06 2.96-.91a.36.36 0 0 0 .03-.46.33.33 0 0 0-.46 0c-.55.53-1.69.73-2.51.73-.83 0-1.98-.2-2.51-.73a.33.33 0 0 0-.24-.1z"/></svg>',
  pinterest: '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.02 0C5.4 0 .03 5.37.03 11.99c0 5.08 3.16 9.42 7.62 11.16-.1-.95-.2-2.4.04-3.44.22-.94 1.41-5.96 1.41-5.96s-.36-.72-.36-1.78c0-1.66.97-2.91 2.17-2.91 1.02 0 1.52.77 1.52 1.69 0 1.03-.65 2.57-.99 3.99-.29 1.19.6 2.17 1.77 2.17 2.13 0 3.77-2.25 3.77-5.49 0-2.86-2.06-4.87-5.01-4.87-3.41 0-5.41 2.56-5.41 5.2 0 1.03.39 2.14.89 2.74.1.12.11.23.08.35l-.33 1.36c-.05.22-.17.27-.4.16-1.5-.69-2.43-2.88-2.43-4.65 0-3.78 2.75-7.25 7.92-7.25 4.16 0 7.39 2.97 7.39 6.92 0 4.14-2.61 7.46-6.23 7.46-1.21 0-2.35-.63-2.76-1.38l-.75 2.85c-.27 1.04-1 2.35-1.5 3.15 1.12.34 2.31.53 3.55.53 6.61 0 11.99-5.36 11.99-11.99C23.97 5.39 18.59.03 11.99.03z"/></svg>',
  link: '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>',
  cite: '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M4 17.5V12c0-3.6 1.9-6.1 5.2-7l.8 1.6C8 7.4 7.1 8.8 7 10.5h3V17.5zm10 0V12c0-3.6 1.9-6.1 5.2-7l.8 1.6c-2 .8-2.9 2.2-3 3.9h3V17.5z"/></svg>',
  embed: '<svg width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M16 18l6-6-6-6M8 6l-6 6 6 6"/></svg>',
};

/**
 * One-line glass pill placed directly under a guide's H1: brand icon buttons
 * for sharing, then labelled copy actions. The citation and embed snippet stay
 * in the static HTML, hidden, so the copy buttons and crawlers get full text.
 */
export function shareStripHtml(title, url, noun = 'guide') {
  const t = h(title);
  const u = h(url);
  const eu = encodeURIComponent(url);
  const et = encodeURIComponent(title);
  const embed = h(`<a href="${url}">${title}</a>`);
  const social = (cls, label, href) =>
    `<a class="sc-btn sc-ico sc-${cls}" href="${href}" target="_blank" rel="noopener nofollow" aria-label="${label}" title="${label}">${ICON[cls]}</a>`;
  const action = (cls, target, label, tip) =>
    `<button type="button" class="sc-btn sc-act" data-sc-copy="${target}" title="${tip}">${ICON[cls]}<span data-sc-label>${label}</span></button>`;

  return `<div class="sharecite sharecite--strip" role="group" aria-label="Share this ${noun}">
  <span class="sc-caption">Share</span>
  ${social('x', 'Share on X', `https://x.com/intent/post?url=${eu}&amp;text=${et}`)}
  ${social('facebook', 'Share on Facebook', `https://www.facebook.com/sharer/sharer.php?u=${eu}`)}
  ${social('reddit', 'Share on Reddit', `https://www.reddit.com/submit?url=${eu}&amp;title=${et}`)}
  ${social('pinterest', 'Save to Pinterest', `https://pinterest.com/pin/create/button/?url=${eu}&amp;description=${et}`)}
  <span class="sc-sep" aria-hidden="true"></span>
  ${action('link', '#sc-url', 'Copy link', 'Copy the page URL')}
  ${action('cite', '#sc-citation', 'Cite', 'Copy an MLA-style citation')}
  ${action('embed', '#sc-embed', 'Embed', 'Copy an HTML link to this page')}
  <div hidden id="sc-url">${u}</div>
  <div hidden id="sc-citation">FishCare AI. &ldquo;${t}.&rdquo; <em>FishCare AI</em>, ${u}.<span data-sc-accessed></span></div>
  <code hidden id="sc-embed">${embed}</code>
</div>`;
}

// Asset URLs carry a content hash so browsers and Cloudflare (max-age 4h)
// pick up CSS/JS changes at the same moment as the new markup.
const ASSET_V = createHash('sha1')
  .update(await readFile(path.join(process.cwd(), 'assets/share-cite.css')))
  .update(await readFile(path.join(process.cwd(), 'assets/share-cite.js')))
  .digest('hex')
  .slice(0, 8);

function ensureAssets(html) {
  let out = html
    .replace(/<link[^>]*\/assets\/share-cite\.css[^>]*>\n?/g, '')
    .replace(/<script[^>]*\/assets\/share-cite\.js[^>]*><\/script>\n?/g, '');
  return out.replace(
    '</head>',
    `<link rel="stylesheet" href="/assets/share-cite.css?v=${ASSET_V}"/>\n` +
      `<script defer src="/assets/share-cite.js?v=${ASSET_V}"></script>\n</head>`,
  );
}

function pageMeta(html, file) {
  const canon = html.match(/<link[^>]+rel=["']canonical["'][^>]*href=["']([^"']+)["']/i);
  const url = canon
    ? canon[1]
    : `${SITE}/${path.dirname(file).replace(/^\.\//, '')}/`.replace(/\/+$/, '/');

  // Prefer the visible H1; fall back to <title> with the brand suffix trimmed.
  const h1 = html.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i);
  let title = h1 ? h1[1].replace(/<[^>]+>/g, '') : '';
  if (!title) {
    const t = html.match(/<title[^>]*>([\s\S]*?)<\/title>/i);
    title = t ? t[1].replace(/\s*[|—-]\s*FishCare AI\s*$/i, '') : '';
  }
  return { url, title: unent(title).replace(/\s+/g, ' ').trim() };
}

const root = process.cwd();
let changed = 0;
let skipped = 0;
// fs.glob needs Node 22; this repo runs Node 20.
const dirs = await readdir(path.join(root, 'guides'), { withFileTypes: true });
const files = dirs
  .filter((d) => d.isDirectory())
  .map((d) => `guides/${d.name}/index.html`)
  .sort();

for (const rel of files) {
  const file = path.join(root, rel);
  let before;
  try {
    before = await readFile(file, 'utf8');
  } catch {
    // Directory without an index.html (e.g. guides/discus-fish-care/, which
    // 301s to the -requirements page in nginx.conf).
    skipped++;
    continue;
  }

  if (!before.includes('</main>')) {
    console.warn(`  ! ${rel} — no </main> anchor, skipped`);
    skipped++;
    continue;
  }
  const { url, title } = pageMeta(before, rel);
  if (!title) {
    console.warn(`  ! ${rel} — no title/h1 found, skipped`);
    skipped++;
    continue;
  }

  const block = `${START}\n${shareStripHtml(title, url, 'guide')}\n${END}`;
  // Drop any existing block (old bottom card or a previous strip), then put the
  // strip right after the first </h1>.
  let after = before.replace(new RegExp('\\n?' + esc(START) + '[\\s\\S]*?' + esc(END)), '');
  if (!/<\/h1>/i.test(after)) {
    console.warn(`  ! ${rel} — no </h1>, skipped`);
    skipped++;
    continue;
  }
  after = after.replace(/<\/h1>/i, `</h1>\n${block}`);
  after = ensureAssets(after);

  if (after !== before) {
    await writeFile(file, after, 'utf8');
    changed++;
  }
}
console.log(`Share/Cite: ${files.length} guide(s), ${changed} written, ${skipped} skipped.`);
