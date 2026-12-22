// node tests/museum.test.js: every exhibit can be walked to, however many there are,
// by you and by the visitors.
const assert = require('assert');
const { buildMap, isFree, REACH, frameOn, buildNodes, nearestNode, findPath } = require('../game/game.js');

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
  for (const [x, y] of spots) assert(x > 0 && x < map.w && y > 2 && y < map.h - 1, 'walked out of the museum');

  /* Wherever you stand, the screen is on you and shows no more dark than it has to. */
  for (const [w, h] of [[26.7, 15], [30, 16.7], [31.6, 14.6], [20, 12]]) for (const [x, y] of spots) {
    const c = frameOn(map, x, y, w, h);
    assert(Math.abs(x - c.x) < w / 2 - 1 && y - c.y < h / 2 && c.y - y < h / 2 - 1.5, 'you walked off the screen');
    if (w < map.w) assert(c.x - w / 2 >= -3 && c.x + w / 2 <= map.w + 3, 'too much dark at the side');
    assert(c.y - h / 2 >= -1 && c.y + h / 2 <= map.h + 0.75, 'too much dark above or below');
    if (h > 15.5) assert(c.y - h / 2 < 1 && c.y + h / 2 > 15.5, 'a wall is cut off');
  }

  const nodes = buildNodes(map);
  const from = nearestNode(nodes, map.spawn.x, map.spawn.y);
  for (const g of goals) for (const side of [-1, 1]) {
    const to = nearestNode(nodes, g.useX + side, g.useY);
    const path = findPath(map, nodes, from, to);
    assert(to === from || path[path.length - 1] === to, 'a visitor has no way there');
    path.reduce((a, b) => { assert(Math.hypot(a.x - b.x, a.y - b.y) < 1.5, 'a visitor skipped a tile'); return b; }, from);
  }
}
console.log('museum map ok');
