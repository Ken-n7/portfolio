/* Game mode: the builds as a walk-through museum. Plain canvas, no engine.
   Exhibits are read from the project cards on the page, so adding a card adds
   an exhibit and nothing here needs to change.
   Art is drawn by build_atlas.py. */

(function () {
  'use strict';

  var T = 16;            // one tile, in art pixels
  var ROWS = 16;
  var LOBBY_W = 13;
  var GAP = 6;           // wall, four tiles of corridor, wall
  var DOOR = [7, 8, 9];  // the rows a corridor runs along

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
        gates.push({ x: from, y: y }, { x: from + GAP - 1, y: y });
      });
    });
    /* Two doors that stay shut. Somewhere for the next idea to go. */
    [5, 6, 7].forEach(function (x) {
      gates.push({ x: lobby.x + x, y: lobby.y - 1, shut: true }, { x: lobby.x + x, y: lobby.y + lobby.h, shut: true });
    });

    var blocks = [];     // furniture you can't walk through
    var props = [];      // standing on the floor; x is the left edge, y the foot
    var slots = [mainCount, sideCount].map(function (count, side) {
      var room = rooms[side + 1], list = [];
      for (var i = 0; i < count; i++) {
        var x = room.x + 1.25 + (i % cols[side]) * 5, y = room.y + (i < cols[side] ? 0.4 : 6.2);
        list.push({ x: x, y: y, useX: x + 1.75, useY: y + 3.9 });
        blocks.push({ x: x, y: y + 1.5, w: 3.5, h: 1.5 });
      }
      for (var c = 0; c < cols[side]; c++) props.push({ kind: 'brazier', x: room.x + 5 + c * 5, y: room.y + 2.4 });
      return list;
    });

    var mid = lobby.x + lobby.w / 2, end = lobby.x + lobby.w;
    props.push(
      { kind: 'brazier', x: mid - 2, y: 5 }, { kind: 'brazier', x: mid + 1, y: 5 },
      { kind: 'brazier', x: lobby.x + 2.1, y: 12.4 }, { kind: 'brazier', x: end - 3.1, y: 12.4 },
      { kind: 'statue', x: lobby.x + 0.2, y: 11.6 }, { kind: 'statue', x: end - 1.2, y: 11.6 },
      { kind: 'crate', x: left.x + 0.1, y: 13.8 }, { kind: 'crate', x: left.x + 0.1, y: 12.8 },
      { kind: 'plant', x: left.x + 1.3, y: 13.8 }, { kind: 'crate', x: left.x + 0.1, y: 3.6 },
      { kind: 'chest', x: right.x + right.w - 1.5, y: 13.8 }, { kind: 'plant', x: right.x + 0.1, y: 13.8 },
      { kind: 'crate', x: right.x + 0.1, y: 3.6 });
    props.forEach(function (p) { blocks.push({ x: p.x + 0.05, y: p.y - 0.75, w: 0.9, h: 0.7 }); });
    var ken = { x: mid, y: 6.2 };
    blocks.push({ x: ken.x - 0.5, y: ken.y - 0.6, w: 1, h: 1.1 });
    var posts = [{ x: lobby.x + 0.6, y: 6.4 }, { x: end - 4.5, y: 6.4 }];
    posts.forEach(function (p) { blocks.push({ x: p.x + 1.65, y: p.y - 0.4, w: 0.6, h: 0.4 }); });

    return { w: w, h: ROWS, floor: floor, rooms: rooms, gates: gates, slots: slots, blocks: blocks,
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

  if (typeof module !== 'undefined') {       // tests/museum.test.js
    module.exports = { buildMap: buildMap, isFree: isFree, REACH: REACH };
    return;
  }

  /* ---- Everything below needs a browser ------------------------------- */

  var ATLAS = {          // mirrors build_atlas.py: x, y, width, height
    gateShut: [0, 48, 16, 16], gateOpen: [16, 48, 16, 16], crate: [32, 48, 16, 24], brazier: [48, 48, 16, 24],
    flame: [64, 48, 12, 16], plant: [112, 48, 16, 24], statue: [128, 48, 16, 32], chest: [144, 48, 20, 16],
    skull: [164, 48, 16, 10], player: [0, 80, 20, 24], ken: [0, 104, 20, 24], cat: [0, 128, 20, 16],
    stand: [128, 128, 56, 48]
  };
  var NEON = ['#e0444f', '#8b68ff', '#4fc4cc'];
  var INK = '#0b0a10';
  var SPEED = 5.4;       // tiles per second
  var KEYS = { ArrowUp: 'up', KeyW: 'up', ArrowDown: 'down', KeyS: 'down',
               ArrowLeft: 'left', KeyA: 'left', ArrowRight: 'right', KeyD: 'right' };

  var root, canvas, ctx, prompt, promptText, banner, bars, rooms, stage, act, stick, knob, talk;
  var atlas, map, ground, glow, ring, things, signs, halls, lit = [1, 0, 0];
  var player, cat, near, room, seen = {}, held = {}, joy = { id: null, x: 0, y: 0 };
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
    root.innerHTML =
      '<canvas class="game-view" tabindex="0" role="application" aria-label="Museum of builds. Move with the arrow keys or WASD and press E to interact. Every build is also listed in site mode."></canvas>' +
      '<dl class="game-bars">' + ['heart', 'shield', 'gem'].map(function (k) {
        return '<div class="bar-' + k + '"><dt></dt><dd></dd></div>';
      }).join('') + '</dl>' +
      '<div class="game-side"><button type="button" class="btn game-exit">Site mode</button>' +
      '<div class="game-map" aria-hidden="true"><i></i><i></i><i></i></div><p class="game-stage" aria-hidden="true"></p></div>' +
      '<div class="game-banner" aria-live="polite"><strong></strong><span></span></div>' +
      '<p class="game-prompt" aria-live="polite" hidden><kbd>E</kbd><span></span></p>' +
      '<div class="game-stick" aria-hidden="true"><i></i></div>' +
      '<button type="button" class="game-act" aria-label="Look" disabled><i></i></button>' +
      '<dialog class="game-talk" aria-labelledby="talk-name"><div class="talk-face" aria-hidden="true"></div>' +
      '<div class="talk-body"><h2 id="talk-name">Ken</h2><p>Hey, welcome in. Main Quests are through the left door, Side Quests through the right. If something here gives you an idea, message me.</p>' +
      '<div class="talk-links"></div><button type="button" class="btn btn-ghost talk-bye">Keep exploring</button></div></dialog>';
    document.body.appendChild(root);

    var $ = function (s) { return root.querySelector(s); };
    canvas = $('.game-view'); ctx = canvas.getContext('2d');
    prompt = $('.game-prompt'); promptText = $('.game-prompt span');
    banner = $('.game-banner'); bars = root.querySelectorAll('.game-bars div');
    rooms = root.querySelectorAll('.game-map i'); stage = $('.game-stage');
    act = $('.game-act'); stick = $('.game-stick'); knob = $('.game-stick i'); talk = $('.game-talk');
    /* The page already has these links; copy them so there is one place to edit. */
    ['.contact-actions .btn-primary', '.hero-socials'].forEach(function (s) {
      $('.talk-links').appendChild(document.querySelector(s).cloneNode(true));
    });

    halls = [sectionInfo('work'), sectionInfo('side-quests')];
    signs = [{ name: 'Lobby', note: 'Talk to Ken, or pick a door' }].concat(halls);
    map = buildMap(halls[0].cards.length, halls[1].cards.length);
    things = [{ x: map.ken.x, y: map.ken.y + 0.6, label: 'Talk to Ken', verb: 'Talk',
                id: 'ken', top: map.ken.y - 1.7, use: function () { seen.ken = true; talk.showModal(); } }];
    halls.forEach(function (hall, h) {
      hall.cards.forEach(function (card, i) {
        var slot = map.slots[h][i], img = new Image();
        var name = card.querySelector('.project-name').textContent.trim();
        var thing = { x: slot.useX, y: slot.useY, top: slot.y, slot: slot, label: name, verb: 'Look', id: card.id, art: null,
                      tint: 'hsl(' + card.style.getPropertyValue('--theme-color').replace(/\d+%$/, '55%') + ')',
                      use: function () { seen[card.id] = true; card.querySelector('.project-open').click(); } };
        img.onload = function () { thing.art = shrink(img); };
        img.src = card.querySelector('.project-shot img').getAttribute('src');
        things.push(thing);
      });
    });

    player = { x: map.spawn.x, y: map.spawn.y, dir: 1, step: 0, moving: false };
    cat = { x: player.x - 1.4, y: player.y + 0.2, dir: 1, step: 0, moving: false };
    glow = makeGlow(); ring = makeRing();
    atlas = new Image();
    atlas.onload = function () { ground = paintGround(); };
    atlas.src = 'game/atlas.png?v=3';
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

  function makeGlow() {
    var c = document.createElement('canvas'), g = c.getContext('2d');
    c.width = c.height = 128;
    var r = g.createRadialGradient(64, 64, 4, 64, 64, 64);
    r.addColorStop(0, 'rgba(255,170,70,0.34)');
    r.addColorStop(1, 'rgba(255,130,40,0)');
    g.fillStyle = r; g.fillRect(0, 0, 128, 128);
    return c;
  }

  /* The ring under whoever you are controlling, drawn pixel by pixel so it
     stays as blocky as everything else. */
  function makeRing() {
    var c = document.createElement('canvas'), g = c.getContext('2d');
    c.width = 22; c.height = 10;
    for (var y = 0; y < 10; y++) for (var x = 0; x < 22; x++) {
      var d = Math.hypot((x - 10.5) / 10.5, (y - 4.5) / 4.5);
      if (d > 1.02 || d < 0.7) continue;
      g.fillStyle = d > 0.86 ? '#2f9a55' : '#58e08a';
      g.fillRect(x, y, 1, 1);
    }
    return c;
  }

  function roomAt(x) {
    var lobby = map.rooms[0];
    return x < lobby.x - GAP / 2 ? 1 : x >= lobby.x + lobby.w + GAP / 2 ? 2 : 0;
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
    var tile = function (n, x, y, h) { g.drawImage(atlas, n * T, roomAt(x) * T, T, h || T, x * T, y * T, T, h || T); };
    var x, y, n;
    for (y = 0; y < map.h; y++) for (x = 0; x < map.w; x++) {
      if (!open(x, y)) continue;
      /* Mostly plain slabs, with the odd worn, cracked or grated one. */
      n = ((x * 73856093) ^ (y * 19349663)) >>> 3 & 31;
      tile(n < 17 ? 0 : n < 23 ? 1 : n < 27 ? 2 : n < 29 ? 3 : 4, x, y);
    }
    map.gates.forEach(function (t) { if (!t.shut) g.drawImage(atlas, 16, 48, T, T, t.x * T, t.y * T, T, T); });
    g.fillStyle = 'rgba(6,5,12,0.5)';          // shadows fall down and to the right
    for (y = 0; y < map.h; y++) for (x = 0; x < map.w; x++) {
      if (!open(x, y)) continue;
      if (!open(x, y - 1)) g.fillRect(x * T, y * T + 8, T, 5);
      if (!open(x - 1, y)) g.fillRect(x * T, y * T + (open(x, y - 1) ? 0 : 13), 5, T - (open(x, y - 1) ? 0 : 13));
    }
    for (y = 0; y < map.h; y++) for (x = 0; x < map.w; x++) {
      if (!wall(x, y)) continue;
      var r = map.rooms[0], step = x >= r.x && x < r.x + r.w && y >= r.y && y < r.y + r.h;
      tile(step ? 7 : 5, x, y);
      if (!wall(x, y + 1)) g.drawImage(atlas, 96, roomAt(x) * T, T, 8, x * T, (y + 1) * T, T, 8);
    }
    map.gates.forEach(function (t) { if (t.shut) g.drawImage(atlas, 0, 48, T, T, t.x * T, t.y * T, T, T); });
    [[map.rooms[0].x + 3.4, 10.6], [map.rooms[1].x + 3, 8.1], [map.rooms[2].x + map.rooms[2].w - 4, 7.4]].forEach(function (p) {
      var a = ATLAS.skull;
      g.drawImage(atlas, a[0], a[1], a[2], a[3], Math.round(p[0] * T), Math.round(p[1] * T), a[2], a[3]);
    });
    return c;
  }

  /* ---- Input ---------------------------------------------------------- */

  function busy() { return !!document.querySelector('dialog[open]'); }

  function interact() {
    if (!near || busy()) return;
    held = {}; dropStick();
    near.use();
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
      stick.style.left = e.clientX - 60 + 'px';
      stick.style.top = e.clientY - 60 + 'px';
      stick.style.bottom = 'auto';
    });
    canvas.addEventListener('pointermove', function (e) {
      if (e.pointerId !== joy.id) return;
      var dx = e.clientX - joy.ox, dy = e.clientY - joy.oy, d = Math.hypot(dx, dy), k = d > 40 ? 40 / d : 1;
      knob.style.transform = 'translate(' + dx * k + 'px,' + dy * k + 'px)';
      joy.x = d < 8 ? 0 : dx * k / 40;
      joy.y = d < 8 ? 0 : dy * k / 40;
    });
    ['pointerup', 'pointercancel'].forEach(function (n) {
      canvas.addEventListener(n, function (e) { if (e.pointerId === joy.id) dropStick(); });
    });

    act.addEventListener('click', interact);
    root.querySelector('.talk-bye').addEventListener('click', function () { talk.close(); });
    root.querySelector('.game-exit').addEventListener('click', function () {
      history.replaceState(null, '', location.pathname + location.search);
      window.Museum.stop();
    });
    [talk, document.getElementById('project-dialog')].forEach(function (d) {
      d.addEventListener('close', function () { if (running) { updateCount(); canvas.focus(); } });
    });
  }

  /* ---- Update --------------------------------------------------------- */

  function stepOn(who, moving, dt) {
    if (who.moving !== moving) { who.moving = moving; who.step = 0; }
    who.step += dt * (moving ? 11 : 2);
  }

  function update(dt) {
    var dx = (held.right ? 1 : 0) - (held.left ? 1 : 0) + joy.x;
    var dy = (held.down ? 1 : 0) - (held.up ? 1 : 0) + joy.y;
    var d = Math.hypot(dx, dy);
    if (d > 1) { dx /= d; dy /= d; }
    if (d) {
      if (Math.abs(dx) > 0.05) player.dir = dx < 0 ? -1 : 1;
      if (isFree(map, player.x + dx * SPEED * dt, player.y)) player.x += dx * SPEED * dt;
      if (isFree(map, player.x, player.y + dy * SPEED * dt)) player.y += dy * SPEED * dt;
    }
    stepOn(player, !!d, dt);

    /* The cat trails along and ignores furniture, as cats do. */
    var cx = player.x - cat.x, cy = player.y - cat.y, cd = Math.hypot(cx, cy);
    if (cd > 1.3) {
      var pace = Math.min(SPEED * 1.05, (cd - 1.2) * 6) * dt / cd;
      cat.x += cx * pace; cat.y += cy * pace;
      if (Math.abs(cx) > 0.1) cat.dir = cx < 0 ? -1 : 1;
    }
    stepOn(cat, cd > 1.3, dt);

    var best = REACH, found = null;
    things.forEach(function (t) {
      var far = Math.hypot(t.x - player.x, t.y - player.y);
      if (far < best) { best = far; found = t; }
    });
    if (found !== near) {
      near = found;
      prompt.hidden = !near;
      act.disabled = !near;
      act.setAttribute('aria-label', near ? near.verb : 'Look');
      act.classList.toggle('is-talk', !!near && near.verb === 'Talk');
      if (near) promptText.textContent = near.label;
    }

    var here = roomAt(player.x);
    if (here !== room) {
      room = here;
      [1, 0, 2].forEach(function (r, i) { rooms[i].className = r === room ? 'is-here' : ''; });
      stage.textContent = signs[room].name;
      root.style.setProperty('--neon', NEON[room]);
      banner.children[0].textContent = signs[room].name;
      banner.children[1].textContent = signs[room].note;
      banner.classList.add('is-on');
      clearTimeout(bannerTimer);
      bannerTimer = setTimeout(function () { banner.classList.remove('is-on'); }, 2600);
    }
    /* Rooms you aren't in sit in the dark, and come up as you walk in. */
    lit = lit.map(function (v, i) { return v + ((i === room ? 1 : 0) - v) * Math.min(1, dt * 5); });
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
    scale = Math.max(2, Math.round(Math.min(canvas.width, canvas.height) / (T * 13)));
  }

  function rect(color, x, y, w, h) { ctx.fillStyle = color; ctx.fillRect(x, y, w, h); }

  /* A sprite with its feet at (x, y). */
  function sprite(kind, x, y, n, flip) {
    var a = ATLAS[kind], w = a[2], h = a[3];
    if (flip) { ctx.save(); ctx.translate(x * 2, 0); ctx.scale(-1, 1); }
    ctx.drawImage(atlas, a[0] + (n || 0) * w, a[1], w, h, x - w / 2, y - h, w, h);
    if (flip) ctx.restore();
  }

  function body(kind, who, x, y, stand, walk) {
    sprite(kind, x, y, who.moving ? stand + Math.floor(who.step) % walk : Math.floor(who.step) % stand, who.dir < 0);
  }

  function blob(x, y, w) { rect('rgba(6,5,12,0.45)', x - w, y - 2, w * 2, 3); rect('rgba(6,5,12,0.45)', x - w + 2, y - 3, w * 2 - 4, 5); }

  /* Flat, hard shadow thrown down and to the right. */
  function cast(x, y, w, reach) {
    ctx.fillStyle = 'rgba(6,5,12,0.5)';
    ctx.beginPath();
    ctx.moveTo(x + 1, y); ctx.lineTo(x + 1 + reach, y + reach * 0.6); ctx.lineTo(x + w + reach, y + reach * 0.6);
    ctx.lineTo(x + w + reach, y - reach * 0.6); ctx.lineTo(x + w, y - reach * 1.2); ctx.lineTo(x + w, y);
    ctx.fill();
  }

  /* The four corner ticks that mean "this one". */
  function brackets(x, y, w, h) {
    [[x, y, 1, 1], [x + w, y, -1, 1], [x, y + h, 1, -1], [x + w, y + h, -1, -1]].forEach(function (c) {
      [[INK, 1], ['#ffffff', 0]].forEach(function (p) {
        var px = c[0], py = c[1], o = p[1];
        rect(p[0], Math.min(px, px + c[2] * 7) - o, Math.min(py, py + c[3] * 2) - o, 7 + o * 2, 2 + o * 2);
        rect(p[0], Math.min(px, px + c[2] * 2) - o, Math.min(py, py + c[3] * 7) - o, 2 + o * 2, 7 + o * 2);
      });
    });
  }

  function drawStand(t, bob) {
    var x = Math.round(t.slot.x * T), y = Math.round(t.slot.y * T);
    cast(x + 8, y + 47, 40, 10);
    ctx.globalAlpha = t === near ? 0.3 : 0.14;   // the screen lights the floor in front of it
    ctx.fillStyle = t.tint;
    ctx.beginPath(); ctx.moveTo(x + 8, y + 47); ctx.lineTo(x + 48, y + 47); ctx.lineTo(x + 56, y + 62); ctx.lineTo(x, y + 62); ctx.fill();
    ctx.globalAlpha = 1;
    sprite('stand', x + 28, y + 48);
    if (t.art) ctx.drawImage(t.art, x + 6, y + 5, 44, 28);
    if (seen[t.id]) {
      rect(INK, x + 44, y - 2, 11, 10); rect('#58e08a', x + 45, y - 1, 9, 8);
      [[47, 3], [48, 4], [49, 3], [50, 2], [51, 1]].forEach(function (p) { rect(INK, x + p[0], y + p[1], 1, 2); });
    }
    if (t === near) brackets(x - 3 - bob, y - 4 - bob, 62 + bob * 2, 54 + bob * 2);
  }

  function drawPost(p, text, left) {
    var x = Math.round(p.x * T), y = Math.round(p.y * T);
    blob(x + 31, y, 6);
    rect(INK, x + 28, y - 12, 6, 12); rect('#574329', x + 29, y - 12, 4, 11);
    rect(INK, x, y - 27, 62, 16);
    rect('#af9879', x + 1, y - 26, 60, 14); rect('#574329', x + 2, y - 25, 59, 13); rect('#695238', x + 2, y - 25, 58, 11);
    ctx.font = '600 8px "Pixelify Sans", monospace';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = INK; ctx.fillText(text, x + (left ? 35 : 27), y - 18.5);
    ctx.fillStyle = '#fff'; ctx.fillText(text, x + (left ? 35 : 27), y - 19.5);
    for (var i = 0; i < 4; i++) rect(NEON[left ? 1 : 2], left ? x + 4 + i : x + 57 - i, y - 20 - i, 1, i * 2 + 1);
  }

  function draw() {
    var vw = canvas.width / scale, vh = canvas.height / scale, mw = map.w * T, mh = map.h * T;
    var snap = function (n) { return Math.round(n * scale) / scale; };
    var cx = snap(player.x * T - vw / 2), cy = snap(player.y * T - 14 - vh / 2);
    var beat = calm ? 0 : clock, bob = beat * 2.5 % 1 > 0.5 ? 1 : 0;

    ctx.setTransform(scale, 0, 0, scale, 0, 0);
    ctx.imageSmoothingEnabled = false;
    rect('#050409', 0, 0, vw + 1, vh + 1);
    ctx.setTransform(scale, 0, 0, scale, Math.round(-cx * scale), Math.round(-cy * scale));
    ctx.drawImage(ground, 0, 0);

    /* Firelight pools on the floor and barely tints what stands in it, so the
       outlines and dark colours stay dark. */
    var fires = map.props.filter(function (p) { return p.kind === 'brazier'; }).map(function (p, i) {
      return [Math.round(p.x * T) + 8, Math.round(p.y * T) - 20, i];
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

    /* Everything standing on the floor, back to front. */
    var layer = [];
    things.forEach(function (t) {
      if (t.slot) layer.push([t.slot.y + 2.9, function () { drawStand(t, bob); }]);
    });
    map.props.forEach(function (p, i) {
      var a = ATLAS[p.kind], x = Math.round(p.x * T), y = Math.round(p.y * T);
      layer.push([p.y, function () {
        cast(x + 1, y - 1, a[2] - 2, p.kind === 'plant' ? 4 : 8);
        sprite(p.kind, x + a[2] / 2, y);
        if (p.kind === 'brazier') sprite('flame', x + 8, y - 18, Math.floor(beat * 8 + i) % 4);
      }]);
    });
    map.posts.forEach(function (p, i) {
      layer.push([p.y, function () { drawPost(p, signs[i + 1].name, i === 0); }]);
    });
    layer.push([map.ken.y, function () {
      var kx = Math.round(map.ken.x * T), ky = Math.round(map.ken.y * T);
      blob(kx, ky, 7);
      sprite('ken', kx, ky, Math.floor(beat * 2) % 2, player.x < map.ken.x);
      if (near === things[0]) brackets(kx - 13 - bob, ky - 27 - bob, 26 + bob * 2, 29 + bob * 2);
      else if (!seen.ken) { rect(INK, kx - 2, ky - 36 - bob, 5, 10); rect('#ffd75e', kx - 1, ky - 35 - bob, 3, 5); rect('#ffd75e', kx - 1, ky - 29 - bob, 3, 2); }
    }]);
    layer.push([cat.y, function () {
      var x = snap(cat.x * T), y = snap(cat.y * T);
      blob(x, y, 6); body('cat', cat, x, y, 2, 2);
    }]);
    layer.push([player.y, function () {
      var x = snap(player.x * T), y = snap(player.y * T);
      blob(x, y, 7);
      ctx.drawImage(ring, x - 11, y - 6);
      body('player', player, x, y, 2, 4);
    }]);
    layer.sort(function (a, b) { return a[0] - b[0]; }).forEach(function (l) { l[1](); });

    fires.forEach(function (f) {                 // embers
      for (var i = 0; i < 2; i++) {
        var up = (beat * 0.6 + f[2] * 0.37 + i * 0.5) % 1;
        if (!calm) rect(up < 0.5 ? '#ffd75e' : '#e2552a', f[0] + Math.round(Math.sin(up * 7 + f[2]) * 3), f[1] - 10 - Math.round(up * 14), 1, 1);
      }
    });
    light(0.25);

    var lobby = map.rooms[0], from = (lobby.x - GAP / 2) * T, to = (lobby.x + lobby.w + GAP / 2) * T;
    [[from, to - from], [0, from], [to, mw - to]].forEach(function (span, i) {
      rect('rgba(5,4,9,' + (0.66 * (1 - lit[i])).toFixed(3) + ')', span[0], 0, span[1], mh);
    });

    if (near) {                                  // the name hangs over whatever it belongs to
      var half = prompt.offsetWidth / 2 + 8, mx = near.slot ? near.slot.x + 1.75 : near.x;
      var px = (mx * T - cx) * scale / dpr, py = ((near.top * T - 8) - cy) * scale / dpr;
      px = Math.max(half, Math.min(root.clientWidth - half, px));
      prompt.style.transform = 'translate(' + Math.round(px) + 'px,' + Math.round(Math.max(44, py)) + 'px) translate(-50%,-100%)';
    }
  }

  function tick(now) {
    if (!running) return;
    frame = requestAnimationFrame(tick);
    var dt = Math.min((now - last) / 1000, 0.05);
    last = now;
    if (!ground || busy()) return;           // a dialog covers the room; rest
    clock += dt;
    update(dt);
    draw();
  }

  window.Museum = {
    start: function (reducedMotion) {
      if (running) return;
      if (!root) build();
      calm = reducedMotion;
      running = true;
      room = -1;
      root.hidden = false;
      document.documentElement.classList.add('game-on');
      fit(); updateCount();
      canvas.focus();
      last = performance.now();
      frame = requestAnimationFrame(tick);
    },
    stop: function () {
      if (!running) return;
      running = false;
      cancelAnimationFrame(frame);
      held = {}; dropStick();
      document.querySelectorAll('dialog[open]').forEach(function (d) { d.close(); });
      root.hidden = true;
      document.documentElement.classList.remove('game-on');
      var play = document.querySelector('.site-nav .nav-cta');
      if (play) play.focus({ preventScroll: true });
    }
  };
})();
