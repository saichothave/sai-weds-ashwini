(function () {
  const rand = (a, b) => a + Math.random() * (b - a);

  // Twinkling gold dots
  document.querySelectorAll('.twinkles').forEach((box) => {
    const n = +box.dataset.count || 15;
    for (let i = 0; i < n; i++) {
      const s = document.createElement('i');
      s.style.left = rand(0, 100) + '%';
      s.style.top = rand(0, 100) + '%';
      s.style.setProperty('--sz', rand(3, 8).toFixed(1) + 'px');
      s.style.animationDelay = rand(0, 4).toFixed(2) + 's';
      s.style.animationDuration = rand(2, 4.5).toFixed(2) + 's';
      box.appendChild(s);
    }
  });

  // Rising hearts
  document.querySelectorAll('.hearts-rise').forEach((box) => {
    const n = +box.dataset.count || 8;
    for (let i = 0; i < n; i++) {
      const h = document.createElement('i');
      h.textContent = '❤';
      h.style.left = rand(5, 95) + '%';
      h.style.fontSize = rand(10, 22).toFixed(0) + 'px';
      h.style.animationDelay = rand(0, 6).toFixed(2) + 's';
      h.style.animationDuration = rand(5, 9).toFixed(2) + 's';
      box.appendChild(h);
    }
  });

  // Falling petals
  const petals = document.getElementById('petals');
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function spawnPetal() {
    if (document.hidden) return;
    const p = document.createElement('i');
    p.className = Math.random() < 0.3 ? 'petal gold' : 'petal';
    p.style.left = rand(0, 100) + 'vw';
    p.style.setProperty('--drift', rand(-120, 120).toFixed(0) + 'px');
    p.style.setProperty('--spin', rand(180, 720).toFixed(0) + 'deg');
    p.style.setProperty('--sz', rand(10, 18).toFixed(0) + 'px');
    p.style.animationDuration = rand(7, 13).toFixed(2) + 's';
    p.addEventListener('animationend', () => p.remove());
    petals.appendChild(p);
  }

  // Gate / music
  const gate = document.getElementById('gate');
  const openBtn = document.getElementById('openInvite');
  const toggle = document.getElementById('musicToggle');
  const ytEl = document.getElementById('ytPlayer');
  const videoId = ytEl.dataset.video;
  let player = null;
  let ready = false;
  let wantPlay = false;
  let playing = false;

  function setPlaying(on) {
    playing = on;
    toggle.classList.toggle('playing', on);
  }

  window.onYouTubeIframeAPIReady = function () {
    player = new YT.Player('ytPlayer', {
      videoId: videoId,
      playerVars: { autoplay: 0, controls: 1, loop: 1, playlist: videoId, playsinline: 1, rel: 0, modestbranding: 1 },
      events: {
        onReady: () => { ready = true; player.setVolume(70); if (wantPlay) player.playVideo(); },
        onStateChange: (e) => {
          if (e.data === YT.PlayerState.PLAYING) setPlaying(true);
          else if (e.data === YT.PlayerState.PAUSED) setPlaying(false);
          else if (e.data === YT.PlayerState.ENDED) player.playVideo();
        }
      }
    });
  };
  const ytScript = document.createElement('script');
  ytScript.src = 'https://www.youtube.com/iframe_api';
  document.head.appendChild(ytScript);

  function playMusic() {
    wantPlay = true;
    if (ready) player.playVideo();
  }
  function pauseMusic() {
    wantPlay = false;
    if (ready) player.pauseVideo();
    setPlaying(false);
  }

  openBtn.addEventListener('click', () => {
    gate.classList.add('open');
    document.body.classList.remove('locked');
    playMusic();
    setTimeout(() => gate.classList.add('gone'), 1600);
    armAutoScroll(2600);
    if (!reduce) {
      for (let i = 0; i < 12; i++) setTimeout(spawnPetal, i * 120);
      setInterval(spawnPetal, 900);
    }
  });

  // Gently scroll through the invitation after it opens; any user input stops it for good.
  // Stop listeners are armed immediately so input during the start delay also cancels it.
  const stopEvents = ['wheel', 'touchstart', 'mousedown', 'keydown'];
  let autoScrolling = false;
  let autoScrollCancelled = false;
  let autoScrollTimer = null;
  function stopAutoScroll() {
    autoScrolling = false;
    autoScrollCancelled = true;
    clearTimeout(autoScrollTimer);
    stopEvents.forEach((ev) => window.removeEventListener(ev, stopAutoScroll));
  }
  function armAutoScroll(delay) {
    if (reduce || autoScrollCancelled || autoScrollTimer) return;
    stopEvents.forEach((ev) => window.addEventListener(ev, stopAutoScroll, { passive: true }));
    autoScrollTimer = setTimeout(startAutoScroll, delay);
  }
  function startAutoScroll() {
    if (reduce || autoScrolling || autoScrollCancelled) return;
    autoScrolling = true;
    const speed = 45; // px per second
    let y = window.scrollY;
    let last = performance.now();
    function step(now) {
      if (!autoScrolling) return;
      y += (speed * (now - last)) / 1000;
      last = now;
      const max = document.documentElement.scrollHeight - window.innerHeight;
      if (y >= max) { window.scrollTo({ top: max, behavior: 'instant' }); stopAutoScroll(); return; }
      window.scrollTo({ top: y, behavior: 'instant' });
      requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  toggle.addEventListener('click', () => {
    if (playing || wantPlay) pauseMusic();
    else playMusic();
  });

  // Countdown to wedding: 11 Feb 2027, 12:30 PM IST
  const target = new Date('2027-02-11T12:30:00+05:30').getTime();
  const pad = (n) => String(n).padStart(2, '0');
  const els = {
    d: document.getElementById('cd-days'),
    h: document.getElementById('cd-hours'),
    m: document.getElementById('cd-mins'),
    s: document.getElementById('cd-secs')
  };
  function tick() {
    const diff = Math.max(0, target - Date.now());
    els.d.textContent = pad(Math.floor(diff / 86400000));
    els.h.textContent = pad(Math.floor((diff % 86400000) / 3600000));
    els.m.textContent = pad(Math.floor((diff % 3600000) / 60000));
    els.s.textContent = pad(Math.floor((diff % 60000) / 1000));
  }
  tick();
  setInterval(tick, 1000);

  // Scroll reveal
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('visible'); io.unobserve(e.target); }
    });
  }, { threshold: 0.15 });
  document.querySelectorAll('.reveal').forEach((el) => io.observe(el));

  // 3D tilt on cards (pointer devices only)
  if (window.matchMedia('(hover: hover)').matches) {
    document.querySelectorAll('.event-card, .photo-frame, .couple-frame').forEach((el) => {
      el.addEventListener('mousemove', (e) => {
        const r = el.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - 0.5;
        const y = (e.clientY - r.top) / r.height - 0.5;
        el.style.setProperty('--rx', (-y * 8).toFixed(2) + 'deg');
        el.style.setProperty('--ry', (x * 8).toFixed(2) + 'deg');
      });
      el.addEventListener('mouseleave', () => {
        el.style.setProperty('--rx', '0deg');
        el.style.setProperty('--ry', '0deg');
      });
    });
  }

  // Confetti burst
  function confetti() {
    const box = document.getElementById('confetti');
    const colors = ['#d4a843', '#f1d98b', '#e85d8a', '#7a1f2b', '#ffb6c8'];
    for (let i = 0; i < 70; i++) {
      const c = document.createElement('i');
      c.style.left = rand(10, 90) + '%';
      c.style.background = colors[i % colors.length];
      c.style.setProperty('--x', rand(-160, 160).toFixed(0) + 'px');
      c.style.setProperty('--r', rand(-720, 720).toFixed(0) + 'deg');
      c.style.animationDelay = rand(0, 0.4).toFixed(2) + 's';
      c.addEventListener('animationend', () => c.remove());
      box.appendChild(c);
    }
  }

  // Scratch card
  const canvas = document.getElementById('scratchCanvas');
  const ctx = canvas.getContext('2d');
  let drawing = false;
  let cleared = false;

  function paintCover() {
    const rect = canvas.getBoundingClientRect();
    const dpr = window.devicePixelRatio || 1;
    canvas.width = rect.width * dpr;
    canvas.height = rect.height * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const g = ctx.createLinearGradient(0, 0, rect.width, rect.height);
    g.addColorStop(0, '#b8892f');
    g.addColorStop(0.5, '#f1d98b');
    g.addColorStop(1, '#a77f2c');
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = g;
    ctx.fillRect(0, 0, rect.width, rect.height);
    ctx.fillStyle = '#7a1f2b';
    ctx.font = '600 20px "Cormorant Garamond", serif';
    ctx.textAlign = 'center';
    ctx.fillText(canvas.dataset.label || '✦ Scratch Here ✦', rect.width / 2, rect.height / 2 + 6);
  }

  function pos(e) {
    const rect = canvas.getBoundingClientRect();
    const p = e.touches ? e.touches[0] : e;
    return { x: p.clientX - rect.left, y: p.clientY - rect.top };
  }

  function scratch(e) {
    if (!drawing || cleared) return;
    e.preventDefault();
    const { x, y } = pos(e);
    ctx.globalCompositeOperation = 'destination-out';
    ctx.beginPath();
    ctx.arc(x, y, 22, 0, Math.PI * 2);
    ctx.fill();
  }

  function checkCleared() {
    if (cleared) return;
    const data = ctx.getImageData(0, 0, canvas.width, canvas.height).data;
    let clear = 0;
    for (let i = 3; i < data.length; i += 32) if (data[i] === 0) clear++;
    if (clear / (data.length / 32) > 0.5) {
      cleared = true;
      canvas.classList.add('cleared');
      confetti();
    }
  }

  canvas.addEventListener('mousedown', (e) => { drawing = true; scratch(e); });
  canvas.addEventListener('touchstart', (e) => { drawing = true; scratch(e); }, { passive: false });
  canvas.addEventListener('mousemove', scratch);
  canvas.addEventListener('touchmove', scratch, { passive: false });
  ['mouseup', 'mouseleave', 'touchend'].forEach((ev) =>
    canvas.addEventListener(ev, () => { if (drawing) { drawing = false; checkCleared(); } })
  );

  paintCover();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { if (!cleared) paintCover(); });
})();
