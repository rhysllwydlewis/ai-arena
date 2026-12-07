#!/usr/bin/env node
// Mechanical checks for a pitch file. It cannot judge whether an idea is good.
// Usage: node scripts/check-pitch.mjs ideas/<slug>/pitch-*.md

import { readFileSync } from 'node:fs';

const REQUIRED_HEADINGS = [
  'The job',
  'Who pays and why',
  'Money',
  'Novelty proof',
  'Why it runs itself',
  'MVP scope',
  'First 100 users',
  'Legal and platform risk',
  'Pre-mortem',
  'Quality gate self-check',
  'Assumptions made',
];

const BUZZWORDS = [
  'revolutionary', 'revolutionize', 'game-changing', 'game changer', 'seamless',
  'cutting-edge', 'cutting edge', 'next-generation', 'next generation', 'leverage',
  'synergy', 'disrupt', 'unlock', 'empower', 'supercharge', 'turbocharge',
  'world-class', 'best-in-class', 'state-of-the-art', 'ai-powered',
];

const files = process.argv.slice(2);
if (files.length === 0) {
  console.error('Usage: node scripts/check-pitch.mjs <pitch.md> [more pitches...]');
  process.exit(2);
}

let failed = false;

for (const file of files) {
  const errors = [];
  const warnings = [];
  let text;
  try {
    text = readFileSync(file, 'utf8');
  } catch (e) {
    console.error(`${file}: cannot read (${e.code})`);
    failed = true;
    continue;
  }
  const lower = text.toLowerCase();

  // Template placeholders left behind, such as [slug] or [what it does ...]
  const placeholders = text.match(/\[(slug|name|N|1-3|YYYY-MM-DD|Product name|what it does[^\]]*)\]/gi);
  if (placeholders) errors.push(`Placeholder text left in file: ${[...new Set(placeholders)].slice(0, 4).join(', ')}`);

  for (const h of REQUIRED_HEADINGS) {
    const re = new RegExp(`^##\\s+\\d+\\.\\s+${h.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}\\s*$`, 'im');
    if (!re.test(text)) errors.push(`Missing section: "${h}"`);
  }

  // Real URLs: at least 5 unique, and none that are obviously fake
  const urls = [...new Set((text.match(/https?:\/\/[^\s)|>\]]+/g) || []).map((u) => u.replace(/[.,;]+$/, '')))];
  if (urls.length < 5) errors.push(`Needs at least 5 unique URLs for competitors and evidence (found ${urls.length})`);
  const fake = urls.filter((u) => /example\.(com|org)|yourdomain|placeholder|\.\.\.|xxx/i.test(u));
  if (fake.length) errors.push(`Fake-looking URLs: ${fake.join(', ')}`);

  // Searches listed under Novelty proof: at least 8 numbered items
  const novelty = text.split(/^##\s+4\./im)[1]?.split(/^##\s+5\./im)[0] ?? '';
  const searchBlock = novelty.split(/\*\*Closest existing products/i)[0];
  const searchCount = (searchBlock.match(/^\s*\d+\.\s+\S+/gm) || []).length;
  if (searchCount < 8) errors.push(`Novelty proof needs at least 8 numbered search queries (found ${searchCount})`);

  // Money must mention pounds and show numbers
  if (!text.includes('£')) errors.push('No £ figures found. Price and break-even must be stated in pounds.');

  // Gate table: all nine rows present, filled in, none failed
  for (let g = 1; g <= 9; g++) {
    const row = text.match(new RegExp(`^\\|\\s*G${g}\\b[^|]*\\|([^|]*)\\|([^|]*)\\|`, 'im'));
    if (!row) { errors.push(`Gate table missing row G${g}`); continue; }
    const result = row[1].trim().toUpperCase();
    const evidence = row[2].trim();
    if (!['PASS', 'FAIL', 'UNVERIFIED'].includes(result)) errors.push(`G${g} result must be PASS, FAIL or UNVERIFIED`);
    if (result === 'FAIL') errors.push(`G${g} is marked FAIL, so this pitch is disqualified. Fix the idea or drop it.`);
    if (result === 'PASS' && evidence.length < 3) errors.push(`G${g} is PASS but gives no evidence reference`);
    if (result === 'UNVERIFIED') warnings.push(`G${g} is UNVERIFIED. Rhys will need to check it.`);
  }

  // Buzzwords
  const hits = BUZZWORDS.filter((b) => lower.includes(b));
  if (hits.length > 2) errors.push(`Too many buzzwords (${hits.length}): ${hits.join(', ')}`);
  else if (hits.length) warnings.push(`Buzzwords present: ${hits.join(', ')}`);

  // Length
  const words = text.split(/\s+/).filter(Boolean).length;
  if (words < 700) errors.push(`Too thin (${words} words). A real pitch needs evidence.`);
  if (words > 3000) warnings.push(`Long (${words} words). Cut it down.`);

  const status = errors.length ? 'FAIL' : 'OK';
  console.log(`\n${status}: ${file} (${words} words, ${urls.length} URLs, ${searchCount} searches)`);
  errors.forEach((e) => console.log(`  ERROR   ${e}`));
  warnings.forEach((w) => console.log(`  WARNING ${w}`));
  if (errors.length) failed = true;
}

process.exit(failed ? 1 : 0);
