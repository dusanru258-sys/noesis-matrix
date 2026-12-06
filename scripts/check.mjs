import { readdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { spawnSync } from 'node:child_process';

async function files(dir) {
  const list = await readdir(dir, { withFileTypes: true });
  return (await Promise.all(list.filter(e => !['vendor', 'katex'].includes(e.name)).map(e => e.isDirectory() ? files(join(dir, e.name)) : [join(dir, e.name)]))).flat();
}
const paths = (await Promise.all(['public', 'scripts', 'tests'].map(files))).flat();
for (const path of paths.filter(p => /\.(m?js)$/.test(p))) {
  const result = spawnSync(process.execPath, ['--check', path], { encoding: 'utf8' });
  if (result.status) throw new Error(result.stderr);
}
const html = await readFile('public/rpg/noesis/index.html', 'utf8');
const ids = [...html.matchAll(/\bid="([^"]+)"/g)].map(m => m[1]);
if (new Set(ids).size !== ids.length) throw new Error('Duplicate HTML IDs.');
const app = await readFile('public/rpg/noesis/app.js', 'utf8');
for (const [, id] of app.matchAll(/document\.getElementById\(['"]([^'"]+)['"]\)/g)) {
  if (!ids.includes(id)) throw new Error('Missing element: ' + id);
}
console.log('JavaScript syntax and game element IDs passed.');
