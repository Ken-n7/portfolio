/* Game mode: the builds as a walk-through museum. Plain canvas, no engine.
   Exhibits are read from the project cards on the page, so adding a card adds
   an exhibit and nothing here needs to change.
   Art: Ninja Adventure asset pack (CC0), packed by build_atlas.py. */

(function () {
  'use strict';

  var T = 16;            // one tile, in art pixels
  var ROWS = 14;         // wall 0-2, floor 3-12, wall 13
  var LOBBY_W = 13;

  /* Two halls either side of a lobby, each two exhibits deep and as long as it
     needs to be. Everything is in tiles. Room 0 is the lobby, 1 and 2 the halls. */
  function buildMap(mainCount, sideCount) {
    var cols = [mainCount, sideCount].map(function (n) { return Math.max(1, Math.ceil(n / 2)); });
    var widths = cols.map(function (c) { return c * 5 + 1; });
    var left = { x: 1, w: widths[0] };
    var lobby = { x: left.x + left.w + 1, w: LOBBY_W };
    var right = { x: lobby.x + lobby.w + 1, w: widths[1] };
    var rooms = [lobby, left, right];
    var w = right.x + right.w + 1;
    var floor = new Uint8Array(w * ROWS);

    rooms.forEach(function (r) {
      for (var y = 3; y < ROWS - 1; y++) for (var x = r.x; x < r.x + r.w; x++) floor[y * w + x] = 1;
    });
    [lobby.x - 1, right.x - 1].forEach(function (x) {
      for (var y = 4; y <= 6; y++) floor[y * w + x] = 1;
    });

    var blocks = [];     // furniture you can't walk through
    var slots = [mainCount, sideCount].map(function (count, side) {
      var room = rooms[side + 1], list = [];
      for (var i = 0; i < count; i++) {
        var x = room.x + 1.5 + (i % cols[side]) * 5;
        var hung = i < cols[side];           // first row on the wall, second on stands
        list.push({ x: x, y: hung ? 0.8 : 7, hung: hung, useX: x + 1.5, useY: hung ? 3.7 : 9.9 });
        if (!hung) blocks.push({ x: x, y: 8.3, w: 3, h: 0.9 });
      }
      return list;
    });

    var mid = lobby.x + lobby.w / 2, end = lobby.x + lobby.w;
    var props = [
      { kind: 'plant', x: lobby.x + 0.2, y: 12.8 }, { kind: 'plant', x: end - 1.2, y: 12.8 },
      { kind: 'orb', x: lobby.x + 0.2, y: 8.2 }, { kind: 'orb', x: end - 1.2, y: 8.2 },
      { kind: 'crate', x: left.x + 0.1, y: 12.8 }, { kind: 'barrel', x: left.x + 1.1, y: 12.9 },
      { kind: 'barrel', x: right.x + right.w - 1.1, y: 12.8 }
    ];
    props.forEach(function (p) { blocks.push({ x: p.x + 0.05, y: p.y - 0.7, w: 0.9, h: 0.6 }); });
    var ken = { x: mid, y: 5.6 };
    blocks.push({ x: ken.x - 0.4, y: ken.y - 0.45, w: 0.8, h: 0.5 });

    return { w: w, h: ROWS, floor: floor, rooms: rooms, slots: slots, blocks: blocks,
             props: props, ken: ken, spawn: { x: mid, y: 8 } };
  }

  /* Can someone standing with their feet at (x, y) be there? */
  function isFree(map, x, y) {
    var l = x - 0.3, r = x + 0.3, t = y - 0.35, b = y;
    var inside = [[l, t], [r, t], [l, b], [r, b]].every(function (p) {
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

  var ATLAS = {
    cat: [0, 80], fire: [32, 80], knight: [192, 0], ken: [144, 64],
    plant: [0, 96, 16, 32], crate: [16, 96, 16, 16], barrel: [32, 96, 16, 16], orb: [48, 96, 16, 16]
  };
  var RIM = ['#6d4250', '#3f4685', '#6a3a80'];
  var SPEED = 5.4;       // tiles per second
  var DIRS = { down: 0, up: 1, left: 2, right: 3 };
  var KEYS = { ArrowUp: 'up', KeyW: 'up', ArrowDown: 'down', KeyS: 'down',
               ArrowLeft: 'left', KeyA: 'left', ArrowRight: 'right', KeyD: 'right' };

  var root, canvas, ctx, prompt, promptText, banner, count, act, stick, knob, talk;
  var atlas, map, ground, glow, things, signs;
  var player, cat, near, room, seen = {}, held = {}, joy = { id: null, x: 0, y: 0 };
  var running = false, calm = false, frame = 0, last = 0, clock = 0, scale = 4, bannerTimer = 0;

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
      '<div class="game-top"><p class="game-count"></p><button type="button" class="btn btn-ghost game-exit">Site mode</button></div>' +
      '<div class="game-banner" aria-live="polite"><strong></strong><span></span></div>' +
      '<p class="game-prompt" aria-live="polite" hidden><kbd>E</kbd> <span></span></p>' +
      '<div class="game-stick" aria-hidden="true"><i></i></div>' +
      '<button type="button" class="game-act" disabled>Look</button>' +
      '<dialog class="game-talk" aria-labelledby="talk-name"><div class="talk-face" aria-hidden="true"></div>' +
      '<div class="talk-body"><h2 id="talk-name">Ken</h2><p>Hey, welcome in. Main Quests are through the left door, Side Quests through the right. If something here gives you an idea, message me.</p>' +
      '<div class="talk-links"></div><button type="button" class="btn btn-ghost talk-bye">Keep exploring</button></div></dialog>';
    document.body.appendChild(root);

    var $ = function (s) { return root.querySelector(s); };
    canvas = $('.game-view'); ctx = canvas.getContext('2d');
    prompt = $('.game-prompt'); promptText = $('.game-prompt span');
    banner = $('.game-banner'); count = $('.game-count');
    act = $('.game-act'); stick = $('.game-stick'); knob = $('.game-stick i'); talk = $('.game-talk');
    /* The page already has these links; copy them so there is one place to edit. */
    ['.contact-actions .btn-primary', '.hero-socials'].forEach(function (s) {
      $('.talk-links').appendChild(document.querySelector(s).cloneNode(true));
    });

    var halls = [sectionInfo('work'), sectionInfo('side-quests')];
    signs = [{ name: 'Lobby', note: 'Talk to Ken, or pick a door' }].concat(halls);
    map = buildMap(halls[0].cards.length, halls[1].cards.length);
    things = [{ x: map.ken.x, y: map.ken.y + 0.6, label: 'Talk to Ken', verb: 'Talk',
                use: function () { talk.showModal(); } }];
    halls.forEach(function (hall, h) {
      hall.cards.forEach(function (card, i) {
        var slot = map.slots[h][i], img = new Image();
        var name = card.querySelector('.project-name').textContent.trim();
        var thing = { x: slot.useX, y: slot.useY, slot: slot, label: name, verb: 'Look', id: card.id, art: null,
                      use: function () { seen[card.id] = true; card.querySelector('.project-open').click(); } };
        img.onload = function () { thing.art = shrink(img); };
        img.src = card.querySelector('.project-shot img').getAttribute('src');
        things.push(thing);
      });
    });

    player = { x: map.spawn.x, y: map.spawn.y, dir: 0, step: 0 };
    cat = { x: player.x - 1, y: player.y + 0.3, dir: 1, step: 0 };
    glow = makeGlow();
    atlas = new Image();
    atlas.onload = function () { ground = paintGround(); };
    atlas.src = 'game/atlas.png?v=1';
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
    r.addColorStop(0, 'rgba(255,180,90,0.42)');
    r.addColorStop(1, 'rgba(255,150,60,0)');
    g.fillStyle = r; g.fillRect(0, 0, 128, 128);
    return c;
  }

  function roomAt(x) {
    for (var i = 1; i < 3; i++) {
      var r = map.rooms[i];
      if (x >= r.x - (i === 1 ? 1 : 0) && x < r.x + r.w + (i === 2 ? 1 : 0)) return i;
    }
    return 0;
  }

  /* Walls and floor never change, so they are drawn once. */
  function paintGround() {
    var c = document.createElement('canvas'), g = c.getContext('2d');
    c.width = map.w * T; c.height = map.h * T;
    var open = function (x, y) { return x >= 0 && y >= 0 && x < map.w && y < map.h && map.floor[y * map.w + x]; };
    for (var y = 0; y < map.h; y++) for (var x = 0; x < map.w; x++) {
      var r = roomAt(x), px = x * T, py = y * T;
      if (open(x, y)) {
        var col = (x - map.rooms[r].x + 4) % 4;
        g.drawImage(atlas, r * 64 + col * T, ((y - 3) % 4) * T, T, T, px, py, T, T);
        if (!open(x, y - 1)) { g.fillStyle = 'rgba(10,7,22,0.35)'; g.fillRect(px, py, T, 5); }
        continue;
      }
      var tile = open(x, y + 1) ? 2 : open(x, y + 2) ? 1 : 0;   // brick faces the room
      g.drawImage(atlas, r * 48 + tile * T, 64, T, T, px, py, T, T);
      if (tile) continue;
      g.fillStyle = RIM[r];
      if (open(x + 1, y)) g.fillRect(px + T - 2, py, 2, T);
      if (open(x - 1, y)) g.fillRect(px, py, 2, T);
      if (open(x, y - 1)) g.fillRect(px, py, T, 2);
    }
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

  function face(who, dx, dy) {
    who.dir = Math.abs(dx) > Math.abs(dy) ? (dx < 0 ? DIRS.left : DIRS.right) : (dy < 0 ? DIRS.up : DIRS.down);
  }

  function update(dt) {
    var dx = (held.right ? 1 : 0) - (held.left ? 1 : 0) + joy.x;
    var dy = (held.down ? 1 : 0) - (held.up ? 1 : 0) + joy.y;
    var d = Math.hypot(dx, dy);
    if (d > 1) { dx /= d; dy /= d; }
    if (d) {
      face(player, dx, dy);
      player.step += dt * 9;
      if (isFree(map, player.x + dx * SPEED * dt, player.y)) player.x += dx * SPEED * dt;
      if (isFree(map, player.x, player.y + dy * SPEED * dt)) player.y += dy * SPEED * dt;
    } else player.step = 0;

    /* The cat trails along and ignores furniture, as cats do. */
    var cx = player.x - cat.x, cy = player.y - cat.y, cd = Math.hypot(cx, cy);
    if (cd > 1.3) {
      var pace = Math.min(SPEED * 1.05, (cd - 1.2) * 6) * dt / cd;
      cat.x += cx * pace; cat.y += cy * pace; cat.step += dt * 8;
      if (Math.abs(cx) > 0.1) cat.dir = cx < 0 ? -1 : 1;
    }

    var best = REACH, found = null;
    things.forEach(function (t) {
      var far = Math.hypot(t.x - player.x, t.y - player.y);
      if (far < best) { best = far; found = t; }
    });
    if (found !== near) {
      near = found;
      prompt.hidden = !near;
      act.disabled = !near;
      act.textContent = near ? near.verb : 'Look';
      if (near) promptText.textContent = near.label;
    }

    var here = roomAt(player.x);
    if (here !== room) {
      room = here;
      banner.children[0].textContent = signs[room].name;
      banner.children[1].textContent = signs[room].note;
      banner.classList.add('is-on');
      clearTimeout(bannerTimer);
      bannerTimer = setTimeout(function () { banner.classList.remove('is-on'); }, 2600);
    }
  }

  function updateCount() {
    count.textContent = 'Seen ' + Object.keys(seen).length + ' / ' + (things.length - 1);
  }

  /* ---- Draw ----------------------------------------------------------- */

  function fit() {
    if (!running) return;
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(root.clientWidth * dpr);
    canvas.height = Math.round(root.clientHeight * dpr);
    scale = Math.max(2, Math.round(Math.min(canvas.width, canvas.height) / (T * 13)));
  }

  function rect(color, x, y, w, h) { ctx.fillStyle = color; ctx.fillRect(x, y, w, h); }

  function sprite(at, sx, sy, w, h, x, y) {
    ctx.drawImage(atlas, at[0] + sx, at[1] + sy, w, h, x, y, w, h);
  }

  function shadow(x, y, w) {
    ctx.fillStyle = 'rgba(10,7,22,0.35)';
    ctx.beginPath(); ctx.ellipse(x, y, w, w / 2.6, 0, 0, 7); ctx.fill();
  }

  function drawFrame(t, bob) {
    var s = t.slot, x = Math.round(s.x * T), y = Math.round(s.y * T), on = t === near;
    if (!s.hung) {
      shadow(x + 24, y + 36, 24);
      rect('#0d0916', x + 7, y + 30, 5, 7); rect('#0d0916', x + 36, y + 30, 5, 7);
      rect('#8a4f34', x + 8, y + 30, 3, 6); rect('#8a4f34', x + 37, y + 30, 3, 6);
    }
    rect('#0d0916', x - 1, y - 1, 50, 34);
    rect(on ? '#ffe08a' : '#b06a3c', x, y, 48, 32);
    rect(on ? '#ffc44d' : '#7a4430', x, y + 30, 48, 2);
    rect('#0d0916', x + 2, y + 2, 44, 28);
    if (t.art) ctx.drawImage(t.art, x + 2, y + 2, 44, 28);
    if (seen[t.id]) { rect('#0d0916', x + 39, y - 3, 10, 8); rect('#7ee08a', x + 40, y - 2, 8, 6); rect('#0d0916', x + 42, y, 1, 2); rect('#0d0916', x + 43, y + 1, 1, 2); rect('#0d0916', x + 44, y, 1, 1); rect('#0d0916', x + 45, y - 1, 1, 1); }
    if (on) pointer(x + 24, y - 5 - bob);
  }

  function pointer(x, y) {
    rect('#0d0916', x - 4, y - 5, 8, 4); rect('#0d0916', x - 3, y - 2, 6, 2); rect('#0d0916', x - 2, y - 1, 4, 2);
    rect('#ffc44d', x - 3, y - 4, 6, 2); rect('#ffc44d', x - 2, y - 2, 4, 1); rect('#ffc44d', x - 1, y - 1, 2, 1);
  }

  function drawSign(x, text, left) {
    rect('#0d0916', x - 1, 18, 84, 16);
    rect('#b06a3c', x, 19, 82, 14);
    rect('#7a4430', x, 31, 82, 2);
    ctx.fillStyle = '#fff1cf';
    ctx.font = '700 10px "Pixelify Sans", monospace';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(text, x + (left ? 46 : 36), 25.5);
    for (var i = 0; i < 4; i++) rect('#ffc44d', left ? x + 5 + i : x + 76 - i, 25 - i, 1, i * 2 + 1);
  }

  function draw() {
    var vw = canvas.width / scale, vh = canvas.height / scale, mw = map.w * T, mh = map.h * T;
    var cam = function (p, v, m) { return v >= m ? (m - v) / 2 : Math.max(0, Math.min(m - v, p - v / 2)); };
    var snap = function (n) { return Math.round(n * scale) / scale; };
    var cx = snap(cam(player.x * T, vw, mw)), cy = snap(cam(player.y * T - 18, vh, mh));
    var beat = calm ? 0 : clock, bob = Math.round(Math.sin(beat * 5));

    ctx.setTransform(scale, 0, 0, scale, 0, 0);
    ctx.imageSmoothingEnabled = false;
    rect('#0d0916', 0, 0, vw + 1, vh + 1);
    ctx.setTransform(scale, 0, 0, scale, Math.round(-cx * scale), Math.round(-cy * scale));
    ctx.drawImage(ground, 0, 0);

    var lobby = map.rooms[0], torches = [lobby.x + lobby.w / 2];
    drawSign(lobby.x * T + 6, signs[1].name, true);
    drawSign((lobby.x + lobby.w) * T - 88, signs[2].name, false);
    [1, 2].forEach(function (i) {
      for (var x = map.rooms[i].x + 5.5; x < map.rooms[i].x + map.rooms[i].w - 1; x += 5) torches.push(x);
    });
    torches.forEach(function (x, i) {
      var px = Math.round(x * T);
      rect('#0d0916', px - 3, 32, 6, 8); rect('#8a4f34', px - 2, 33, 4, 6);
      sprite(ATLAS.fire, (Math.floor(beat * 7 + i) % 4 + 1) * 12, 0, 12, 12, px - 6, 22);
    });

    /* Everything standing on the floor, back to front. */
    var layer = [];
    things.forEach(function (t) {
      if (t.slot) layer.push([t.slot.hung ? 0 : t.slot.y + 2.2, function () { drawFrame(t, bob); }]);
    });
    map.props.forEach(function (p) {
      var a = ATLAS[p.kind];
      layer.push([p.y, function () { sprite(a, 0, 0, a[2], a[3], Math.round(p.x * T), Math.round(p.y * T) - a[3]); }]);
    });
    layer.push([map.ken.y, function () {
      var kx = Math.round(map.ken.x * T), ky = Math.round(map.ken.y * T);
      shadow(kx, ky - 1, 7);
      sprite(ATLAS.ken, 0, 0, T, T, kx - 8, ky - 16);
      if (near === things[0]) pointer(kx, ky - 19 - bob);
      else { rect('#0d0916', kx - 2, ky - 27 - bob, 4, 9); rect('#ffc44d', kx - 1, ky - 26 - bob, 2, 4); rect('#ffc44d', kx - 1, ky - 21 - bob, 2, 2); }
    }]);
    layer.push([cat.y, function () {
      var x = snap(cat.x * T), y = snap(cat.y * T);
      shadow(x, y - 1, 5);
      ctx.save(); ctx.translate(x, y - 15); ctx.scale(cat.dir, 1);
      sprite(ATLAS.cat, (Math.floor(cat.step) % 2) * T, 0, T, T, -8, 0);
      ctx.restore();
    }]);
    layer.push([player.y, function () {
      var x = snap(player.x * T), y = snap(player.y * T);
      shadow(x, y - 1, 7);
      sprite(ATLAS.knight, player.dir * T, (Math.floor(player.step) % 4) * T, T, T, x - 8, y - 16);
    }]);
    layer.sort(function (a, b) { return a[0] - b[0]; }).forEach(function (l) { l[1](); });

    ctx.globalCompositeOperation = 'lighter';
    torches.forEach(function (x, i) {
      var r = 62 + Math.sin(beat * 6 + i * 2) * 3;
      ctx.drawImage(glow, x * T - r, 34 - r, r * 2, r * 2);
    });
    ctx.globalCompositeOperation = 'source-over';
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
