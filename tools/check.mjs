// Static checks for src/ (no dependencies). Run: node tools/check.mjs
// Exits with code 1 if any check fails.
import { readFileSync, readdirSync, statSync } from 'node:fs';
import { join, dirname, extname } from 'node:path';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const src = join(root, 'src');
const html = readFileSync(join(src, 'index.html'), 'utf8');

let failed = 0;
const check = (id, name, ok, detail = '') => {
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${id}  ${name}${detail ? '  -> ' + detail : ''}`);
  if (!ok) failed++;
};

// Load content.js in a sandbox
const sandbox = { window: {} };
vm.runInNewContext(readFileSync(join(src, 'js/content.js'), 'utf8'), sandbox);
const C = sandbox.window.CONTENT;
const langs = ['kk', 'ru', 'en'];

// 1. Required head markers
check('S-01', 'meta charset utf-8', /<meta charset="utf-8">/i.test(html));
check('S-02', 'viewport meta', /<meta name="viewport" content="width=device-width, initial-scale=1">/.test(html));
check('S-03', 'meaningful <title>', /<title>[^<]{10,}<\/title>/.test(html));

// 2. Checker markers
for (const l of langs) check('S-04', `button data-testid="lang-${l}"`, html.includes(`data-testid="lang-${l}"`));
check('S-05', 'menu button data-testid="menu"', html.includes('data-testid="menu"'));
const sections = ['intro', 'education', 'subjects', 'activities', 'projects', 'plans', 'contact', 'privacy'];
const missingSections = sections.filter((s) => !html.includes(`data-section="${s}"`));
check('S-06', 'all 8 data-section blocks', missingSections.length === 0, missingSections.join(', '));

// 3. Images have alt text
const imgs = [...html.matchAll(/<img\b[^>]*>/g)].map((m) => m[0]);
const noAlt = imgs.filter((t) => !/\balt="[^"]+"/.test(t));
check('S-07', `every <img> has alt (${imgs.length} images)`, noAlt.length === 0, noAlt.join(' '));

// 4. Translation completeness
const enKeys = Object.keys(C.en);
for (const l of langs) {
  const keys = Object.keys(C[l]);
  const missing = enKeys.filter((k) => !keys.includes(k) || !String(C[l][k]).trim());
  const extra = keys.filter((k) => !enKeys.includes(k));
  check('S-08', `${l}: same keys as en, none empty (${keys.length})`, !missing.length && !extra.length, [...missing, ...extra].join(', '));
}
const usedKeys = new Set([...html.matchAll(/data-i18n(?:-alt|-aria)?="([^"]+)"/g)].map((m) => m[1]));
const unknown = [...usedKeys].filter((k) => !(k in C.en));
check('S-09', `every key used in HTML exists in content (${usedKeys.size} keys)`, unknown.length === 0, unknown.join(', '));
const unused = enKeys.filter((k) => !usedKeys.has(k) && !k.startsWith('meta.') && !k.startsWith('menu.'));
check('S-10', 'no unused content keys', unused.length === 0, unused.join(', '));

// 5. English fallback in HTML matches content.en (NFR-08)
const decode = (s) => s.replace(/&amp;/g, '&').replace(/&#39;/g, "'").replace(/&quot;/g, '"');
const drift = [...html.matchAll(/data-i18n="([^"]+)"[^>]*>([^<]*)</g)]
  .filter((m) => decode(m[2]).trim() !== C.en[m[1]])
  .map((m) => m[1]);
check('S-11', 'English text in HTML equals content.en', drift.length === 0, drift.join(', '));

// 6. Kazakh text really uses Kazakh letters
const kkSpecific = /[әғқңөұүһі]/i;
check('S-12', 'kk content contains Kazakh-specific letters', Object.values(C.kk).some((v) => kkSpecific.test(v)));

// 7. Walk src/: no http:// assets or links anywhere, no secrets
const files = [];
const walk = (d) => readdirSync(d).forEach((f) => {
  const p = join(d, f);
  statSync(p).isDirectory() ? walk(p) : files.push(p);
});
walk(src);
const textFiles = files.filter((f) => ['.html', '.css', '.js', '.svg'].includes(extname(f)) || f.endsWith('.htaccess'));
const httpRe = /(?:src|href|srcset|imagesrcset|content|action)\s*=\s*["'][^"']*http:\/\/|url\(\s*["']?http:\/\//i;
const insecure = textFiles.filter((f) => httpRe.test(readFileSync(f, 'utf8')));
check('S-13', 'no http:// in src, href, srcset, content or url()', insecure.length === 0, insecure.join(', '));
const secretRe = /(api[_-]?key|secret|password|passwd|token)\s*[:=]\s*["'][^"']{6,}/i;
const secrets = textFiles.filter((f) => secretRe.test(readFileSync(f, 'utf8')));
check('S-14', 'no secrets in src/', secrets.length === 0, secrets.join(', '));

// 8. Local references (src, href, srcset, CSS url) resolve to files; size budget from what the page really loads
const refAttr = [...html.matchAll(/\b(?:src|href)="([^":]+)"/g)].map((m) => m[1]);
const refSet = [...html.matchAll(/\b(?:srcset|imagesrcset)="([^"]+)"/g)]
  .flatMap((m) => m[1].split(',').map((part) => part.trim().split(/\s+/)[0]));
const cssText = readFileSync(join(src, 'css/style.css'), 'utf8');
const cssRefs = [...cssText.matchAll(/url\(\s*["']?([^"')]+)["']?\s*\)/g)].map((m) => join('css', m[1]));
const refs = [...new Set([...refAttr, ...refSet, ...cssRefs]
  .map((r) => r.split('#')[0].split('?')[0])
  .filter((r) => r && !r.startsWith('//')))];
const broken = refs.filter((r) => { try { statSync(join(src, r)); return false; } catch { return true; } });
check('S-15', `local files referenced by index.html and style.css exist (${refs.length})`, broken.length === 0, broken.join(', '));
const pageBytes = ['index.html', ...refs].reduce((n, p) => { try { return n + statSync(join(src, p)).size; } catch { return n; } }, 0);
check('S-16', `everything the page references is under 400 KB (${(pageBytes / 1024).toFixed(1)} KB)`, pageBytes < 400 * 1024);
const images = files.filter((f) => ['.jpg', '.jpeg', '.png', '.webp'].includes(extname(f).toLowerCase()));
const heavy = images.filter((f) => statSync(f).size >= 150 * 1024);
check('S-17', `every image under 150 KB (${images.length} images)`, heavy.length === 0, heavy.join(', '));

// 9. Sprites: inline <symbol>s only (file:// blocks <use href="other.svg#id">)
check('S-18', 'no external <use href="file.svg#id">', !/<use href="[^"#]+#/.test(html));
const usedSprites = [...new Set([...html.matchAll(/<use href="#([\w-]+)"/g)].map((m) => m[1]))];
const missingSprites = usedSprites.filter((id) => !html.includes(`<symbol id="${id}"`));
check('S-19', `every <use> points to an inline <symbol> (${usedSprites.length})`, missingSprites.length === 0, missingSprites.join(', '));

// 10. External links open safely
const blank = [...html.matchAll(/<a\b[^>]*target="_blank"[^>]*>/g)].map((m) => m[0]);
const unsafe = blank.filter((t) => !/rel="noopener noreferrer"/.test(t) || !/href="https:\/\//.test(t));
check('S-20', `target=_blank links use https and rel=noopener (${blank.length})`, unsafe.length === 0);

// 11. data-i18n elements hold plain text only (textContent would delete child elements)
const withChildren = [...html.matchAll(/<(\w+)\b[^>]*\sdata-i18n="([^"]+)"[^>]*>([\s\S]*?)<\/\1>/g)]
  .filter((m) => /<\w/.test(m[3])).map((m) => m[2]);
check('S-21', 'data-i18n elements contain no child elements', withChildren.length === 0, withChildren.join(', '));

// 12. Server config and error page
const htaccess = readFileSync(join(src, '.htaccess'), 'utf8');
check('S-22', '.htaccess sets CSP, nosniff, HTTPS redirect and ErrorDocument 404',
  /Content-Security-Policy/.test(htaccess) && /X-Content-Type-Options "nosniff"/.test(htaccess) &&
  /RewriteRule \^ https:\/\//.test(htaccess) && /ErrorDocument 404 \/404\.html/.test(htaccess));
const notFound = readFileSync(join(src, '404.html'), 'utf8');
const relative404 = [...notFound.matchAll(/\b(?:src|href)="([^"]+)"/g)].map((m) => m[1])
  .filter((r) => !r.startsWith('/') && !r.startsWith('https://'));
check('S-23', '404.html uses absolute paths (it is served at any URL)', relative404.length === 0, relative404.join(', '));

// 13. Cache-busting: every CSS/JS link carries the same ?v= (bump it on every deploy)
const assetLinks = [...html.matchAll(/\b(?:href|src)="((?:css|js)\/[^"]+)"/g)].map((m) => m[1]);
const versions = new Set(assetLinks.map((u) => (u.match(/\?v=([^"&]+)/) || [])[1]));
check('S-24', `CSS/JS links carry one ?v= version (${[...versions].join(', ')})`, versions.size === 1 && !versions.has(undefined));

// 14. The menu breakpoint is written once in CSS and once in app.js: they must agree
const appJs = readFileSync(join(src, 'js/app.js'), 'utf8');
const cssBp = Number((cssText.match(/@media \(max-width: (\d+)px\) \{\s*:root \{ --pad/) || [])[1]);
const jsBp = Number((appJs.match(/DESKTOP_QUERY = '\(min-width: (\d+)px\)'/) || [])[1]);
check('S-25', `menu breakpoint matches in CSS and JS (${cssBp} / ${jsBp})`, cssBp > 0 && jsBp === cssBp + 1);

console.log(`\n${failed ? failed + ' check(s) failed' : 'All checks passed'}`);
process.exit(failed ? 1 : 0);
