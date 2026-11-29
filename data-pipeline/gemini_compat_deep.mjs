#!/usr/bin/env node
/**
 * gemini_compat_deep.mjs - write 7 unique content sections for a compatibility pair.
 *
 * Contract: the page shell (title, H1, meta, table, JSON-LD, FAQ) stays with the
 * generator. This script only fills data-pipeline/compatibility_deep/<pair>.json,
 * which generate_compatibility_pages_v2.py renders as extra cards.
 */
import { readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';

const ROOT = process.cwd();
const OUT = path.join(ROOT, 'data-pipeline', 'compatibility_deep');
const JOBS = '/tmp/compat_jobs.json';
const MODEL = process.env.GEMINI_MODEL || 'gemini-3.8-flash';
const KEY = process.env.GEMINI_API_KEY || process.env.GOOGLE_API_KEY || '';

const argv = process.argv.slice(2);
const has = (n) => argv.includes('--' + n);
const val = (n) => { const i = argv.indexOf('--' + n); return i >= 0 ? argv[i + 1] : undefined; };

const H2S = (a, b) => [
  'Water Chemistry for ' + a + ' and ' + b,
  'Feeding Both Species',
  'Stocking Math for This Pair',
  'Introduction Plan',
  'What Goes Wrong First',
  'Tank Layout for ' + a + ' and ' + b,
  'Weekly Maintenance',
];

function buildPrompt(j) {
  const a = j.a, b = j.b;
  return [
    'You are a senior aquarium editor writing the body copy for ONE compatibility page.',
    'Species A: ' + a.name + ' (' + a.sci + '), ' + a.temperament + ', ' + a.size + ' in adult, needs ' + a.temp_min + '-' + a.temp_max + 'F and pH ' + a.ph_min + '-' + a.ph_max + ', diet ' + a.diet + ', min group ' + a.min_group + '.',
    'Species B: ' + b.name + ' (' + b.sci + '), ' + b.temperament + ', ' + b.size + ' in adult, needs ' + b.temp_min + '-' + b.temp_max + 'F and pH ' + b.ph_min + '-' + b.ph_max + ', diet ' + b.diet + ', min group ' + b.min_group + '.',
    'Compatibility score: ' + j.score + '/100 (' + j.verdict + ').',
    'Shared temperature band: ' + j.t_lo + '-' + j.t_hi + 'F. Shared pH band: ' + j.p_lo + '-' + j.p_hi + '.',
    'Minimum tank: ' + j.min_tank + ' gallons. Adult inches for the pair: ' + j.inches + '. Gallons per adult inch: ' + j.gpi + '. Size ratio: ' + j.ratio + 'x.',
    'Known issues to address: ' + (j.issues.join(' | ') || 'none recorded') + '.',
    '',
    'Write exactly 7 sections, in this order, with these H2 headings verbatim:',
    H2S(a.name, b.name).map((h, i) => (i + 1) + '. ' + h).join('\n'),
    '',
    'Rules:',
    '- Total 800-1000 words across the 7 sections. Uneven is fine: the water and stocking sections can be longer.',
    '- Every paragraph must contain at least one number from the facts above (temperature, pH, gallons, inches, ratio, group size).',
    '- Use only these tags inside the JSON: <p>, <ul>, <li>, <strong>, <em>. No headings, no links, no tables, no images.',
    '- Do not invent species, products, studies or numbers that are not derived from the facts above.',
    '- Be concrete and practical; no filler, no marketing tone, no closing summary.',
    '- Do not mention the compatibility score or say "this page".',
    '',
    'Return JSON only: {"sections":[{"blocks":[{"p":"..."},{"ul":["...","..."]}]}]} with 7 entries in the order above.',
  ].join('\n');
}

let TMPN = 0;

async function callGemini(prompt) {
  if (!KEY) throw new Error('GEMINI_API_KEY is not set');
  const { execFile } = await import('node:child_process');
  const { writeFile: wf, unlink } = await import('node:fs/promises');
  const { tmpdir } = await import('node:os');
  const url = 'https://generativelanguage.googleapis.com/v1beta/models/' + MODEL + ':streamGenerateContent?alt=sse&key=' + KEY;
  const body = JSON.stringify({
    contents: [{ role: 'user', parts: [{ text: prompt }] }],
    generationConfig: {
      temperature: 0.5,
      maxOutputTokens: 6000,
      responseMimeType: 'application/json',
      responseSchema: {
        type: 'object',
        properties: {
          sections: {
            type: 'array',
            items: {
              type: 'object',
              properties: {
                blocks: {
                  type: 'array',
                  items: {
                    type: 'object',
                    properties: {
                      p: { type: 'string' },
                      ul: { type: 'array', items: { type: 'string' } },
                    },
                  },
                },
              },
            },
          },
        },
        required: ['sections'],
      },
    },
  });
  TMPN += 1;
  const file = path.join(tmpdir(), 'cjob-' + process.pid + '-' + new Date().getTime() + '-' + TMPN + '.json');
  await wf(file, body, 'utf8');
  let lastErr;
  for (let i = 0; i < 4; i++) {
    try {
      const raw = await new Promise((resolve, reject) => {
        execFile('curl', ['-sS', '--http1.1', '--retry', '2', '-m', '180', '-X', 'POST', url, '-H', 'content-type: application/json', '--data-binary', '@' + file], { maxBuffer: 32 * 1024 * 1024 }, (err, stdout) => {
          if (err) reject(new Error('curl: ' + err.message)); else resolve(String(stdout));
        });
      });
      // SSE: one JSON object per "data:" line, text parts concatenated in order.
      let text = '';
      let apiErr = null;
      for (const line of raw.split('\n')) {
        const s = line.trim();
        if (!s.startsWith('data:')) continue;
        const payload = s.slice(5).trim();
        if (!payload || payload === '[DONE]') continue;
        let chunk;
        try { chunk = JSON.parse(payload); } catch { continue; }
        if (chunk.error) { apiErr = chunk.error; break; }
        for (const c of chunk.candidates || []) {
          for (const part of (c.content?.parts || [])) text += part.text || '';
        }
      }
      if (apiErr) throw new Error('HTTP ' + apiErr.code + ' ' + String(apiErr.message).slice(0, 160));
      if (!text) throw new Error('empty response');
      const parsed = JSON.parse(text);
      await unlink(file).catch(() => {});
      return parsed;
    } catch (e) {
      lastErr = e;
      await new Promise((r) => setTimeout(r, 2500 * (i + 1)));
    }
  }
  await unlink(file).catch(() => {});
  throw lastErr;
}

function words(s) {
  return String(s).replace(/<[^>]+>/g, ' ').split(/\s+/).filter(Boolean).length;
}

function validate(doc, j) {
  const p = [];
  const secs = doc.sections || [];
  if (secs.length !== 7) p.push('expected 7 sections, got ' + secs.length);
  let total = 0;
  for (const [i, s] of secs.entries()) {
    const blocks = s.blocks || [];
    if (!blocks.length) p.push('section ' + (i + 1) + ' has no blocks');
    for (const b of blocks) {
      if (b.p) total += words(b.p);
      if (b.ul) total += b.ul.reduce((n, x) => n + words(x), 0);
    }
  }
  if (total < 700) p.push('too short: ' + total + ' words');
  if (total > 1200) p.push('too long: ' + total + ' words');
  const flat = JSON.stringify(secs);
  if (!flat.includes(j.a.name)) p.push('species A name missing');
  if (!flat.includes(j.b.name)) p.push('species B name missing');
  if (!flat.includes(String(j.t_lo)) && !flat.includes(String(j.t_hi))) p.push('shared temperature band missing');
  if (!flat.includes(String(j.min_tank))) p.push('tank size missing');
  if (/<script|<iframe|<a |<h[1-6]/i.test(flat)) p.push('forbidden tag in content');
  if (/[\u0060]{3}|^##|\*\*/.test(flat)) p.push('markdown leakage');
  for (const bad of ['lorem', 'todo', 'insert ', 'example.com']) if (flat.toLowerCase().includes(bad)) p.push('placeholder: ' + bad);
  return { problems: p, words: total };
}

async function processJob(j) {
  const prompt = buildPrompt(j);
  if (has('print-prompt')) { console.log(prompt); return { pair: j.pair, status: 'prompt' }; }
  let doc = await callGemini(prompt);
  let res = validate(doc, j);
  for (let i = 1; res.problems.length && i <= 2; i++) {
    console.error('… ' + j.pair + ' retry ' + i + ' (' + res.problems.length + ')');
    doc = await callGemini(prompt + '\n\nYour previous output broke: ' + res.problems.join('; ') + '. Return the corrected JSON only.');
    res = validate(doc, j);
  }
  if (res.problems.length) {
    console.error('✗ ' + j.pair + ': ' + res.problems.join('; '));
    return { pair: j.pair, status: 'rejected', problems: res.problems };
  }
  const out = {
    pair: j.pair,
    generated_at: new Date().toISOString().slice(0, 10),
    sections: doc.sections.map((s, i) => ({ h2: H2S(j.a.name, j.b.name)[i], blocks: s.blocks })),
  };
  if (has('dry-run')) { console.log('~ ' + j.pair + ' ' + res.words + ' words (not written)'); return { pair: j.pair, status: 'dry', words: res.words }; }
  await writeFile(path.join(OUT, j.pair + '.json'), JSON.stringify(out, null, 1) + '\n', 'utf8');
  console.log('✓ ' + j.pair + ' (' + res.words + ' words)');
  return { pair: j.pair, status: 'written', words: res.words };
}

async function main() {
  const { mkdir } = await import('node:fs/promises');
  await mkdir(OUT, { recursive: true });
  const jobs = JSON.parse(await readFile(JOBS, 'utf8'));
  let sel = jobs;
  if (val('pair')) sel = jobs.filter((j) => j.pair === val('pair'));
  if (val('limit')) sel = sel.slice(0, Number(val('limit')));
  if (val('start')) sel = sel.slice(Number(val('start')));
  const conc = Number(val('concurrency') || 2);
  const q = [...sel];
  const results = [];
  await Promise.all(Array.from({ length: Math.min(conc, q.length) }, async () => {
    while (q.length) {
      const j = q.shift();
      try { results.push(await processJob(j)); }
      catch (e) { console.error('✗ ' + j.pair + ': ' + e.message); results.push({ pair: j.pair, status: 'error' }); }
    }
  }));
  const tally = results.reduce((acc, r) => ((acc[r.status] = (acc[r.status] || 0) + 1), acc), {});
  console.log('summary: ' + JSON.stringify(tally));
}
main().catch((e) => { console.error(e); process.exit(1); });
