#!/usr/bin/env node
// Run Hugo with the native Dart Sass from sass-embedded first on PATH.
//
// npm also installs the pure-JS `sass` package (an optional dependency of
// sass-embedded's fallback packages), and its bin can win the
// node_modules/.bin/sass link. That build cannot run `sass --embedded`, which
// Hugo requires, so we point Hugo at the platform package's executable instead.
'use strict';

const { spawnSync } = require('child_process');
const path = require('path');

function nativeSassDir() {
  const entry = require.resolve('sass-embedded');
  const { compilerModule } = require(path.join(path.dirname(entry), 'src', 'compiler-module.js'));
  const launcher = `${compilerModule}/dart-sass/sass${process.platform === 'win32' ? '.bat' : ''}`;
  try {
    return path.dirname(require.resolve(launcher));
  } catch (e) {
    console.error(`Native Dart Sass (${compilerModule}) is not installed. Run "npm ci".`);
    process.exit(1);
  }
}

const env = { ...process.env };
const pathKey = Object.keys(env).find((k) => k.toUpperCase() === 'PATH') || 'PATH';
env[pathKey] = nativeSassDir() + path.delimiter + (env[pathKey] || '');

const result = spawnSync('hugo', process.argv.slice(2), { stdio: 'inherit', env });
if (result.error) {
  console.error(result.error.code === 'ENOENT' ? 'hugo was not found on PATH.' : result.error.message);
  process.exit(1);
}
process.exit(result.status === null ? 1 : result.status);
