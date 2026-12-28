'use strict';
// Unprivileged test data from the canonical Framework package; no run-block execution.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const {spawnSync} = require('node:child_process');

function digest(value) { return crypto.createHash('sha256').update(value).digest('hex'); }

function materialize({workflow, job, step, expected, parent, sourceRoots}) {
  if (!path.isAbsolute(parent) || fs.realpathSync(parent) !== parent
      || !Array.isArray(sourceRoots) || sourceRoots.length === 0) throw new Error('test payload roots must be explicit canonical paths');
  for (const root of sourceRoots) {
    if (!path.isAbsolute(root) || fs.realpathSync(root) !== root
        || parent === root || parent.startsWith(root + path.sep) || root.startsWith(parent + path.sep)) {
      throw new Error('test payload parent overlaps a declared source root');
    }
  }
  for (let current = parent;; current = path.dirname(current)) {
    const info = fs.lstatSync(current);
    const stickyRoot = info.uid === 0 && Boolean(info.mode & 0o1000);
    if (!info.isDirectory() || info.isSymbolicLink() || ![0, process.getuid()].includes(info.uid)
        || ((info.mode & 0o022) && !stickyRoot)) throw new Error('test payload ancestry permits untrusted writes');
    if (path.dirname(current) === current) break;
  }
  if (fs.statSync(parent).uid !== process.getuid()) throw new Error('test payload parent must be user-owned');
  const framework = path.resolve(__dirname, '../..');
  const env = {
    PATH: process.env.PATH || '/usr/bin:/bin',
    HOME: process.env.HOME || parent,
    PYTHONPATH: framework,
    PYTHONNOUSERSITE: '1', PYTHONSAFEPATH: '1', PYTHONDONTWRITEBYTECODE: '1',
  };
  const result = spawnSync(process.env.PYTHON || 'python3', [
    '-P', '-m', 'modsecurity_test_framework.workflow_payloads',
    '--workflow', workflow, '--job', job, '--step', step,
  ], {env, cwd: parent, encoding: 'utf8', timeout: 10000, maxBuffer: 2 * 1024 * 1024});
  if (result.status !== 0 || result.error) throw new Error('canonical workflow literal extraction failed');
  const files = JSON.parse(result.stdout);
  if (!files || typeof files !== 'object' || Array.isArray(files)
      || JSON.stringify(Object.keys(files).sort()) !== JSON.stringify(Object.keys(expected).sort())) throw new Error('test payload inventory differs');
  for (const [name, value] of Object.entries(files)) {
    if (typeof value !== 'string' || typeof expected[name] !== 'string'
        || !/^[a-f0-9]{64}$/.test(expected[name]) || digest(Buffer.from(value, 'utf8')) !== expected[name]
        || path.posix.isAbsolute(name) || name.includes('\\')
        || name.split('/').some(part => ['', '.', '..', '.git'].includes(part))) throw new Error('test payload identity or path differs');
  }
  const root = fs.mkdtempSync(path.join(parent, 'workflow-payload-'));
  fs.chmodSync(root, 0o700);
  try {
    for (const [name, value] of Object.entries(files)) {
      const file = path.join(root, ...name.split('/'));
      fs.mkdirSync(path.dirname(file), {recursive: true, mode: 0o700});
      const fd = fs.openSync(file, fs.constants.O_WRONLY | fs.constants.O_CREAT | fs.constants.O_EXCL | fs.constants.O_NOFOLLOW, 0o600);
      try { fs.writeFileSync(fd, value); } finally { fs.closeSync(fd); }
    }
  } catch (error) {
    fs.rmSync(root, {recursive: true, force: true});
    throw error;
  }
  return {root, path(name) {
    if (!Object.hasOwn(expected, name)) throw new Error('test payload was not declared');
    const file = path.join(root, ...name.split('/'));
    const info = fs.lstatSync(file);
    if (!info.isFile() || info.isSymbolicLink() || info.nlink !== 1 || info.uid !== process.getuid()
        || (info.mode & 0o077) || digest(fs.readFileSync(file)) !== expected[name]) throw new Error('test payload changed');
    return file;
  }, close() { fs.rmSync(root, {recursive: true, force: true}); }};
}
module.exports = {materialize};
