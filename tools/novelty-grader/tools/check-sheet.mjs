#!/usr/bin/env node
/**
 * check-sheet.mjs — form checker for novelty score sheets.
 *
 * WHAT THIS DOES: verifies a sheet's FORM — every dimension
 * present exactly once, every scored row carrying a 0–3 score
 * and a reason, every N/A row carrying its reason, the weighted
 * arithmetic right, the tier matching the percentage bands,
 * the pre-gate consequences honoured, the verdict line valid.
 *
 * WHAT THIS NEVER DOES: score novelty. Whether a 2 should be
 * a 3 is judgment, and judgment is the scorer's. A sheet that
 * passes this checker is well-formed, not well-judged.
 *
 * Usage: node tools/check-sheet.mjs <sheet.md> [more sheets...]
 * Exit 0 = every sheet well-formed. Exit 1 = faults, listed.
 */

import { readFileSync } from 'node:fs';

const WEIGHTS = {
  Utility: 2,
  Epistemic: 2,
  Architectural: 1,
  Interaction: 1,
  Physical: 1,
  Visual: 1,
};
const DIMENSIONS = Object.keys(WEIGHTS);
const VERDICTS = ['PASS', 'PASS-WITH-CONDITIONS', 'FAIL', 'PARK'];

function tierFor(pct) {
  if (pct >= 80) return 1;
  if (pct >= 55) return 2;
  return 3;
}

function extractSheet(text) {
  const m = text.match(/```novelty-sheet\s*\n([\s\S]*?)```/);
  if (!m) return null;
  return JSON.parse(m[1]);
}

function checkSheet(name, sheet) {
  const faults = [];
  if (!sheet || typeof sheet !== 'object') return ['no novelty-sheet block found'];
  if (!sheet.proposal) faults.push('proposal name missing');
  if (!sheet.scorer) faults.push('scorer missing');
  if (!sheet.scorer_family) faults.push('scorer_family missing');
  if (!sheet.author_family) faults.push('author_family missing');
  if (!['Human', 'AI / Machine', 'Bridge (Both)'].includes(sheet.consumer)) {
    faults.push('consumer must be declared: Human, AI / Machine, or Bridge (Both)');
  }

  const gates = sheet.pre_gates ?? {};
  if (!['PASS', 'FAIL', 'WORLD-EXEMPT'].includes(gates.data_honesty)) {
    faults.push('pre_gates.data_honesty must be PASS, FAIL or WORLD-EXEMPT');
  }
  if (!['PASS', 'FAIL', 'NOT-VISUAL', 'WORLD-EXEMPT'].includes(gates.visual_strip)) {
    faults.push('pre_gates.visual_strip must be PASS, FAIL, NOT-VISUAL or WORLD-EXEMPT');
  }

  const rows = Array.isArray(sheet.rows) ? sheet.rows : [];
  const seen = new Map();
  for (const row of rows) {
    if (!DIMENSIONS.includes(row.dimension)) {
      faults.push(`unknown dimension "${row.dimension}"`);
      continue;
    }
    if (seen.has(row.dimension)) faults.push(`dimension "${row.dimension}" appears twice`);
    seen.set(row.dimension, row);
    if (!row.reason || String(row.reason).trim() === '') {
      faults.push(`${row.dimension}: every row carries a reason (scored and N/A alike)`);
    }
    if (row.status === 'scored') {
      if (!Number.isInteger(row.score) || row.score < 0 || row.score > 3) {
        faults.push(`${row.dimension}: scored rows need an integer score 0–3`);
      }
    } else if (row.status === 'na') {
      if (row.score !== undefined && row.score !== null) {
        faults.push(`${row.dimension}: an N/A row carries no score`);
      }
    } else {
      faults.push(`${row.dimension}: status must be "scored" or "na"`);
    }
  }
  for (const d of DIMENSIONS) {
    if (!seen.has(d)) faults.push(`dimension "${d}" missing — all six rows stand on every sheet`);
  }

  let earned = 0;
  let max = 0;
  for (const [dim, row] of seen) {
    if (row.status === 'scored' && Number.isInteger(row.score)) {
      earned += row.score * WEIGHTS[dim];
      max += 3 * WEIGHTS[dim];
    }
  }
  const pct = max > 0 ? Math.round((earned / max) * 100) : 0;
  let tier = tierFor(pct);
  if (gates.visual_strip === 'FAIL') tier = 3; // visual-only cap

  const declared = sheet.declared ?? {};
  if (declared.earned !== earned) {
    faults.push(`declared earned ${declared.earned} ≠ computed ${earned}`);
  }
  if (declared.applicable_max !== max) {
    faults.push(`declared applicable_max ${declared.applicable_max} ≠ computed ${max}`);
  }
  if (declared.tier !== tier) {
    faults.push(`declared tier ${declared.tier} ≠ computed tier ${tier} (${earned}/${max} = ${pct}%)`);
  }

  if (!VERDICTS.includes(sheet.verdict)) {
    faults.push(`verdict must be one of ${VERDICTS.join(', ')}`);
  }
  if (gates.data_honesty === 'FAIL' && sheet.verdict !== 'FAIL') {
    faults.push('Data Honesty Gate failed, so the verdict must be FAIL');
  }
  if (tier === 3 && !['PARK', 'FAIL'].includes(sheet.verdict)) {
    faults.push('Tier 3 sheets close PARK (or FAIL when a gate failed)');
  }
  if ((tier === 1 || tier === 2) && !['PASS', 'PASS-WITH-CONDITIONS'].includes(sheet.verdict)) {
    faults.push('Tier 1/2 sheets close PASS or PASS-WITH-CONDITIONS');
  }
  if (sheet.verdict === 'PASS-WITH-CONDITIONS') {
    if (!Array.isArray(sheet.conditions) || sheet.conditions.length === 0) {
      faults.push('PASS-WITH-CONDITIONS needs at least one named condition');
    }
  }
  return { faults, earned, max, pct, tier };
}

let exit = 0;
for (const path of process.argv.slice(2)) {
  let sheet;
  try {
    sheet = extractSheet(readFileSync(path, 'utf8'));
  } catch (e) {
    console.log(`${path}: UNREADABLE — ${e.message}`);
    exit = 1;
    continue;
  }
  const r = checkSheet(path, sheet);
  const faults = Array.isArray(r) ? r : r.faults;
  if (faults.length === 0) {
    const selfNote = sheet.scorer_family && sheet.author_family && sheet.scorer_family === sheet.author_family ? ' — SELF-SCORE, gates nothing' : '';
    console.log(`${path}: FORM OK — ${r.earned}/${r.max} = ${r.pct}%, Tier ${r.tier} (form only; the scores are the scorer's judgment)${selfNote}`);
  } else {
    exit = 1;
    console.log(`${path}: FORM FAULTS`);
    for (const f of faults) console.log(`  - ${f}`);
  }
}
process.exit(exit);
