/* Game mode: the builds as a walk-through museum. Plain canvas, no engine.
   Exhibits are read from the project cards on the page, so adding a card adds
   an exhibit and nothing here needs to change.
   Art is drawn by build_atlas.py. */

(function () {
  'use strict';

  var T = 16;            // one tile, in art pixels
  var ROWS = 16;
  var LOBBY_W = 13;
  var GAP = 12;          // wall, ten tiles of hallway, wall: long enough that the next room is out of sight
  var DOOR = [6, 7, 8, 9, 10];     // the rows a hallway runs along

  /* Three rooms in the dark, joined by corridors: a lobby with a hall either
     side, each two exhibits deep and as long as it needs to be. Everything is
     in tiles. Room 0 is the lobby, 1 and 2 the halls. */
  function buildMap(mainCount, sideCount) {
    var cols = [mainCount, sideCount].map(function (n) { return Math.max(1, Math.ceil(n / 2)); });
    var left = { x: 2, y: 2, w: cols[0] * 5 + 1, h: 12 };
    var lobby = { x: left.x + left.w + GAP, y: 3, w: LOBBY_W, h: 10 };
    var right = { x: lobby.x + lobby.w + GAP, y: 2, w: cols[1] * 5 + 1, h: 12 };
    var rooms = [lobby, left, right];
    var w = right.x + right.w + 2;
    var floor = new Uint8Array(w * ROWS);
    var gates = [];

    rooms.forEach(function (r) {
      for (var y = 0; y < r.h; y++) for (var x = 0; x < r.w; x++) {
        /* The lobby's corners step inwards. */
        if (r === lobby && Math.min(x, r.w - 1 - x) + Math.min(y, r.h - 1 - y) < 2) continue;
        floor[(r.y + y) * w + r.x + x] = 1;
      }
    });
    [lobby.x - GAP, lobby.x + lobby.w].forEach(function (from) {
      DOOR.forEach(function (y) {
        for (var x = from; x < from + GAP; x++) floor[y * w + x] = 1;
      });
    });
    var doors = [lobby.x - GAP, lobby.x - 1, lobby.x + lobby.w, lobby.x + lobby.w + GAP - 1].map(function (x) { return { x: x, up: 1 }; });
    /* Two doors that stay shut. Somewhere for the next idea to go. */
    [5, 6, 7].forEach(function (x) {
      gates.push({ x: lobby.x + x, y: lobby.y - 1, shut: true }, { x: lobby.x + x, y: lobby.y + lobby.h, shut: true });
    });

    var blocks = [];     // furniture you can't walk through
    var props = [];      // standing on the floor; x is the left edge, y the foot
    var slots = [mainCount, sideCount].map(function (count, side) {
      var room = rooms[side + 1], list = [];
      for (var i = 0; i < count; i++) {
        var short = i < cols[side] ? 0 : (cols[side] * 2 - count) * 2.5;   // centre a second row that isn't full
        var x = room.x + 1.5 + short + (i % cols[side]) * 5, y = room.y + (i < cols[side] ? 0.5 : 6.7);
        list.push({ x: x, y: y, useX: x + 1.5, useY: y + 3.4 });
        blocks.push({ x: x, y: y + 1.5, w: 3, h: 1 });
      }
      /* One fire in each far corner. The builds are the light in here. */
      [0.1, room.w - 1.1].forEach(function (x) { props.push({ kind: 'brazier', x: room.x + x, y: room.y + 2.4 }); });
      return list;
    });

    var mid = lobby.x + lobby.w / 2, end = lobby.x + lobby.w;
    props.push(
      { kind: 'brazier', x: mid - 2, y: 5 }, { kind: 'brazier', x: mid + 1, y: 5 },
      { kind: 'brazier', x: lobby.x + 2.1, y: 12.4 }, { kind: 'brazier', x: end - 3.1, y: 12.4 },
      { kind: 'statue', x: lobby.x + 0.2, y: 11.6 }, { kind: 'statue', x: end - 1.2, y: 11.6 },
      { kind: 'crate', x: left.x + 0.1, y: 13.8 }, { kind: 'crate', x: left.x + 0.1, y: 12.8 },
      { kind: 'plant', x: left.x + 1.3, y: 13.8 },
      { kind: 'chest', x: right.x + right.w - 1.5, y: 13.8 }, { kind: 'plant', x: right.x + 0.1, y: 13.8 });
    props.forEach(function (p) { blocks.push({ x: p.x + 0.05, y: p.y - 0.75, w: 0.9, h: 0.7 }); });
    var ken = { x: mid, y: 6.2 };
    blocks.push({ x: ken.x - 0.5, y: ken.y - 0.6, w: 1, h: 1.5 });
    var posts = [{ x: lobby.x + 0.6, y: 6.4 }, { x: end - 4.1, y: 6.4 }];
    posts.forEach(function (p) { blocks.push({ x: p.x + 1.55, y: p.y - 0.4, w: 0.4, h: 0.4 }); });

    return { w: w, h: ROWS, floor: floor, rooms: rooms, gates: gates, doors: doors, slots: slots, blocks: blocks,
             props: props, posts: posts, ken: ken, spawn: { x: mid, y: 9.4 } };
  }

  /* Can someone standing with their feet at (x, y) be there? */
  function isFree(map, x, y) {
    var l = x - 0.3, r = x + 0.3, t = y - 0.35, b = y;
    /* Walls have a face as well as a top, so keep clear of that too. */
    var inside = [[l, y - 0.6], [r, y - 0.6], [l, b - 0.05], [r, b - 0.05]].every(function (p) {
      return map.floor[Math.floor(p[1]) * map.w + Math.floor(p[0])];
    });
    return !!inside && !map.blocks.some(function (k) {
      return r > k.x && l < k.x + k.w && b > k.y && t < k.y + k.h;
    });
  }

  var REACH = 1.7;       // how close, in tiles, before you can interact

  /* Visitors walk tile to tile. A node is where you'd stand in a tile, and
     exists only if there is room to. */
  function buildNodes(map) {
    var nodes = {};
    for (var y = 0; y < map.h; y++) for (var x = 0; x < map.w; x++) {
      if (isFree(map, x + 0.5, y + 0.85)) nodes[y * map.w + x] = { x: x + 0.5, y: y + 0.85, id: y * map.w + x };
    }
    /* Keep what can be reached from the door you came in by. */
    var reached = {}, queue = [nearestNode(nodes, map.spawn.x, map.spawn.y).id];
    while (queue.length) {
      var id = queue.pop();
      if (reached[id] || !nodes[id]) continue;
      reached[id] = nodes[id];
      queue.push(id + 1, id - 1, id + map.w, id - map.w);
    }
    return reached;
  }

  function nearestNode(nodes, x, y) {
    var best = null, far = Infinity;
    Object.keys(nodes).forEach(function (k) {
      var d = Math.hypot(nodes[k].x - x, nodes[k].y - y);
      if (d < far) { far = d; best = nodes[k]; }
    });
    return best;
  }

  /* Breadth first, corners cut only where both sides are clear. */
  function findPath(map, nodes, from, to) {
    var W = map.w, cameFrom = {}, queue = [from.id];
    cameFrom[from.id] = -1;
    while (queue.length) {
      var id = queue.shift();
      if (id === to.id) break;
      [1, -1, W, -W, W + 1, W - 1, 1 - W, -W - 1].forEach(function (step, i) {
        var next = id + step;
        if (!nodes[next] || next in cameFrom) return;
        if (i > 3) {
          var dx = nodes[next].x > nodes[id].x ? 1 : -1;
          if (!nodes[id + dx] || !nodes[next - dx]) return;
        }
        cameFrom[next] = id;
        queue.push(next);
      });
    }
    var path = [], at = to.id;
    if (!(at in cameFrom)) return path;
    while (at !== -1 && at !== from.id) { path.unshift(nodes[at]); at = cameFrom[at]; }
    return path;
  }

  if (typeof module !== 'undefined') {       // tests/museum.test.js
    module.exports = { buildMap: buildMap, isFree: isFree, REACH: REACH, buildNodes: buildNodes, nearestNode: nearestNode, findPath: findPath };
    return;
  }

  /* ---- Everything below needs a browser ------------------------------- */

  var ATLAS = {          // mirrors build_atlas.py: x, y, width, height
    gateShut: [0, 48, 16, 16], gateOpen: [16, 48, 16, 16], crate: [32, 48, 16, 24], brazier: [48, 48, 16, 24],
    flame: [64, 48, 12, 16], plant: [112, 48, 16, 24], statue: [128, 48, 16, 32], chest: [144, 48, 20, 16],
    skull: [164, 48, 16, 10], stand: [128, 128, 48, 40],
    player: [0, 80, 28, 28], ken: [28, 80, 28, 28], painting: [56, 80, 28, 28], mummy: [84, 80, 28, 28], frog: [112, 80, 28, 28],
    robot: [140, 80, 28, 28], catSit: [0, 108, 18, 18], catRun: [18, 108, 22, 16], goose: [40, 108, 18, 18],
    slime: [58, 108, 24, 18], ghost: [130, 108, 18, 18],
    girl: [0, 192, 28, 28], ranger: [28, 192, 28, 28], skeleton: [56, 192, 28, 28], doctor: [84, 192, 28, 28], cactus: [112, 192, 28, 28],
    mushroom: [140, 192, 28, 28], fox: [168, 192, 28, 28], vampire: [196, 192, 28, 28], astronaut: [224, 192, 28, 28],
    dwarf: [0, 220, 28, 28], witch: [28, 220, 28, 28], moth: [56, 220, 28, 28]
  };
  /* How each body gets about. `pace` is tiles per second and `stride` scales the
     step; walkers' feet are timed so they don't slide on the floor. `hop` means
     it only travels in the air. */
  var KIND = {
    player: { stride: 1, rate: 2.5 }, ken: { stride: 0.7, pace: 2 }, painting: { stride: 0.65, pace: 2.3 },
    mummy: { stride: 0.5, pace: 1.5 }, robot: { stride: 0.55, pace: 1.9 }, goose: { stride: 0.45, pace: 1.7 },
    frog: { hop: { every: 0.56, from: 0.2, high: 9 }, pace: 3 }, slime: { hop: { every: 0.7, from: 0.25, high: 7 }, pace: 2.2 },
    ghost: { pace: 1.5 }, cat: { pace: 2.8 }, moth: { stride: 0.7, pace: 2.3 }, girl: { stride: 0.8, pace: 2.8 }, ranger: { stride: 0.85, pace: 3 },
    skeleton: { stride: 0.75, pace: 2.4 }, doctor: { stride: 0.6, pace: 1.8 }, cactus: { stride: 0.5, pace: 1.6 },
    mushroom: { hop: { every: 0.5, from: 0.2, high: 4 }, pace: 1.7 }, fox: { stride: 0.85, pace: 3.2 }, vampire: { stride: 0.65, pace: 2 },
    astronaut: { hop: { every: 0.95, from: 0.2, high: 8 }, pace: 1.8 }, dwarf: { stride: 0.5, pace: 1.8 }, witch: { stride: 0.6, pace: 2.1 }
  };
  Object.keys(KIND).forEach(function (n) { var k = KIND[n]; if (k.stride && !k.rate) k.rate = k.pace * T / (24 * k.stride); });
  /* One run cycle in eight held frames, near foot first; the far foot is four
     behind. Planted, a foot slides back under the body; in the air it swings
     forward. The body is lowest as a foot lands and the head dips after it. */
  var GAIT = { x: [7, 4, 1, -2, -5, -5, -1, 4], lift: [0, 0, 0, 0, 0, 2, 3, 2], bob: [0, -1, -2, -1], dip: [1, 0, 0, 0] };
  /* Everyone who might be in tonight. Only a handful are at any one time. */
  var POOL = [
    { kind: 'painting', name: 'Mags', lines: ['I got tired of hanging around.', 'That cat keeps judging me.'] },
    { kind: 'mummy', name: 'Old Bert', lines: ['In my day everything was one PHP file.', 'Mind the slime. It does not mind you.'] },
    { kind: 'frog', name: 'Tad', lines: ['Are the fireflies free?', "I'm not lost. I'm exploring."] },
    { kind: 'robot', name: 'Bolt', lines: ['Beep. The screens wake up when you get close.', 'Beep. The email address works. I checked.'] },
    { kind: 'moth', name: 'Sir Flutter', lines: ['So many lights. So little time.', 'I am not staring at the torch. You are.'] },
    { kind: 'girl', name: 'Rhea', lines: ['I came for the final boss. It is just Ken.', 'Nice doors. Pointy.'] },
    { kind: 'ranger', name: 'Fen', lines: ['I tracked a bug all the way here.', 'Quiet. You will scare the duck.'] },
    { kind: 'skeleton', name: 'Boney', lines: ['Best holiday I have had since I died.', 'Say cheese. I cannot.'] },
    { kind: 'doctor', name: 'Dr. Beak', lines: ['Have you tried turning it off and on again?', 'Your code looks pale.'] },
    { kind: 'cactus', name: 'Prickly Pete', lines: ['Free hugs. No? Every time.', 'This museum is not big enough for the two of us.'] },
    { kind: 'mushroom', name: 'Elder Cap', lines: ['I am told I am a fun guy.', 'It is nice and damp in here.'] },
    { kind: 'fox', name: 'Vix', lines: ['Just looking. Honest.', 'This bag? Snacks.'] },
    { kind: 'vampire', name: 'Count Merge', lines: ['I only commit at night.', 'Is that garlic or a semicolon?'] },
    { kind: 'astronaut', name: 'Major Tab', lines: ['One small step. Mind the cat.', 'Signal is better in here than in orbit.'] },
    { kind: 'dwarf', name: 'Brokk', lines: ['Good stonework. Bit dark.', 'Who built these doors? I have notes.'] },
    { kind: 'witch', name: 'Hazel', lines: ['The hat came with the job.', 'I was told there would be potions.'] },
    { kind: 'goose', name: 'Duck', pet: true, lines: ['Quack.', 'QUACK.'] },
    { kind: 'slime', name: 'Slime', pet: true, lines: ['Blub.', '...blub?'] },
    { kind: 'ghost', name: 'Ghost', pet: true, lines: ['Boo. Sorry. Force of habit.', 'I was here before the doors.'] }
  ];
  var PARTY = 7;
  /* What the engine adds to a sprite: parts that swing, and eyes that shut.
     Blinks are x, y, width, height and the lid's colour, in the sprite's cell. */
  var LOOK = {
    moth: { blink: [[12, 15, 3, 3, '#1a1328'], [18, 15, 3, 3, '#1a1328']], front: function (who, dy, lean) {
      feeler(who, -2 + lean, -23 + dy, -1); feeler(who, 3 + lean, -23 + dy, 1);
    } },
    ken: { front: function (who, dy, lean) {             // a glint runs along the visor
      var at = Math.floor(clock * 16) % 60;
      if (at < 11) rect('#eaffff', at - 4 + lean, -15 + dy, 1, 3);
    } },
    painting: { blink: [[13, 16, 1, 2, '#f0c8a0'], [17, 16, 1, 2, '#f0c8a0']] },
    mummy: { blink: [[18, 17, 4, 2, '#2a2030'], [11, 16, 4, 3, '#b8a27e']], behind: function (who, dy) {
      streamer(who, [-7, -9 + dy], 8, '#eee2c2', '#b8a27e', 2, 2);
    } },
    frog: { blink: [[7, 9, 4, 4, '#62a83f'], [19, 9, 4, 4, '#62a83f']] },
    robot: { blink: [[12, 14, 2, 2, '#15303b'], [18, 14, 2, 2, '#15303b']] },
    player: { blink: [[12, 15, 2, 2, '#f3c7a0'], [19, 15, 2, 2, '#f3c7a0']] },
    girl: { blink: [[12, 15, 2, 2, '#f7d0b0'], [19, 15, 2, 2, '#f7d0b0']], behind: function (who, dy) {
      streamer(who, [-10, -15 + dy], 7, '#d8383f', '#96233a', 3, 1);
    } },
    ranger: { blink: [[12, 15, 2, 2, '#c07c4e'], [19, 15, 2, 2, '#c07c4e']] },
    skeleton: { blink: [[12, 14, 1, 1, '#2a2030'], [20, 14, 1, 1, '#2a2030']] },
    doctor: { blink: [[10, 14, 3, 2, '#d9c29a'], [16, 14, 2, 2, '#d9c29a']] },
    cactus: { blink: [[10, 15, 2, 1, '#4f9e4a'], [17, 15, 2, 1, '#4f9e4a']] },
    mushroom: { blink: [[9, 16, 1, 2, '#f0cfa4'], [17, 16, 1, 2, '#f0cfa4']] },
    fox: { blink: [[9, 12, 2, 2, '#2a1d2b'], [17, 12, 2, 2, '#2a1d2b']], behind: function (who, dy) {
      streamer(who, [-8, -6 + dy], 13, '#ee7f33', '#a84a28', 4, 3, '#fff4e0');
    } },
    vampire: { blink: [[13, 16, 1, 2, '#dfd3ea'], [19, 16, 1, 2, '#dfd3ea']] },
    dwarf: { blink: [[11, 15, 1, 2, '#e8ac80'], [18, 15, 1, 2, '#e8ac80']] },
    witch: { blink: [[18, 17, 1, 2, '#fadcc0']] }
  };
  /* What goes in a thought bubble, 5x5. */
  var EMOTE = {
    love: ['#e8413c', '.#.#.#####.###...#..'], wow: ['#c77a22', '..#....#....#.......#..'],
    hm: ['#40558f', '.###....#...#.........#..'], tune: ['#4c2b8c', '..##...#.#..#...##...##...']
  };
  var NEON = ['#e0444f', '#8b68ff', '#4fc4cc'];
  var INK = '#0b0a10';
  var SPEED = 6.6;       // tiles per second
  var KEYS = { ArrowUp: 'up', KeyW: 'up', ArrowDown: 'down', KeyS: 'down',
               ArrowLeft: 'left', KeyA: 'left', ArrowRight: 'right', KeyD: 'right' };

  var root, canvas, ctx, screen, prompt, promptText, banner, bars, rooms, act, stick, knob, talk;
  var atlas, map, ground, glow, ring, things, signs, halls;
  var player, cat, glint, near, room, seen = {}, held = {}, joy = { id: null, x: 0, y: 0 };
  var view = null, dust = [], puff = 0, rope = [], crowd = [], flies = [], nodes, speech = null, sayBox;
  var demo = false, pointer = null, page = null;       // the hero on the page is this same museum, playing itself
  var visited = {};
  var running = false, calm = false, frame = 0, last = 0, clock = 0, scale = 4, dpr = 1, bannerTimer = 0;

  function sectionInfo(id) {
    var el = document.getElementById(id);
    return {
      name: el.getAttribute('aria-label'),
      note: el.previousElementSibling.querySelector('.cue-note').textContent,
      cards: Array.prototype.slice.call(el.querySelectorAll('.project'))
    };
  }

  function build() {
    root = document.createElement('div');
    root.className = 'game';
    root.hidden = true;
    root.innerHTML =
      '<canvas class="game-view" tabindex="0" role="application" aria-label="Museum of builds. Move with the arrow keys or WASD and press E to interact. Every build is also listed in site mode."></canvas>' +
      '<dl class="game-bars">' + ['heart', 'shield', 'gem'].map(function (k) {
        return '<div class="bar-' + k + '"><dt></dt><dd></dd></div>';
      }).join('') + '</dl>' +
      '<div class="game-side"><button type="button" class="btn game-exit">Site mode</button>' +
      '<div class="game-map" aria-hidden="true"><i></i><i></i><i></i></div></div>' +
      '<div class="game-banner" aria-live="polite"><strong></strong><span></span></div>' +
      '<p class="game-prompt" aria-live="polite" hidden><kbd>E</kbd><span></span></p>' +
      '<p class="game-say" aria-live="polite" hidden></p>' +
      '<div class="game-stick" aria-hidden="true"><i></i></div>' +
      '<button type="button" class="game-act" aria-label="Look" disabled><i></i></button>' +
      '<dialog class="game-talk" aria-labelledby="talk-name"><div class="talk-face" aria-hidden="true"></div>' +
      '<div class="talk-body"><h2 id="talk-name">Ken</h2><p>Hey, welcome in. Main Quests are through the left door, Side Quests through the right. If something here gives you an idea, message me.</p>' +
      '<div class="talk-links"></div><button type="button" class="btn btn-ghost talk-bye">Keep exploring</button></div></dialog>';
    document.body.appendChild(root);

    var $ = function (s) { return root.querySelector(s); };
    canvas = screen = $('.game-view'); ctx = canvas.getContext('2d');
    sayBox = $('.game-say'); prompt = $('.game-prompt'); promptText = $('.game-prompt span');
    banner = $('.game-banner'); bars = root.querySelectorAll('.game-bars div');
    rooms = root.querySelectorAll('.game-map i');
    act = $('.game-act'); stick = $('.game-stick'); knob = $('.game-stick i'); talk = $('.game-talk');
    /* The page already has these links; copy them so there is one place to edit. */
    ['.contact-actions .btn-primary', '.hero-socials'].forEach(function (s) {
      $('.talk-links').appendChild(document.querySelector(s).cloneNode(true));
    });

    halls = [sectionInfo('work'), sectionInfo('side-quests')];
    signs = [{ name: 'Lobby', note: 'Talk to Ken, or pick a door' }].concat(halls);
    map = buildMap(halls[0].cards.length, halls[1].cards.length);
    things = [{ x: map.ken.x, y: map.ken.y + 0.6, label: 'Talk to Ken', verb: 'Talk',
                id: 'ken', top: map.ken.y - 2.1, use: function () { seen.ken = true; talk.showModal(); } }];
    halls.forEach(function (hall, h) {
      hall.cards.forEach(function (card, i) {
        var slot = map.slots[h][i], img = new Image();
        var name = card.querySelector('.project-name').textContent.trim();
        var thing = { x: slot.useX, y: slot.useY, top: slot.y, slot: slot, label: name, verb: 'Look', id: card.id, art: null, on: 0,
                      tint: 'hsl(' + card.style.getPropertyValue('--theme-color').replace(/\d+%$/, '55%') + ')',
                      use: function () { seen[card.id] = true; card.querySelector('.project-open').click(); } };
        img.onload = function () { thing.art = shrink(img); };
        thing.load = function () { img.src = card.querySelector('.project-shot img').getAttribute('src'); };
        things.push(thing);
      });
    });

    nodes = buildNodes(map);
    player = being('player', map.spawn.x, map.spawn.y);
    cat = being('cat', player.x - 1.4, player.y + 0.2);
    for (var g = 0; g < PARTY; g++) crowd.push(being('goose', 0, 0));
    crowd.forEach(function (who) {
      things.push({ who: who, verb: 'Talk', id: 'guest', use: function () { speak(who); } });
    });
    gather();
    for (var f = 0; f < 34; f++) {
      var r = map.rooms[f % 3];
      flies.push({ x: r.x + Math.random() * r.w, y: r.y + Math.random() * r.h, a: Math.random() * 6.3, t: Math.random() * 9, home: r });
    }
    glow = makeGlow('255,170,70', 0.26); glint = makeGlow('200,255,110', 0.42); ring = makeRing();
    atlas = new Image();
    atlas.onload = function () { ground = paintGround(); };
    atlas.src = 'game/atlas.png?v=12';
    listen();
  }

  /* Covers are shrunk once, up front, so they read as pictures in the same
     world and the phone isn't resampling thirteen screenshots every frame. */
  function shrink(img) {
    var c = document.createElement('canvas'), g = c.getContext('2d');
    c.width = 176; c.height = 112;
    var k = Math.max(c.width / img.naturalWidth, c.height / img.naturalHeight);
    var w = img.naturalWidth * k, h = img.naturalHeight * k;
    g.imageSmoothingQuality = 'high';
    g.drawImage(img, (c.width - w) / 2, 0, w, h);
    return c;
  }

  function being(kind, x, y) {
    return { kind: kind, x: x, y: y, dir: 1, moving: false, step: Math.random() * 3, path: [], wait: 0, emote: null, emoteFor: 0, flow: 0, odd: Math.random() * 3 };
  }

  function makeGlow(rgb, strength) {
    var c = document.createElement('canvas'), g = c.getContext('2d');
    c.width = c.height = 128;
    var r = g.createRadialGradient(64, 64, 4, 64, 64, 64);
    r.addColorStop(0, 'rgba(' + rgb + ',' + strength + ')');
    r.addColorStop(1, 'rgba(' + rgb + ',0)');
    g.fillStyle = r; g.fillRect(0, 0, 128, 128);
    return c;
  }

  /* The ring under whoever you are controlling, drawn pixel by pixel so it
     stays as blocky as everything else. */
  function makeRing() {
    var c = document.createElement('canvas'), g = c.getContext('2d');
    c.width = 24; c.height = 7;
    g.fillStyle = '#4fc97c';
    [[7, 10], [3, 4], [1, 2], [0, 1]].forEach(function (run, y) {     // a quarter, mirrored
      [y, 6 - y].forEach(function (row) {
        g.fillRect(run[0], row, run[1], 1); g.fillRect(24 - run[0] - run[1], row, run[1], 1);
      });
    });
    return c;
  }

  function roomAt(x) {
    var lobby = map.rooms[0];
    return x < lobby.x - GAP / 2 ? 1 : x >= lobby.x + lobby.w + GAP / 2 ? 2 : 0;
  }

  /* The same, but nobody is in a room until they are through its door. */
  function insideAt(x) {
    for (var i = 0; i < 3; i++) if (x > map.rooms[i].x + 0.3 && x < map.rooms[i].x + map.rooms[i].w - 0.3) return i;
    return -1;
  }

  /* Hallways belong to the lobby all the way to the hall's own wall. */
  function themeAt(x) {
    var lobby = map.rooms[0];
    return x <= lobby.x - GAP ? 1 : x >= lobby.x + lobby.w + GAP - 1 ? 2 : 0;
  }

  /* Walls and floor never change, so they are drawn once. */
  function paintGround() {
    var c = document.createElement('canvas'), g = c.getContext('2d');
    c.width = map.w * T; c.height = map.h * T;
    var open = function (x, y) { return x >= 0 && y >= 0 && x < map.w && y < map.h && !!map.floor[y * map.w + x]; };
    var wall = function (x, y) {
      if (open(x, y)) return false;
      for (var j = -1; j < 2; j++) for (var i = -1; i < 2; i++) if (open(x + i, y + j)) return true;
      return false;
    };
    var tile = function (n, x, y, h) { g.drawImage(atlas, n * T, themeAt(x) * T, T, h || T, x * T, y * T, T, h || T); };
    var x, y, n;
    for (y = 0; y < map.h; y++) for (x = 0; x < map.w; x++) {
      if (!open(x, y)) continue;
      /* Mostly plain slabs, with a paler or worn one here and there. */
      n = ((x * 73856093) ^ (y * 19349663)) >>> 3 & 31;
      tile(n < 21 ? 0 : n < 25 ? 3 : n < 28 ? 1 : n < 30 ? 4 : 2, x, y);
    }
    g.fillStyle = 'rgba(5,4,9,0.62)';           // walls throw a deep shadow, down and to the right
    for (y = 0; y < map.h; y++) for (x = 0; x < map.w; x++) {
      if (!open(x, y)) continue;
      if (!open(x, y - 1)) g.fillRect(x * T, y * T + 8, T, 6);
      if (!open(x - 1, y)) g.fillRect(x * T, y * T + (open(x, y - 1) ? 0 : 14), 5, T - (open(x, y - 1) ? 0 : 14));
    }
    for (y = 0; y < map.h; y++) for (x = 0; x < map.w; x++) {
      if (!wall(x, y)) continue;
      var r = map.rooms[0], step = x >= r.x && x < r.x + r.w && y >= r.y && y < r.y + r.h;
      tile(step ? 7 : (x * 7 + y * 3) % 4 ? 5 : 8, x, y);
      if (!wall(x, y + 1)) g.drawImage(atlas, 96, themeAt(x) * T, T, 8, x * T, (y + 1) * T, T, 8);
    }
    map.gates.forEach(function (t) { g.drawImage(atlas, 0, 48, T, T, t.x * T, t.y * T, T, T); });
    /* Lowered, a door is a row of studs you walk over. */
    map.doors.forEach(function (d) { DOOR.forEach(function (y) {
      g.drawImage(atlas, 0, 48, T, T, d.x * T, y * T, T, T);
      g.fillStyle = 'rgba(12,8,4,0.38)'; g.fillRect(d.x * T, y * T, T, T);
    }); });
    [[map.rooms[0].x + 3.4, 10.6], [map.rooms[1].x + map.rooms[1].w / 2, 12.3], [map.rooms[2].x + map.rooms[2].w - 4, 7.4]].forEach(function (p) {
      var a = ATLAS.skull;
      g.drawImage(atlas, a[0], a[1], a[2], a[3], Math.round(p[0] * T), Math.round(p[1] * T), a[2], a[3]);
    });
    return c;
  }

  /* ---- Input ---------------------------------------------------------- */

  function busy() { return !!document.querySelector('dialog[open]'); }

  function interact() {
    if (!near || busy()) return;
    near.use();
    if (busy()) { held = {}; dropStick(); }      // only a dialog stops you; a chat doesn't
  }

  function dropStick() {
    joy.id = null; joy.x = joy.y = 0;
    knob.style.transform = '';
    stick.style.left = stick.style.top = stick.style.bottom = '';
  }

  function listen() {
    window.addEventListener('keydown', function (e) {
      if (!running || busy() || e.ctrlKey || e.metaKey || e.altKey) return;
      if (KEYS[e.code]) { held[KEYS[e.code]] = true; e.preventDefault(); return; }
      if (e.code === 'KeyE' || e.code === 'Space' || e.code === 'Enter') {
        if (e.code !== 'KeyE' && e.target.closest && e.target.closest('button, a')) return;
        e.preventDefault();
        if (!e.repeat) interact();
      }
    });
    window.addEventListener('keyup', function (e) { if (KEYS[e.code]) held[KEYS[e.code]] = false; });
    window.addEventListener('blur', function () { held = {}; dropStick(); });
    window.addEventListener('resize', fit);

    /* The stick appears wherever the thumb lands on the left of the screen. */
    canvas.addEventListener('pointerdown', function (e) {
      if (e.pointerType === 'mouse') { interact(); return; }
      root.classList.add('has-touch');
      if (joy.id !== null || e.clientX > innerWidth * 0.6) return;
      joy.id = e.pointerId; joy.ox = e.clientX; joy.oy = e.clientY;
      canvas.setPointerCapture(e.pointerId);
      stick.style.left = e.clientX - 50 + 'px';
      stick.style.top = e.clientY - 50 + 'px';
      stick.style.bottom = 'auto';
    });
    canvas.addEventListener('pointermove', function (e) {
      if (e.pointerId !== joy.id) return;
      var dx = e.clientX - joy.ox, dy = e.clientY - joy.oy, d = Math.hypot(dx, dy), over = d > 33 ? 1 - 33 / d : 0;
      /* Past the rim the base follows the thumb, so turning back is instant. */
      if (over) {
        joy.ox += dx * over; joy.oy += dy * over;
        stick.style.left = joy.ox - 50 + 'px'; stick.style.top = joy.oy - 50 + 'px';
      }
      dx *= 1 - over; dy *= 1 - over;
      knob.style.transform = 'translate(' + dx + 'px,' + dy + 'px)';
      /* Any real push is full speed. It's a run button, not a throttle. */
      joy.x = d < 7 ? 0 : dx / Math.min(d, 33); joy.y = d < 7 ? 0 : dy / Math.min(d, 33);
    });
    ['pointerup', 'pointercancel'].forEach(function (n) {
      canvas.addEventListener(n, function (e) { if (e.pointerId === joy.id) dropStick(); });
    });

    act.addEventListener('click', interact);
    act.addEventListener('pointerup', function (e) { if (!e.isPrimary) interact(); });    // a second finger gets no click
    root.querySelector('.talk-bye').addEventListener('click', function () { talk.close(); });
    root.querySelector('.game-exit').addEventListener('click', function () {
      history.replaceState(null, '', location.pathname + location.search);
      window.dispatchEvent(new Event('hashchange'));       // script.js stops the game and wakes the page
    });
    [talk, document.getElementById('project-dialog')].forEach(function (d) {
      d.addEventListener('close', function () { if (running) { updateCount(); screen.focus(); } });
    });
  }

  /* ---- Update --------------------------------------------------------- */

  function stepOn(who, moving, dt) {
    if (who.moving !== moving) { who.moving = moving; who.step = 0; }
    if (calm && !moving) { who.step = who.flow = 0; return; }
    who.step += dt;
    who.flow += ((moving ? 1 : 0) - who.flow) * Math.min(1, dt * 7);
  }

  /* Move, sliding along whatever is in the way and round its corners. */
  function walk(dx, dy, dt) {
    var go = SPEED * dt, x = player.x, y = player.y;
    if (dx && isFree(map, x + dx * go, y)) player.x += dx * go;
    else if (dx && Math.abs(dy) < 0.3) slip('y', x + dx * go, y, go);
    x = player.x;
    if (dy && isFree(map, x, y + dy * go)) player.y += dy * go;
    else if (dy && Math.abs(dx) < 0.3) slip('x', x, y + dy * go, go);
  }

  function slip(axis, x, y, go) {
    for (var k = 0.1; k < 0.6; k += 0.1) for (var s = -1; s < 2; s += 2) {
      if (!isFree(map, axis === 'x' ? x + s * k : x, axis === 'y' ? y + s * k : y)) continue;
      var nx = player.x + (axis === 'x' ? s * go : 0), ny = player.y + (axis === 'y' ? s * go : 0);
      if (isFree(map, nx, ny)) { player.x = nx; player.y = ny; }
      return;
    }
  }

  function puffAt(x, y, dx) { if (!calm) dust.push({ x: x, y: y, dx: dx, age: 0 }); }

  function update(dt) {
    if (demo) stroll(player, dt, 3.2);
    else {
      var dx = (held.right ? 1 : 0) - (held.left ? 1 : 0) + joy.x;
      var dy = (held.down ? 1 : 0) - (held.up ? 1 : 0) + joy.y;
      var d = Math.hypot(dx, dy);
      if (d) { dx /= d; dy /= d; }
      if (Math.abs(dx) > 0.05) player.dir = dx < 0 ? -1 : 1;
      if (d && !player.moving) puffAt(player.x - dx * 0.4, player.y, -dx);
      walk(dx, dy, dt);                  // no wind-up and no slide: you stop when you let go
      stepOn(player, !!d, dt);
      puff = d ? puff - dt : 0.2;
      if (puff <= 0) { puff = 0.2;             // one for each foot that lands
        puffAt(player.x - dx * 0.4, player.y - 0.05, -dx); }
    }
    dust = dust.filter(function (p) { return (p.age += dt) < 0.4; });
    swing(dt);

    /* The camera stays close, half a tile behind at a full run. */
    if (!view || calm) view = { x: player.x, y: player.y };
    var ease = demo ? 0 : 1 - Math.exp(-dt * 13);
    view.x += (player.x - view.x) * ease;
    view.y += (player.y - view.y) * ease;

    prowl(dt);
    if (!calm) { crowd.forEach(function (w) { visit(w, dt); if (!demo) recycle(w, dt); }); flies.forEach(function (f) { drift(f, dt); }); }

    var best = REACH, found = null;
    things.forEach(function (t) {
      if (t.who) { t.label = t.who.name; t.x = t.who.x; t.y = t.who.y; t.top = t.y - 2.1; }
      /* Builds win over whoever happens to be standing at them. */
      var far = Math.hypot(t.x - player.x, t.y - player.y) + (t.who ? 0.5 : 0);
      if (far < best) { best = far; found = t; }
    });
    if (speech && (speech.left -= dt) < 0) { speech = null; sayBox.hidden = true; }
    if (demo) found = null;
    if (found !== near) {
      near = found;
      prompt.hidden = !near;
      act.disabled = !near;
      act.setAttribute('aria-label', near ? near.verb : 'Look');
      act.classList.toggle('is-talk', !!near && near.verb === 'Talk');
      prompt.setAttribute('aria-live', player.moving ? 'polite' : 'off');    // announce what you walk up to, not who walks past
      if (near) promptText.textContent = near.label;
    }

    var here = insideAt(player.x);
    if (here !== -1 && here !== room && !demo) {
      room = here;
      [1, 0, 2].forEach(function (r, i) { rooms[i].className = r === room ? 'is-here' : ''; });
      root.style.setProperty('--neon', NEON[room]);
      if (!visited[room]) {                    // a room introduces itself once
        visited[room] = true;
        banner.children[0].textContent = signs[room].name;
        banner.children[1].textContent = signs[room].note;
        banner.classList.add('is-on');
        clearTimeout(bannerTimer);
        bannerTimer = setTimeout(function () { banner.classList.remove('is-on'); }, 2600);
      }
    }
    things.forEach(function (t) { t.watched = false; });
    crowd.forEach(function (w) { if (w.looking && !w.path.length) w.looking.watched = true; });
    /* The museum is closed: a build sleeps until you walk up to it, and stays
       half awake once you've opened it, so the halls light up as you explore.
       Visitors wake whatever they are looking at, too. */
    things.forEach(function (t) {
      if (t.slot) t.on += ((t === near ? 1 : seen[t.id] || t.watched ? 0.7 : 0) - t.on) * (calm ? 1 : Math.min(1, dt * 8));
    });
    /* Doors drop for whoever is coming and spike up again behind them. */
    map.doors.forEach(function (d) {
      var wanted = calm || Math.abs(player.x - d.x - 0.5) < 3.2 || crowd.some(function (w) { return w.kind !== 'ghost' && Math.abs(w.x - d.x - 0.5) < 1.9; }) ? 0 : 1;
      d.up += (wanted - d.up) * Math.min(1, dt * 16);
    });
  }

  /* ---- Everyone else -------------------------------------------------- */

  function pick(list) { return list[Math.floor(Math.random() * list.length)]; }

  /* A fresh handful each time somebody comes in: at least one animal, no doubles. */
  function gather() {
    var deck = POOL.slice().sort(function () { return Math.random() - 0.5; }), pet = deck.filter(function (c) { return c.pet; })[0];
    deck = [pet].concat(deck.filter(function (c) { return c !== pet; }));
    crowd.forEach(function (who, i) {
      become(who, deck[i]);
      var inLobby = i < 4, n = pick(allNodes().filter(function (o) { return (insideAt(o.x) === 0) === inLobby; }));
      who.x = n.x; who.y = n.y; who.wait = i * 0.4;
    });
  }

  function allNodes() { return Object.keys(nodes).map(function (k) { return nodes[k]; }); }

  function become(who, guest) {
    who.kind = guest.kind; who.name = guest.name; who.lines = guest.lines; who.said = 0;
    who.path = []; who.looking = null; who.emoteFor = 0; who.away = 0; who.moving = false; who.step = Math.random() * 3;
  }

  /* Out of sight, out of memory: whoever has been left well behind goes home, and
     somebody new turns up just past the edge of the screen. Seven people can fill
     any number of rooms this way. */
  function recycle(who, dt) {
    var half = canvas.width / scale / T / 2, gone = Math.abs(who.x - view.x) - half;
    who.away = gone > 2 ? who.away + dt : 0;
    if (gone < 5 || who.away < 3) return;
    var spots = allNodes().filter(function (n) { var d = Math.abs(n.x - view.x) - half; return d > 1.5 && d < 9; });
    var here = crowd.map(function (w) { return w.kind; }), next = pick(POOL.filter(function (c) { return here.indexOf(c.kind) < 0; }));
    if (!spots.length || !next) return;
    var n = pick(spots);
    become(who, next); who.x = n.x; who.y = n.y; who.wait = 0;
  }

  function feel(who, emote) { who.emote = emote; who.emoteFor = 1.6; }

  function speak(who) {
    speech = { who: who, left: 3.2 };
    sayBox.textContent = who.lines[who.said++ % who.lines.length];
    sayBox.hidden = false;
    if (who.path.length) who.looking = null;
    who.path = []; who.wait = Math.max(who.wait, 3.4);
    who.dir = player.x < who.x ? -1 : 1;
  }

  /* Follow the path, if there is one. True while walking. */
  function stroll(who, dt, pace) {
    if (who.wait > 0) { who.wait -= dt; stepOn(who, false, dt); return false; }
    if (!who.path.length) { choose(who); stepOn(who, false, dt); return false; }
    var to = who.path[0], dx = to.x - who.x, dy = to.y - who.y, d = Math.hypot(dx, dy), go = pace * dt;
    if (d <= go) {
      who.x = to.x; who.y = to.y; who.path.shift();
      if (!who.path.length) arrive(who);
    } else {
      who.x += dx / d * go; who.y += dy / d * go;
      if (Math.abs(dx) > 0.05) who.dir = dx < 0 ? -1 : 1;
    }
    stepOn(who, true, dt);
    return true;
  }

  /* Somewhere to go next: usually a build, now and then just a wander. */
  function choose(who) {
    var room = roomAt(who.x), builds = things.filter(function (t) { return t.slot; }), goal;
    var here = builds.filter(function (t) { return roomAt(t.x) === room && t !== who.looking; });
    who.looking = null;
    if (demo) goal = pick(Object.keys(nodes).map(function (k) { return nodes[k]; }).filter(function (n) { return n.x > map.rooms[0].x && n.x < map.rooms[0].x + LOBBY_W; }));
    else if (builds.length && Math.random() < 0.7) {
      who.looking = pick(here.length && Math.random() < 0.7 ? here : builds);
      goal = nearestNode(nodes, who.looking.x + (Math.random() < 0.5 ? -1 : 1), who.looking.y);
    } else goal = nodes[pick(Object.keys(nodes))];
    if (who.kind === 'ghost') { who.path = [{ x: goal.x, y: goal.y }]; return; }     // walls are for the living
    who.path = findPath(map, nodes, nearestNode(nodes, who.x, who.y), goal);
  }

  function arrive(who) {
    who.wait = 1.2 + Math.random() * 3.5;
    if (demo && Math.random() < 0.5) feel(who, pick(['love', 'hm', 'tune']));
    if (who.looking) { who.dir = who.looking.x < who.x ? -1 : 1; feel(who, pick(['love', 'wow', 'hm', 'tune'])); }
  }

  function visit(who, dt) {
    who.emoteFor -= dt;
    stroll(who, dt, hopPace(who));
  }

  /* The cat keeps up when you run and minds its own business when you don't. */
  function prowl(dt) {
    var dx = player.x - cat.x, dy = player.y - cat.y, d = Math.hypot(dx, dy);
    cat.emoteFor -= dt;
    /* It gets out from under your feet. */
    if (d < 1.1 && d > 0.01 && isFree(map, cat.x - dx / d * 0.1, cat.y - dy / d * 0.1)) { cat.x -= dx / d * 4 * dt; cat.y -= dy / d * 4 * dt; cat.path = []; cat.wait = Math.max(cat.wait, 0.5); }
    if (d > 1.6 && player.moving || d > 3.2) {
      var go = Math.min(SPEED * 1.15, 2 + (d - 1.2) * 5) * dt;
      cat.x += dx / d * go; cat.y += dy / d * go; cat.path = []; cat.wait = 1 + Math.random() * 2;
      if (Math.abs(dx) > 0.1) cat.dir = dx < 0 ? -1 : 1;
      stepOn(cat, true, dt);
      return;
    }
    if (!calm && !cat.path.length && cat.wait <= 0) {
      var x = player.x + (Math.random() - 0.5) * 4, y = player.y + (Math.random() - 0.5) * 3;
      if (isFree(map, x, y)) cat.path = [{ x: x, y: y }];
      if (Math.random() < 0.3) feel(cat, 'love');
    }
    if (!cat.path.length) { cat.wait -= dt; stepOn(cat, false, dt); return; }
    var to = cat.path[0], cx = to.x - cat.x, cy = to.y - cat.y, c = Math.hypot(cx, cy);
    if (c < 0.08) { cat.path = []; cat.wait = 1.5 + Math.random() * 4; return; }
    cat.x += cx / c * Math.min(c, 2.4 * dt); cat.y += cy / c * Math.min(c, 2.4 * dt);
    if (Math.abs(cx) > 0.05) cat.dir = cx < 0 ? -1 : 1;
    stepOn(cat, true, dt);
  }

  /* Fireflies wander, keep to their room, and scatter when someone runs through. */
  function drift(f, dt) {
    f.t += dt; f.a += (Math.random() - 0.5) * 6 * dt;
    var r = f.home, dx = f.x - player.x, dy = f.y - (player.y - 0.7), d = Math.hypot(dx, dy) || 1, shy = d < 1.6 && player.moving ? (1.6 - d) * 5 : 0;
    if (f.x < r.x + 0.5 || f.x > r.x + r.w - 0.5 || f.y < r.y || f.y > r.y + r.h - 0.5) f.a = Math.atan2(r.y + r.h / 2 - f.y, r.x + r.w / 2 - f.x);
    f.x += (Math.cos(f.a) * 0.6 + dx / d * shy) * dt;
    f.y += (Math.sin(f.a) * 0.45 + Math.sin(f.t * 2) * 0.2 + dy / d * shy) * dt;
    if (demo && pointer) { f.x += (pointer.x - f.x) * 0.35 * dt; f.y += (pointer.y - f.y) * 0.35 * dt; }
  }

  /* Your scarf is a short rope tied behind the collar, so it whips round when you turn. */
  function swing(dt) {
    var nx = player.x * T - player.dir * 4, ny = player.y * T - 11;
    if (!rope.length || Math.hypot(rope[0].x - nx, rope[0].y - ny) > 40) {
      rope = [];
      for (var i = 0; i < 10; i++) rope.push({ x: nx - player.dir * i, y: ny + i * 0.6, px: nx - player.dir * i, py: ny + i * 0.6 });
    }
    rope.forEach(function (p, i) {
      if (!i) { p.x = nx; p.y = ny; return; }
      var vx = (p.x - p.px) * 0.86, vy = (p.y - p.py) * 0.86;
      p.px = p.x; p.py = p.y;
      p.x += vx + -player.dir * (player.moving ? 60 : 34) * dt * dt * 6;
      var ripple = calm ? 0 : Math.sin(clock * (player.moving ? 17 : 4) - i * 0.8) * (player.moving ? 130 : 26);
      p.y += vy + ((player.moving ? 46 : 80) + ripple) * dt * dt * 6;
    });
    for (var n = 0; n < 4; n++) for (var k = 1; k < rope.length; k++) {
      var a = rope[k - 1], b = rope[k], dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy) || 1, off = (d - 1.7) / d;
      if (k === 1) { b.x -= dx * off; b.y -= dy * off; }
      else { a.x += dx * off / 2; a.y += dy * off / 2; b.x -= dx * off / 2; b.y -= dy * off / 2; }
      b.y = Math.min(b.y, player.y * T - 1);
    }
  }

  function updateCount() {
    halls.map(function (h) {
      return [h.name, h.cards.filter(function (c) { return seen[c.id]; }).length, h.cards.length];
    }).concat([['Met Ken', seen.ken ? 1 : 0, 1]]).forEach(function (b, i) {
      bars[i].children[0].textContent = b[0];
      bars[i].children[1].textContent = b[1] + '/' + b[2];
      bars[i].style.setProperty('--fill', b[2] ? b[1] / b[2] : 0);
    });
  }

  /* ---- Draw ----------------------------------------------------------- */

  function fit() {
    if (!running) return;
    dpr = Math.min(window.devicePixelRatio || 1, 3);
    canvas.width = Math.round(root.clientWidth * dpr);
    canvas.height = Math.round(root.clientHeight * dpr);
    scale = Math.max(2, Math.round(Math.min(canvas.width, canvas.height) / (T * 15.2)));   // about 15 tiles across the short side
    if (ground && view) draw();
  }

  function rect(color, x, y, w, h) { ctx.fillStyle = color; ctx.fillRect(x, y, w, h); }

  /* A sprite with its feet at (x, y). */
  function sprite(kind, x, y, n) {
    var a = ATLAS[kind], w = a[2], h = a[3];
    ctx.drawImage(atlas, a[0] + (n || 0) * w, a[1], w, h, x - w / 2, y - h, w, h);
  }

  function blob(x, y, w) { rect('rgba(6,5,12,0.4)', x - w, y - 1, w * 2, 2); rect('rgba(6,5,12,0.4)', x - w + 2, y - 2, w * 2 - 4, 4); }

  /* A ribbon through a list of points, `from` pixels thick growing to `to`: ink
     first, then colour with a dark lower edge. */
  function ribbon(points, color, dark, from, to) {
    var cells = [];
    for (var i = 1; i < points.length; i++) for (var k = 0; k < 1; k += 0.34) {
      cells.push([Math.round(points[i - 1][0] + (points[i][0] - points[i - 1][0]) * k), Math.round(points[i - 1][1] + (points[i][1] - points[i - 1][1]) * k), Math.round(from + (to - from) * i / (points.length - 1))]);
    }
    cells.forEach(function (c) { rect('#000', c[0] - 1, c[1] - 1, 4, c[2] + 2); });
    cells.forEach(function (c) { rect(dark, c[0], c[1], 2, c[2]); });
    cells.forEach(function (c) { rect(color, c[0], c[1], 2, Math.max(1, c[2] - 1)); });
  }

  /* Where a hopper is in its jump: 0 on the ground, up to 1 at the top. */
  function hopAt(who) {
    var h = KIND[who.kind].hop, t = who.step % h.every;
    return who.moving && t > h.from ? Math.sin((t - h.from) / (h.every - h.from) * Math.PI) : 0;
  }

  /* How fast a hopper is going right now: all of its travel is in the air. */
  function hopPace(who) {
    var k = KIND[who.kind];
    if (!k.hop) return k.pace;
    return who.step % k.hop.every > k.hop.from ? k.pace * k.hop.every / (k.hop.every - k.hop.from) : 0;
  }

  /* A cloth end that hangs when still and streams out behind on the move. */
  function streamer(who, at, n, color, dark, from, to, tip) {
    var out = who.flow || 0, points = [];
    for (var i = 0; i < n; i++) {
      var wave = Math.sin(clock * (4 + out * 9) - i * 0.7) * (0.3 + out) * (i / n) * 1.6;
      points.push([at[0] - i * (0.35 + out * 1.1), at[1] + i * (1.1 - out * 0.8) + wave]);
    }
    ribbon(points, color, dark, from, to);
    if (tip) points.slice(-3).forEach(function (p) { rect(tip, Math.round(p[0]), Math.round(p[1]), 2, 2); });
  }

  /* Anyone with a head and shoulders. Drawn facing right in a frame that flips.
     Head and body are one sprite, cut at the neck so they can move apart. */
  function figure(who, x, y) {
    var k = KIND[who.kind], a = ATLAS[who.kind], look = LOOK[who.kind] || {}, run = who.moving, up = 0, dip = 0, lean = 0, feet;
    blob(x, y, 7);
    ctx.save(); ctx.translate(x, y); ctx.scale(who.dir, 1);
    if (k.hop) {
      var air = hopAt(who), t = who.step % k.hop.every;
      up = -Math.round(air * k.hop.high);
      dip = run && t < k.hop.from ? (t < 0.07 || t > 0.12 ? 2 : 1) : 0;       // land, then crouch for the next one
      feet = air ? [[-6, 0], [-2, 1]] : [[-4, 0], [4, 0]];                     // legs trail in the air
      feet.forEach(function (f) { foot(f[0], -up - (air ? 2 : 0) + f[1]); });
      if (!run) up = who.step % 1 > 0.5 ? -1 : 0;
    } else {
      var f = run ? Math.floor(who.step * k.rate * 8) % 8 : 0;
      (run ? [(f + 4) % 8, f] : [-1, -2]).forEach(function (n) {
        if (n < 0) foot(n < -1 ? 4 : -4, 0);
        else foot(Math.round(GAIT.x[n] * k.stride), Math.round(GAIT.lift[n] * Math.min(1, k.stride + 0.3)));
      });
      if (run) { up = GAIT.bob[f % 4]; dip = GAIT.dip[f % 4]; lean = 1; }
      else up = who.step % 0.9 > 0.45 ? -1 : 0;
    }
    if (look.behind) look.behind(who, up);
    var top = -2 - a[3] + up, neck = a[3] - 6;
    ctx.drawImage(atlas, a[0], a[1] + neck, a[2], 6, -a[2] / 2, top + neck, a[2], 6);
    ctx.drawImage(atlas, a[0], a[1], a[2], neck, -a[2] / 2 + lean, top + dip, a[2], neck);
    if (look.blink && (who.step + who.odd) % 3.3 > 3.18) look.blink.forEach(function (b) { rect(b[4], b[0] - a[2] / 2 + lean, b[1] + top + dip, b[2], b[3]); });
    if (look.front) look.front(who, up + dip, lean);
    ctx.restore();
  }

  /* One of a moth's antennae: a thin feathered curl that opens outward (`out` is
     1 for forward, -1 for back), sweeps back as you run and never quite rests. */
  function feeler(who, x, y, out) {
    var points = [], t = calm ? 0 : clock;
    for (var i = 0; i < 8; i++) {
      points.push([Math.round(x), Math.round(y)]);
      var a = Math.PI / 2 - out * (0.35 + i * 0.2) + who.flow * (out > 0 ? 0.5 : 0.25) + Math.sin(t * (3 + who.flow * 10) - i * 0.5) * (0.08 + who.flow * 0.1);
      x += Math.cos(a) * 1.15; y -= Math.sin(a) * 1.15;
    }
    points.forEach(function (p, i) { rect('#000', p[0] - 1, p[1] - 1, 3, i > 1 && i < 7 ? 4 : 3); });
    points.forEach(function (p, i) {
      if (i > 1 && i < 7) rect('#b07a42', p[0], p[1] + 1, 1, 1);      // the feathery side
      rect('#f7e6b8', p[0], p[1], 1, 1);
    });
  }

  /* A black stub: three wide at the ankle, with a toe where it lands. */
  function foot(x, lift) { rect('#000', x - 1, -4 - lift, 3, 3); rect('#000', x - 1, -1 - lift, lift ? 2 : 4, 1); }

  /* The duck: short quick steps, a waddle, and a head that leads each one. */
  function drawDuck(who, x, y) {
    var k = KIND.goose, a = ATLAS.goose, run = who.moving, f = run ? Math.floor(who.step * k.rate * 8) % 8 : 0;
    blob(x, y, 6);
    ctx.save(); ctx.translate(x, y); ctx.scale(who.dir, 1);
    (run ? [(f + 4) % 8, f] : [-1, -2]).forEach(function (n) {
      var fx = n < 0 ? (n < -1 ? 2 : -2) : Math.round(GAIT.x[n] * k.stride), lift = n < 0 ? 0 : Math.round(GAIT.lift[n] * 0.7), web = lift ? 2 : 3;
      rect('#000', fx - 1, -5 - lift, 3, 4); rect('#000', fx - 1, -2 - lift, web + 2, 2);
      rect('#cf6a1c', fx, -5 - lift, 1, 4); rect('#e89a2c', fx, -1 - lift, web, 1);        // a shin and a webbed foot
    });
    var sway = run ? [0, 1, 1, 0, 0, -1, -1, 0][f] : 0, thrust = run ? [2, 1, 0, 0, 2, 1, 0, 0][f] : who.step % 2.4 > 2.1 ? 1 : 0;
    var up = run ? [0, -1, -1, 0][f % 4] : who.step % 1.1 > 0.55 ? -1 : 0, top = -2 - a[3] + up, split = 11;
    ctx.drawImage(atlas, a[0], a[1] + split, a[2], a[3] - split, -a[2] / 2, top + split, a[2], a[3] - split);
    ctx.drawImage(atlas, a[0], a[1], a[2], split, -a[2] / 2 + thrust, top + (sway < 0 ? 1 : 0), a[2], split);
    ctx.restore();
  }

  function drawCat(who, x, y) {
    var run = who.moving, t = who.step, f = run ? Math.floor(t * 2.6 * 8) % 8 : 0, tail = [];
    var hop = run ? [0, 0, -1, -2, -2, -1, 0, 0][f] : 0;
    if (who !== (page && page.cat)) blob(x, y, 7);
    ctx.save(); ctx.translate(x, y); ctx.scale(who.dir, 1);
    for (var i = 0; i < 8; i++) {
      var bend = run ? 2.8 + Math.sin(t * 16 - i * 0.6) * 0.35 : 2.5 + Math.sin(t * 2.6 - i * 0.35) * 0.9 + i * 0.12, prev = tail[i - 1];
      tail.push(i ? [prev[0] + Math.cos(bend) * 1.5, prev[1] - Math.abs(Math.sin(bend)) * 1.5] : [run ? -8 : -4, (run ? -7 : -3) + hop]);
    }
    ribbon(tail, '#5f4038', '#38242a', 2, 1);
    /* A gallop: front and back pairs reach apart, then gather underneath. */
    if (run) [[6, 1], [3, 1], [-3, -1], [-6, -1]].forEach(function (leg, i) {
      var reach = [3, 3, 1, -1, -3, -2, 0, 2][(f + i % 2) % 8] * leg[1], lift = leg[1] > 0 ? (f > 4 ? 2 : 0) : (f > 1 && f < 5 ? 2 : 0);
      rect('#000', leg[0] + reach - 1, -5 + hop, 4, 5 - hop - lift); rect('#5f4038', leg[0] + reach, -5 + hop, 2, 4 - hop - lift);
    });
    sprite(run ? 'catRun' : 'catSit', 0, run ? -2 + hop : 1);
    if (!run && t % 3.4 > 3.22) [-3, 3].forEach(function (ex) { rect('#d9c6a4', ex, -9, 2, 1); rect('#5f4038', ex, -8, 2, 1); });   // a slow blink
    ctx.restore();
  }

  function drawSlime(who, x, y) {
    var t = who.step % KIND.slime.hop.every, air = hopAt(who), n = 0;
    /* Squash as it lands and again before it goes, long on the way up. */
    if (!who.moving) n = who.step % 1.4 > 0.7 ? 1 : 0;
    else if (air) n = t < 0.5 ? 2 : 0;
    else n = t < 0.1 || t > 0.17 ? 1 : 0;
    blob(x, y, air > 0.3 ? 5 : 8);
    ctx.save(); ctx.translate(x, y); ctx.scale(who.dir, 1);
    sprite('slime', 0, 1 - Math.round(air * KIND.slime.hop.high), n);
    ctx.restore();
  }

  function drawGhost(who, x, y) {
    var up = 5 + Math.round(Math.sin(clock * 2.2) * 2);
    blob(x, y, 5);
    ctx.save(); ctx.translate(x, y); ctx.scale(who.dir, 1); ctx.globalAlpha = 0.82;
    sprite('ghost', 0, -up, Math.floor(clock * 4) % 2);
    ctx.restore();
  }

  function drawAny(who, x, y) { ({ slime: drawSlime, ghost: drawGhost, cat: drawCat, goose: drawDuck }[who.kind] || figure)(who, x, y); }

  /* What they think of it. */
  function bubble(kind, x, y) {
    var e = EMOTE[kind];
    rect('#000', x - 5, y - 11, 11, 10); rect('#000', x - 6, y - 10, 13, 8); rect('#000', x - 1, y - 1, 3, 1);
    rect('#fff', x - 5, y - 10, 11, 8); rect('#fff', x, y - 2, 1, 1);
    e[1].split('').forEach(function (c, i) { if (c === '#') rect(e[0], x - 2 + i % 5, y - 9 + Math.floor(i / 5), 1, 1); });
  }

  /* A quiet shadow on the floor just in front of something. */
  function cast(x, y, w) { rect('rgba(6,5,12,0.3)', x, y, w, 3); }

  /* The white arrow that means "this one". */
  function arrow(x, y) {
    rect(INK, x - 5, y - 1, 11, 3);
    for (var i = 0; i < 5; i++) {
      rect(INK, x - 5 + i, y + i, 11 - i * 2, 2);
      rect('#ffffff', x - 4 + i, y + i, 9 - i * 2, 1);
    }
  }

  function drawStand(t, bob) {
    var x = Math.round(t.slot.x * T), y = Math.round(t.slot.y * T);
    cast(x + 4, y + 40, 40);
    ctx.globalAlpha = t.on * 0.34;               // awake, it lights the floor in front of it
    ctx.fillStyle = t.tint;
    ctx.beginPath(); ctx.moveTo(x + 5, y + 40); ctx.lineTo(x + 43, y + 40); ctx.lineTo(x + 51, y + 54); ctx.lineTo(x - 3, y + 54); ctx.fill();
    ctx.globalAlpha = 1;
    if (t === near) rect('#e8eaf0', x - 1, y - 1, 50, 34);
    sprite('stand', x + 24, y + 40);
    if (t.art) {
      ctx.imageSmoothingEnabled = true;          // shrinking a picture, not enlarging a sprite
      ctx.drawImage(t.art, x + 2, y + 2, 44, 28);
      ctx.imageSmoothingEnabled = false;
    }
    rect('rgba(5,4,9,' + (0.45 * (1 - t.on)).toFixed(3) + ')', x, y, 48, 40);
    if (t.on > 0.02) { ctx.globalAlpha = t.on; rect(NEON[roomAt(t.slot.x)], x + 5, y + 37, 38, 1); ctx.globalAlpha = 1; }
    if (seen[t.id]) {
      rect(INK, x + 40, y - 3, 9, 8); rect('#58e08a', x + 41, y - 2, 7, 6);
      [[42, 1], [43, 2], [44, 1], [45, 0], [46, -1]].forEach(function (p) { rect(INK, x + p[0], y + p[1], 1, 1); });
    }
    if (t === near) arrow(x + 24, y - 8 - bob);
  }

  /* One tile of a raised door: a gold spike on a wooden block. */
  function drawSpike(x, y, up) {
    rect('#000', x, y + 15 - up, 16, up + 1);
    rect('#5a3d17', x + 1, y + 16 - up, 14, up - 1); rect('#7a5522', x + 1, y + 16 - up, 14, 1);
    if (up > 6) rect('#3a270f', x + 4, y + 20 - up, 8, up - 7);
    ctx.drawImage(atlas, 0, 48, T, T, x, y - up, T, T);
    for (var i = 0; i < up; i++) {
      var half = Math.ceil((i + 1) * 7 / 11), top = y + 11 - up - up + i + 1;
      rect('#000', x + 7 - half, top, half * 2 + 2, 1);
      rect('#dba63f', x + 8 - half, top, half, 1); rect('#94651f', x + 8, top, half, 1);
      if (i > 2) rect('#f7d47a', x + 8 - Math.ceil(half / 2), top, 1, 1);
    }
  }

  function drawPost(p, text, left) {
    var x = Math.round(p.x * T), y = Math.round(p.y * T);
    cast(x + 26, y - 1, 5);
    rect('#2b1d12', x + 26, y - 11, 4, 11); rect('#6a5034', x + 27, y - 11, 2, 10);
    rect('#2b1d12', x, y - 23, 56, 13);
    rect('#93744f', x + 1, y - 22, 54, 1); rect('#6a5034', x + 1, y - 21, 54, 9); rect('#54402a', x + 1, y - 12, 54, 1);
    ctx.font = '500 7px "Pixelify Sans", monospace';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = '#2b1d12'; ctx.fillText(text, x + (left ? 31 : 25), y - 15.5);
    ctx.fillStyle = '#fff'; ctx.fillText(text, x + (left ? 31 : 25), y - 16.5);
    for (var i = 0; i < 3; i++) rect(NEON[left ? 1 : 2], left ? x + 4 + i : x + 51 - i, y - 17 - i, 1, i * 2 + 1);
  }

  function draw() {
    var vw = canvas.width / scale, vh = canvas.height / scale, mw = map.w * T, mh = map.h * T;
    var snap = function (n) { return Math.round(n * scale) / scale; };
    var cx = snap(view.x * T - vw / 2), cy = snap(view.y * T - 14 - vh / 2);
    var beat = calm ? 0 : clock, bob = beat * 2.5 % 1 > 0.5 ? 1 : 0;

    ctx.setTransform(scale, 0, 0, scale, 0, 0);
    ctx.imageSmoothingEnabled = false;
    rect('#050409', 0, 0, vw + 1, vh + 1);
    ctx.setTransform(scale, 0, 0, scale, Math.round(-cx * scale), Math.round(-cy * scale));
    ctx.drawImage(ground, 0, 0);

    /* Firelight pools on the floor and barely tints what stands in it, so the
       outlines and dark colours stay dark. */
    var fires = map.props.filter(function (p) { return p.kind === 'brazier'; }).map(function (p, i) {
      return [Math.round(p.x * T) + 8, Math.round(p.y * T) - 14, i];
    });
    var light = function (strength) {
      ctx.globalCompositeOperation = 'lighter';
      ctx.globalAlpha = strength;
      fires.forEach(function (f) {
        var r = 48 + (calm ? 0 : Math.round(Math.sin(beat * 6 + f[2] * 2) * 2));
        ctx.drawImage(glow, f[0] - r, f[1] - r + 6, r * 2, r * 2);
      });
      ctx.globalAlpha = 1;
      ctx.globalCompositeOperation = 'source-over';
    };
    light(1);

    dust.forEach(function (p) {
      var px = Math.round((p.x + p.dx * p.age * 1.5) * T), py = Math.round((p.y - p.age * 0.4) * T), n = p.age < 0.2 ? 2 : 1;
      ctx.globalAlpha = 1 - p.age * 1.8;
      rect('#b9bdc6', px, py, n + 1, n); rect('#8d919c', px + 4, py - 1, n, n);
      ctx.globalAlpha = 1;
    });

    /* Everything standing on the floor, back to front. */
    var layer = [];
    things.forEach(function (t) {
      if (t.slot) layer.push([t.slot.y + 2.5, function () { drawStand(t, bob); }]);
    });
    map.props.forEach(function (p, i) {
      var a = ATLAS[p.kind], x = Math.round(p.x * T), y = Math.round(p.y * T);
      layer.push([p.y, function () {
        cast(x + 2, y - 1, a[2] - 4);
        sprite(p.kind, x + a[2] / 2, y);
        if (p.kind === 'brazier') sprite('flame', x + 8, y - 9, Math.floor(beat * 8 + i) % 4);
      }]);
    });
    map.doors.forEach(function (d) {
      var up = Math.round(d.up * 11);
      if (up) DOOR.forEach(function (y) { layer.push([y + 0.98, function () { drawSpike(d.x * T, y * T, up); }]); });
    });
    map.posts.forEach(function (p, i) {
      layer.push([p.y, function () { drawPost(p, signs[i + 1].name, i === 0); }]);
    });
    layer.push([map.ken.y, function () {
      var kx = Math.round(map.ken.x * T), ky = Math.round(map.ken.y * T);
      figure({ kind: 'ken', dir: player.x < map.ken.x ? -1 : 1, moving: false, step: beat, odd: 0, flow: 0 }, kx, ky);
      if (near === things[0]) arrow(kx, ky - 34 - bob);
      else if (seen.ken && beat % 9 < 1.8) bubble('tune', kx + 12, ky - 27);
      else if (!seen.ken) { rect(INK, kx - 2, ky - 36 - bob, 5, 10); rect('#ffd75e', kx - 1, ky - 35 - bob, 3, 5); rect('#ffd75e', kx - 1, ky - 29 - bob, 3, 2); }
    }]);
    /* The cat never stands in front of you. */
    var close = Math.hypot(cat.x - player.x, cat.y - player.y) < 1.2;
    layer.push([close ? Math.min(cat.y, player.y - 0.01) : cat.y, function () { drawCat(cat, snap(cat.x * T), snap(cat.y * T)); }]);
    crowd.forEach(function (w) {
      if (Math.abs(w.x * T - cx - vw / 2) > vw / 2 + 24) return;
      layer.push([w.y, function () {
        var x = snap(w.x * T), y = snap(w.y * T);
        drawAny(w, x, y);
        if (near && near.who === w) arrow(Math.round(x), Math.round(y) - 35 - bob);
        else if (w.emoteFor > 0) bubble(w.emote, Math.round(x), Math.round(y) - (w.kind === 'slime' || w.kind === 'goose' ? 20 : 30));
      }]);
    });
    layer.push([player.y, function () {
      var x = snap(player.x * T), y = snap(player.y * T);
      if (!demo) ctx.drawImage(ring, x - 12, y - 4);
      figure(player, x, y);
      ribbon(rope.map(function (p) { return [p.x, p.y]; }), '#d8383f', '#96233a', 3, 4);
    }]);
    layer.sort(function (a, b) { return a[0] - b[0]; }).forEach(function (l) { l[1](); });

    fires.forEach(function (f) {                 // embers
      for (var i = 0; i < 2; i++) {
        var up = (beat * 0.6 + f[2] * 0.37 + i * 0.5) % 1;
        if (!calm) rect(up < 0.5 ? '#ffd75e' : '#e2552a', f[0] + Math.round(Math.sin(up * 7 + f[2]) * 3), f[1] - 10 - Math.round(up * 14), 1, 1);
      }
    });
    light(0.25);

    ctx.globalCompositeOperation = 'lighter';    // fireflies
    flies.forEach(function (f) {
      var shine = calm ? 0.6 : Math.max(0, Math.sin(f.t * 1.7) * 0.6 + 0.4), x = f.x * T, y = f.y * T - 10;
      if (shine < 0.05) return;
      ctx.globalAlpha = shine;
      ctx.drawImage(glint, x - 6, y - 6, 12, 12);
      rect('#e9ff8a', x - 0.5, y - 0.5, 1, 1);
    });
    ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = 'source-over';
    if (demo) return;

    if (speech) {
      var sx = (speech.who.x * T - cx) * scale / dpr, sy = (speech.who.y * T - 34 - cy) * scale / dpr, w = sayBox.offsetWidth / 2 + 8;
      sayBox.style.transform = 'translate(' + Math.round(Math.max(w, Math.min(root.clientWidth - w, sx))) + 'px,' + Math.round(Math.max(60, sy)) + 'px) translate(-50%,-100%)';
    }
    prompt.classList.toggle('is-off', !!speech);
    if (near) {                                  // the name hangs over whatever it belongs to
      var half = prompt.offsetWidth / 2 + 8, mx = near.slot ? near.slot.x + 1.5 : near.x;
      var px = (mx * T - cx) * scale / dpr, py = ((near.top * T - 11) - cy) * scale / dpr;
      px = Math.max(half, Math.min(root.clientWidth - half, px));
      prompt.style.transform = 'translate(' + Math.round(px) + 'px,' + Math.round(Math.max(44, py)) + 'px) translate(-50%,-100%)';
    }
  }

  /* Small fixed steps, so a slow frame never means a slow walk. */
  function advance(dt) {
    for (var left = Math.min(dt, 0.12); left > 0.0005; left -= 1 / 60) {
      var step = Math.min(left, 1 / 60);
      if (!calm) clock += step;
      update(step);
    }
  }

  function tick(now) {
    if (!running) return;
    frame = requestAnimationFrame(tick);
    var dt = Math.max(0.001, (now - last) / 1000);     // the first frame can be stamped before we started
    last = now;
    if (!ground || busy()) return;           // a dialog covers the room; rest
    advance(dt);
    draw();
  }

  /* ---- On the page ------------------------------------------------------
     The hero is the lobby running by itself, visitors stroll along the ledge
     above Contact, and the cat hops from cover to cover after you. */

  function pageTick(now) {
    if (running) { page.frame = 0; return; }
    page.frame = requestAnimationFrame(pageTick);
    var dt = Math.max(0.001, Math.min((now - page.last) / 1000, 0.12));
    page.last = now;
    if (!ground || busy()) return;
    if (page.seen.hero) playHero(dt); else clock += dt;
    if (page.seen.ledge) playLedge(dt);
    playCat(dt);
  }

  function sizeTo(el, artWidth) {
    dpr = Math.min(window.devicePixelRatio || 1, 3);
    var w = Math.round(el.clientWidth * dpr), h = Math.round(el.clientHeight * dpr);
    scale = Math.max(1, artWidth ? Math.ceil(w / artWidth) : Math.round(2 * dpr));
    /* A fixed view is drawn at the next whole size up and shrunk to fit. */
    if (artWidth) { h = Math.round(h / w * artWidth * scale); w = artWidth * scale; }
    if (el.width !== w || el.height !== h) { el.width = w; el.height = h; }
    canvas = el; ctx = el.getContext('2d');
  }

  function playHero(dt) {
    demo = true;
    sizeTo(page.hero, 300);
    var l = map.rooms[0];
    room = 0; view = { x: l.x + l.w / 2, y: 9 };
    advance(dt);
    draw();
    demo = false;
    page.hero.classList.add('is-live');
  }

  function playLedge(dt) {
    sizeTo(page.ledge);
    var w = canvas.width / scale, h = canvas.height / scale, mouse = page.mouse && page.mouse.over ? page.mouse.x / 2 : -99;
    if (!page.walkers) page.walkers = POOL.slice().sort(function () { return Math.random() - 0.5; }).slice(0, 5).map(function (c, i) {
      var b = being(c.kind, w * (i + 0.4) / 5, 0); b.dir = i % 2 ? -1 : 1; b.wait = i % 3 ? 0 : 1; return b;
    });
    ctx.setTransform(scale, 0, 0, scale, 0, 0);
    ctx.imageSmoothingEnabled = false;
    ctx.clearRect(0, 0, w + 1, h + 1);
    page.walkers.forEach(function (b) {
      b.emoteFor -= dt;
      if (Math.abs(b.x - mouse) < 14 && b.wait <= 0) { b.wait = 1.6; b.dir = mouse < b.x ? -1 : 1; feel(b, 'wow'); }
      if (b.wait > 0) { b.wait -= dt; stepOn(b, false, dt); }
      else {
        b.x += b.dir * hopPace(b) * 13 * dt;
        stepOn(b, true, dt);
        if (Math.random() < dt * 0.12) { b.wait = 1 + Math.random() * 3; if (Math.random() < 0.5) feel(b, pick(['love', 'hm', 'tune'])); }
        else if (Math.random() < dt * 0.05) b.dir *= -1;
        /* Off one end, and somebody else comes back. */
        if (b.x < -16 || b.x > w + 16) { b.kind = pick(POOL).kind; b.dir = b.x < 0 ? 1 : -1; b.x = b.x < 0 ? -15 : w + 15; }
      }
      var x = Math.round(b.x * scale) / scale;
      drawAny(b, x, h - 1);
      if (b.emoteFor > 0) bubble(b.emote, Math.round(x), h - (b.kind === 'slime' || b.kind === 'goose' ? 20 : 30));
    });
  }

  /* Sits on whichever cover you're looking at: under the pointer, or nearest the middle. */
  function playCat(dt) {
    var c = page.cat;
    if ((page.think -= dt) < 0) {
      page.think = 0.35;
      var mid = innerHeight * 0.5, best = null, far = innerHeight * 0.6;
      page.cards.forEach(function (card) {
        var r = card.getBoundingClientRect(), d = Math.abs(r.top - mid * 0.7) + (card === page.hover ? -9999 : 0);
        if (r.top > 90 && r.top < innerHeight - 40 && d < far) { far = d; best = card; }
      });
      if (best && best !== page.card) leap(best);
    }
    if (!page.card) return;
    var r = page.card.getBoundingClientRect(), top = r.top + scrollY, x, y;
    if (r.bottom < -200 || r.top > innerHeight + 200) return;
    if (page.jump) {
      var j = page.jump, k = Math.min(1, (j.t += dt) / j.time), tx = r.left + r.width * 0.8;
      x = j.x + (tx - j.x) * k; y = j.y + (top - j.y) * k - Math.sin(k * Math.PI) * j.high;
      c.dir = tx < j.x ? -1 : 1; stepOn(c, true, dt); c.step = 0.18;
      if (k === 1) { page.jump = null; page.at = 0.8; page.goal = 0.8; c.wait = 1.5; }
    } else {
      var gap = (page.goal - page.at) * r.width;
      if (Math.abs(gap) > 2) {
        page.at += Math.sign(gap) * Math.min(Math.abs(gap), 70 * dt) / r.width;
        c.dir = gap < 0 ? -1 : 1; stepOn(c, true, dt);
      } else {
        stepOn(c, false, dt);
        if ((c.wait -= dt) < 0) { page.goal = 0.12 + Math.random() * 0.76; c.wait = 2.5 + Math.random() * 5; }
      }
      x = r.left + page.at * r.width; y = top;
    }
    page.spot = { x: x, y: y };
    page.perch.style.transform = 'translate(' + Math.round(x - 40) + 'px,' + Math.round(y - 66) + 'px)';
    sizeTo(page.perch);
    ctx.setTransform(scale, 0, 0, scale, 0, 0);
    ctx.imageSmoothingEnabled = false;
    ctx.clearRect(0, 0, 60, 60);
    drawCat(c, canvas.width / scale / 2, 32);
  }

  function leap(card) {
    var r = card.getBoundingClientRect(), from = page.spot, to = { x: r.left + r.width * 0.8, y: r.top + scrollY };
    var far = from ? Math.hypot(to.x - from.x, to.y - from.y) : Infinity;
    page.card = card; page.at = page.goal = 0.8;
    page.jump = far > 1600 ? { x: to.x + 30, y: to.y - 60, t: 0, time: 0.35, high: 10 }      // too far to see: just drop in
      : { x: from.x, y: from.y, t: 0, time: 0.3 + far / 1800, high: 50 + far * 0.1 };
  }

  window.Museum = {
    start: function (reducedMotion) {
      if (running) return;
      if (!root) build();
      calm = reducedMotion;
      running = true;
      canvas = screen; ctx = screen.getContext('2d');
      player.x = map.spawn.x; player.y = map.spawn.y; player.path = []; player.wait = 0;
      cat.x = player.x - 1.4; cat.y = player.y + 0.2; cat.path = [];
      gather();
      things.forEach(function (t) { if (t.load) { t.load(); t.load = null; } });
      room = -1; view = null; dust = []; rope = [];
      root.hidden = false;
      document.documentElement.classList.add('game-on');
      fit(); updateCount();
      screen.focus();
      last = performance.now();
      frame = requestAnimationFrame(tick);
    },
    stop: function () {
      if (!running) return;
      running = false;
      cancelAnimationFrame(frame);
      held = {}; dropStick();
      speech = null; sayBox.hidden = true;
      document.querySelectorAll('dialog[open]').forEach(function (d) { d.close(); });
      root.hidden = true;
      document.documentElement.classList.remove('game-on');
      var play = document.querySelector('.site-nav .nav-cta');
      if (play) play.focus({ preventScroll: true });
      if (page) window.Museum.live();            // the page picks up where it left off
    },
    /* Never called for people who asked for less motion. */
    live: function () {
      if (running) return;
      if (!root) build();
      if (!page) {
        var hero = document.querySelector('.hero-live'), ledge = document.querySelector('.ledge'), perch = document.createElement('canvas');
        perch.className = 'page-cat'; perch.setAttribute('aria-hidden', 'true');
        document.body.appendChild(perch);
        page = { hero: hero, ledge: ledge, perch: perch, seen: {}, think: 0, cat: being('cat', 0, 0),
                 cards: Array.prototype.slice.call(document.querySelectorAll('.project')) };
        var watch = new IntersectionObserver(function (list) {
          list.forEach(function (e) { page.seen[e.target === hero ? 'hero' : 'ledge'] = e.isIntersecting; });
        });
        watch.observe(hero); watch.observe(ledge);
        hero.closest('.hero').addEventListener('pointermove', function (e) {
          var r = hero.getBoundingClientRect(), k = r.width / 300, l = map.rooms[0];
          pointer = { x: l.x + l.w / 2 + (e.clientX - r.left - r.width / 2) / k / T, y: 8.1 + (e.clientY - r.top - r.height / 2) / k / T };
        });
        hero.closest('.hero').addEventListener('pointerleave', function () { pointer = null; });
        ledge.addEventListener('pointermove', function (e) { page.mouse = { x: e.offsetX, over: true }; });
        ledge.addEventListener('pointerleave', function () { page.mouse = null; });
        page.cards.forEach(function (c) {
          c.addEventListener('pointerenter', function () { page.hover = c; page.think = 0; });
          c.addEventListener('pointerleave', function () { if (page.hover === c) page.hover = null; });
        });
      }
      if (page.frame) return;
      page.last = performance.now();
      page.frame = requestAnimationFrame(pageTick);
    }
  };
})();
