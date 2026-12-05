#!/usr/bin/env node
// fingerprint_echo.mjs — drive Lacuna binary via Selenium + Marionette,
// visit echo sites, capture fingerprint output + screenshot.
//
// Spec: .claude/skills/patch-workflow/references/tests/active-echo.md
//
// Invariants:
//   I1 — test binary should be release Lacuna (env LACUNA_BINARY); fallback to
//        any Firefox-compatible binary if LACUNA_BINARY unset (POC plumbing only)
//   I2 — driver = Selenium + geckodriver + Marionette (no Playwright)
//   I3 — ephemeral profile per scenario
//   I4 — git-track summaries; raw artefacts under tests/results/<tag>/
//
// Usage:
//   LACUNA_BINARY=path/to/lacuna node fingerprint_echo.mjs [--tag v1.0.2-rc1] [--site privkit]
//
// Exit 0 = all scenarios completed (regression evaluation TBD when baseline exists)
// Exit 1 = harness error

import {Builder, until, By} from 'selenium-webdriver';
import {Options as FxOptions, ServiceBuilder} from 'selenium-webdriver/firefox.js';
import {parse as parseYaml} from 'yaml';
import fs from 'node:fs/promises';
import {existsSync} from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import {fileURLToPath} from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '..');

// --- args --------------------------------------------------------
const args = Object.fromEntries(
  process.argv.slice(2).reduce((acc, cur, i, arr) => {
    if (cur.startsWith('--')) {
      const key = cur.slice(2);
      const val = arr[i + 1] && !arr[i + 1].startsWith('--') ? arr[i + 1] : true;
      acc.push([key, val]);
    }
    return acc;
  }, []),
);

const tag = args.tag || new Date().toISOString().slice(0, 10) + '-poc';
const onlySite = args.site || null;

// --- paths -------------------------------------------------------
const FIXTURES = path.join(__dirname, 'fixtures', 'echo-sites.yaml');
const RESULTS = path.join(__dirname, 'results', tag, 'active-echo');
const GECKODRIVER = process.env.GECKODRIVER || path.join(os.homedir(), '.local', 'bin', 'geckodriver');

// --- binary resolution ------------------------------------------
function resolveBinarySync() {
  if (process.env.LACUNA_BINARY && existsSync(process.env.LACUNA_BINARY)) {
    return {path: process.env.LACUNA_BINARY, source: 'LACUNA_BINARY env', is_lacuna: true};
  }
  const candidates = [
    [path.join(REPO_ROOT, '..', 'firefox-esr-140.9', 'obj-x86_64-pc-linux-gnu', 'dist', 'bin', 'lacuna'), true],
    [path.join(REPO_ROOT, '..', 'firefox-esr-140.9', 'obj-x86_64-pc-linux-gnu', 'dist', 'bin', 'firefox'), true],
    [path.join(os.homedir(), '.cache', 'ms-playwright', 'firefox-1509', 'firefox', 'firefox-bin'), false],
    [path.join(os.homedir(), '.cache', 'ms-playwright', 'firefox-1497', 'firefox', 'firefox-bin'), false],
  ];
  for (const [p, isLacuna] of candidates) {
    if (existsSync(p)) {
      return {path: p, source: p, is_lacuna: isLacuna};
    }
  }
  return {path: null, source: 'not found', is_lacuna: false};
}

// --- harness -----------------------------------------------------
async function runOne(site, binary) {
  const profile = await fs.mkdtemp(path.join(os.tmpdir(), 'lacuna-prof-'));
  console.log(`  profile: ${profile}`);

  const opts = new FxOptions()
    .setBinary(binary.path)
    .addArguments('--headless')
    .addArguments('-profile', profile);

  const service = new ServiceBuilder(GECKODRIVER);

  const driver = await new Builder()
    .forBrowser('firefox')
    .setFirefoxOptions(opts)
    .setFirefoxService(service)
    .build();

  const siteOut = path.join(RESULTS, site.slug);
  await fs.mkdir(siteOut, {recursive: true});

  let verdict = 'PASS', result = null, err = null;
  try {
    await driver.get(site.url);

    if (site.wait_for && site.wait_for !== 'network_idle') {
      try {
        await driver.wait(
          until.elementLocated(By.css(site.wait_for)),
          (site.wait_timeout || 20) * 1000,
        );
      } catch (e) {
        console.log(`  wait_for ${site.wait_for} timeout (continuing anyway)`);
      }
    } else {
      await new Promise(r => setTimeout(r, 5000));
    }

    result = await driver.executeScript(site.extract_js);
    await fs.writeFile(path.join(siteOut, 'result.json'), JSON.stringify(result, null, 2));

    const png = await driver.takeScreenshot();
    await fs.writeFile(path.join(siteOut, 'screenshot.png'), Buffer.from(png, 'base64'));
  } catch (e) {
    verdict = 'FAIL';
    err = String(e);
    await fs.writeFile(path.join(siteOut, 'error.txt'), err);
  } finally {
    await driver.quit();
    await fs.rm(profile, {recursive: true, force: true});
  }

  await fs.writeFile(path.join(siteOut, 'verdict.txt'), verdict + (err ? '\n' + err : ''));
  return {slug: site.slug, verdict, result_keys: result ? Object.keys(result) : []};
}

// --- main --------------------------------------------------------
async function main() {
  const binary = resolveBinarySync();
  if (!binary.path) {
    console.error('FAIL no Firefox/Lacuna binary found; set LACUNA_BINARY env');
    process.exit(1);
  }

  const fixturesText = await fs.readFile(FIXTURES, 'utf-8');
  let sites = parseYaml(fixturesText);
  if (onlySite) sites = sites.filter(s => s.slug === onlySite);
  if (sites.length === 0) {
    console.error(`no sites matched filter --site=${onlySite}`);
    process.exit(1);
  }

  await fs.mkdir(RESULTS, {recursive: true});

  console.log(`== tag: ${tag}`);
  console.log(`== binary: ${binary.path}`);
  console.log(`== is_lacuna: ${binary.is_lacuna ? 'YES' : 'NO — placeholder for plumbing POC'}`);
  console.log(`== geckodriver: ${GECKODRIVER}`);
  console.log(`== sites: ${sites.length}`);
  console.log('');

  const summary = [];
  for (const site of sites) {
    console.log(`-- ${site.slug} (${site.url})`);
    try {
      const r = await runOne(site, binary);
      console.log(`   ${r.verdict}  keys: ${r.result_keys.join(',')}`);
      summary.push(r);
    } catch (e) {
      console.log(`   FAIL ${e}`);
      summary.push({slug: site.slug, verdict: 'FAIL', error: String(e)});
    }
  }

  await fs.writeFile(
    path.join(RESULTS, 'summary.json'),
    JSON.stringify({tag, binary, sites: summary}, null, 2),
  );
  console.log('');
  console.log(`== summary: ${RESULTS}/summary.json`);
}

main().catch(e => {
  console.error('harness error:', e);
  process.exit(1);
});
