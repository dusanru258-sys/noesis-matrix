import { build } from 'esbuild';
import { resolve } from 'node:path';

// Bundle the shipped, pinned Three.js sources to avoid serial module downloads
// over a temporary public tunnel. The generated file is shipped with the demo.
await build({
  entryPoints: ['public/rpg/noesis/app.js'],
  outfile: 'public/rpg/noesis/demo.bundle.js',
  bundle: true,
  minify: true,
  charset: 'ascii',
  format: 'esm',
  target: 'es2022',
  alias: {
    'three/addons': resolve('public/rpg/noesis/vendor/addons'),
    three: resolve('public/rpg/noesis/vendor/three.module.min.js'),
  },
  logLevel: 'info',
});
