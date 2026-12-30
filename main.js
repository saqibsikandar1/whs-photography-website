(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];

  /* Page curtain: fade in now, fade out when leaving to another page of the site */
  addEventListener('pageshow', e => { if (e.persisted) document.body.classList.remove('leaving'); });
  $$('a[href^="/"]').forEach(a => a.addEventListener('click', e => {
    if (reduce || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank') return;
    const url = new URL(a.href);
    if (url.pathname === location.pathname && url.hash) return;
    e.preventDefault();
    document.body.classList.add('leaving');
    setTimeout(() => { location.href = a.href; }, 320);
  }));

  /* Header: solid after the top, hides on scroll down, returns on scroll up */
  const header = $('.site-header');
  const hero = $('.hero');
  let lastY = scrollY;
  const onHeader = () => {
    const y = scrollY;
    header.classList.toggle('is-solid', y > 40);
    const limit = hero ? hero.offsetHeight * 0.6 : 240;
    const goingDown = y > lastY && y > limit;
    header.classList.toggle('is-hidden', goingDown && !document.body.classList.contains('menu-open'));
    lastY = y;
  };

  /* Mobile menu */
  const burger = $('.burger'), menu = $('.mobile-menu');
  const setMenu = open => {
    burger.setAttribute('aria-expanded', open);
    menu.classList.toggle('open', open);
    menu.setAttribute('aria-hidden', !open);
    document.body.classList.toggle('menu-open', open);
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));

  /* Hero frames: crossfade with slow drift */
  const frames = $$('.hero .frame');
  let fi = 0;
  if (!reduce && frames.length > 1) setInterval(() => {
    frames[fi].classList.remove('is-on');
    fi = (fi + 1) % frames.length;
    void frames[fi].offsetWidth;
    frames[fi].classList.add('is-on');
  }, 6500);

  /* Film grain texture */
  (() => {
    const cv = document.createElement('canvas'); cv.width = cv.height = 180;
    const ctx = cv.getContext('2d'), img = ctx.createImageData(180, 180);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = Math.random() * 255;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 255;
    }
    ctx.putImageData(img, 0, 0);
    document.documentElement.style.setProperty('--noise', `url(${cv.toDataURL()})`);
  })();

  /* Reveal on scroll */
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
  $$('[data-reveal],[data-split]').forEach(el => io.observe(el));

  /* Parallax + scroll-driven film strips */
  const para = $$('[data-parallax]');
  const bgs = $$('[data-bgparallax]');
  const strips = $$('[data-strip]');
  const onScrollFx = () => {
    if (reduce) return;
    const vh = innerHeight;
    para.forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.bottom < -100 || r.top > vh + 100) return;
      const d = (r.top + r.height / 2 - vh / 2) * parseFloat(el.dataset.parallax);
      el.style.transform = `translate3d(0,${d.toFixed(1)}px,0)`;
    });
    bgs.forEach(el => {
      const box = el.parentElement.getBoundingClientRect();
      if (box.bottom < 0 || box.top > vh) return;
      const p = (box.top + box.height / 2 - vh / 2) / (vh + box.height);
      el.style.transform = `translate3d(0,${(p * box.height * 0.3).toFixed(1)}px,0)`;
    });
    strips.forEach(el => {
      const r = el.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      const track = el.firstElementChild;
      const span = track.scrollWidth / 2 - el.clientWidth * 0.2;
      const p = 1 - (r.top + r.height) / (vh + r.height); // 0..1 while on screen
      const x = el.dataset.strip === 'left' ? -p * span * 0.6 : -(1 - p) * span * 0.6;
      track.style.transform = `translate3d(${x.toFixed(1)}px,0,0)`;
    });
  };

  let ticking = false;
  addEventListener('scroll', () => {
    if (ticking) return; ticking = true;
    requestAnimationFrame(() => { onHeader(); onScrollFx(); ticking = false; });
  }, { passive: true });
  addEventListener('resize', onScrollFx);
  onHeader(); onScrollFx();

  /* Portfolio filter chips */
  const chips = $$('.chip');
  chips.forEach(c => c.addEventListener('click', () => {
    chips.forEach(x => x.classList.toggle('is-on', x === c));
    const f = c.dataset.filter;
    $$('.pf-row').forEach(row => {
      const show = f === 'all' || row.dataset.cat === f;
      row.classList.toggle('is-out', !show);
      if (show) $$('[data-reveal]', row).forEach(el => el.classList.add('in'));
    });
    onScrollFx();
  }));

  /* Lightbox */
  const lb = $('.lightbox'), lbImg = $('img', lb), lbCount = $('.lb-count', lb);
  const items = $$('[data-full]');
  let cur = 0;
  const show = i => {
    cur = (i + items.length) % items.length;
    const el = items[cur];
    lbImg.src = el.dataset.full;
    lbImg.alt = ($('img', el) || {}).alt || '';
    lbCount.textContent = `${cur + 1} / ${items.length}`;
  };
  const open = i => { show(i); lb.classList.add('open'); lb.setAttribute('aria-hidden', 'false'); document.body.style.overflow = 'hidden'; };
  const close = () => { lb.classList.remove('open'); lb.setAttribute('aria-hidden', 'true'); document.body.style.overflow = ''; };
  items.forEach((el, i) => el.addEventListener('click', e => { e.preventDefault(); open(i); }));
  $('.lb-close', lb).addEventListener('click', close);
  $('.lb-prev', lb).addEventListener('click', () => show(cur - 1));
  $('.lb-next', lb).addEventListener('click', () => show(cur + 1));
  lb.addEventListener('click', e => { if (e.target === lb) close(); });
  let tx = null;
  lb.addEventListener('touchstart', e => { tx = e.touches[0].clientX; }, { passive: true });
  lb.addEventListener('touchend', e => {
    if (tx === null) return;
    const dx = e.changedTouches[0].clientX - tx; tx = null;
    if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1));
  });
  addEventListener('keydown', e => {
    if (!lb.classList.contains('open')) return;
    if (e.key === 'Escape') close();
    if (e.key === 'ArrowLeft') show(cur - 1);
    if (e.key === 'ArrowRight') show(cur + 1);
  });

  /* Inquiry form (home and contact): validates, then FormSubmit emails it to the studio.
     If that fails, the visitor gets a link to send the same inquiry from their own email app. */
  const form = $('#inquiry');
  if (form) {
    const want = new URLSearchParams(location.search).get('service');
    if (want && [...form.service.options].some(o => o.text === want)) form.service.value = want;
    const pick = v => $$('[name=package]', form).forEach(r => { r.checked = r.value === v; });
    $$('[data-package]').forEach(a => a.addEventListener('click', () => pick(a.dataset.package)));
    const STUDIO = 'wajahearts@gmail.com';
    form.addEventListener('submit', async e => {
      e.preventDefault();
      const btn = $('button[type=submit]', form);
      if (btn.disabled) return;
      const note = $('.form-note', form);
      let ok = true;
      ['names', 'email'].forEach(n => {
        const f = form[n];
        const bad = !f.value.trim() || (n === 'email' && !/^\S+@\S+\.\S+$/.test(f.value));
        f.classList.toggle('invalid', bad); if (bad) ok = false;
      });
      if (!ok) { note.textContent = 'Please add your names and a valid email.'; return; }
      const v = n => form[n].value.trim() || 'Not given';
      const body = [
        `Names: ${v('names')}`, `Email: ${v('email')}`, `Phone: ${v('phone')}`,
        `Wedding date: ${v('date')}`, `Venue / city: ${v('venue')}`, `Service: ${form.service.value || 'Not sure yet'}`,
        `Package: ${form.package.value || 'Not sure yet'}`,
        '', v('message')
      ].join('\n');
      const subject = `Wedding inquiry: ${v('names')}`;
      const label = btn.textContent;
      btn.disabled = true; btn.textContent = 'Sending…'; note.textContent = '';
      const stop = new AbortController();
      const timer = setTimeout(() => stop.abort(), 20000);
      try {
        const res = await fetch(`https://formsubmit.co/ajax/${STUDIO}`, {
          method: 'POST', signal: stop.signal,
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify({
            _subject: subject, _template: 'table', _honey: form._honey.value,
            name: v('names'), email: v('email'), phone: v('phone'), 'wedding date': v('date'),
            venue: v('venue'), service: form.service.value || 'Not sure yet',
            package: form.package.value || 'Not sure yet', message: v('message')
          })
        });
        const out = await res.json();
        if (!res.ok || String(out.success) !== 'true') throw new Error(out.message || res.status);
        form.reset();
        note.textContent = 'Thank you! Your inquiry has been sent. We’ll be in touch soon.';
      } catch (err) {
        console.warn('Inquiry not sent:', err.message);
        const link = document.createElement('a');
        link.href = `mailto:${STUDIO}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
        link.textContent = 'Email it to us instead';
        link.style.textDecoration = 'underline';
        note.replaceChildren('Sorry, that didn’t go through. ', link, '.');
      } finally {
        clearTimeout(timer);
        btn.disabled = false; btn.textContent = label;
      }
    });
  }

  /* What We Offer: one arch open at a time; moves on by itself until someone picks one */
  $$('.arches').forEach(box => {
    const panels = $$('.arch').filter(a => box.contains(a));
    const wide = matchMedia('(min-width:901px)');
    let current = 0, picked = false, seen = false;
    const label = () => panels.forEach((a, i) => {
      const btn = a.querySelector('button');
      btn.setAttribute('aria-expanded', String(!wide.matches || i === current));
      btn.tabIndex = wide.matches ? 0 : -1;
    });
    const open = i => { current = i; panels.forEach((a, k) => a.classList.toggle('on', k === i)); label(); };
    panels.forEach((a, i) => {
      a.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { picked = true; if (i !== current) open(i); } });
      a.querySelector('button').addEventListener('click', () => { picked = true; open(i); });
      a.addEventListener('focusin', () => { picked = true; if (i !== current) open(i); });
    });
    wide.addEventListener('change', label); label();
    new IntersectionObserver(([e]) => { seen = e.isIntersecting; box.classList.toggle('live', seen); }, { threshold: .05 }).observe(box);
    if (!reduce) setInterval(() => { if (seen && !picked && wide.matches && !document.hidden) open((current + 1) % panels.length); }, 5000);
  });

  $$('[data-year]').forEach(s => s.textContent = new Date().getFullYear());
})();
