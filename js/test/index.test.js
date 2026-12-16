import assert from 'node:assert/strict';
import { execFileSync, spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import * as m from '../src/index.js';

const cases = JSON.parse(readFileSync(new URL('../../test-cases.json', import.meta.url)));
const cli = new URL('../src/cli.js', import.meta.url).pathname;
for (const [i, c] of cases.entries()) {
  test(`${c.fn} #${i + 1}`, () => {
    const result = (c.pick ?? []).reduce((o, k) => o[k], m[c.fn](c.in));
    assert.deepEqual(result, c.out);
  });
}
test('rejects bad input', () => {
  assert.throws(() => m.youtubeEarnings({ views: -1 }), RangeError);
  assert.throws(() => m.youtubeEarnings({ views: 1, niche: 'nope' }), RangeError);
  assert.throws(() => m.youtubeEligibility({ subscribers: 'abc' }), RangeError);
});
test('command line', () => {
  const run = (...args) => JSON.parse(execFileSync('node', [cli, ...args]));
  assert.equal(run('youtube-earnings', '--views', '250000').high, 1000);
  assert.equal(run('youtube-earnings', '--views', '100000', '--niche', 'finance', '--mixed-audience').low, 210);
  assert.equal(run('tiktok-check', '--followers', '10000', '--views-30-days', '100000').canApply, true);
  assert.equal(spawnSync('node', [cli, 'nope']).status, 1);
  assert.equal(spawnSync('node', [cli, 'youtube-earnings', '--views', 'abc']).status, 1);
});
