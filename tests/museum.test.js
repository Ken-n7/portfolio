// node tests/museum.test.js: every exhibit can be walked to, however many there are.
const assert = require('assert');
const { buildMap, isFree, REACH } = require('../game/game.js');

for (const [main, side] of [[6, 7], [1, 1], [0, 3], [5, 12], [20, 2]]) {
  const map = buildMap(main, side);
  const key = (x, y) => `${x},${y}`;
  const step = 0.25;
  const start = [map.spawn.x / step, map.spawn.y / step].map(Math.round);
  assert(isFree(map, start[0] * step, start[1] * step), 'spawn is blocked');
  const seen = new Set([key(...start)]);
  const queue = [start];
  while (queue.length) {
    const [x, y] = queue.pop();
    for (const [nx, ny] of [[x + 1, y], [x - 1, y], [x, y + 1], [x, y - 1]]) {
      if (seen.has(key(nx, ny)) || !isFree(map, nx * step, ny * step)) continue;
      seen.add(key(nx, ny));
      queue.push([nx, ny]);
    }
  }
  const spots = [...seen].map((k) => k.split(',').map((n) => n * step));
  const goals = [...map.slots.flat(), { useX: map.ken.x, useY: map.ken.y + 0.6 }];
  assert.strictEqual(map.slots.flat().length, main + side);
  for (const g of goals) {
    assert(spots.some(([x, y]) => Math.hypot(x - g.useX, y - g.useY) < REACH / 2), `can't reach ${JSON.stringify(g)}`);
  }
  for (const [x, y] of spots) assert(x > 0 && x < map.w && y > 2.9 && y < map.h - 1, 'walked out of the museum');
}
console.log('museum map ok');
