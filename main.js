// Highlight the menu item of the section in view. No scroll hijacking.
(function () {
  const links = Array.from(document.querySelectorAll('.nav ul a'));
  const byId = new Map(links.map((a) => [a.getAttribute('href').slice(1), a]));
  const sections = Array.from(byId.keys()).map((id) => document.getElementById(id)).filter(Boolean);
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      links.forEach((a) => a.classList.remove('on'));
      const link = byId.get(entry.target.id);
      if (link) link.classList.add('on');
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  sections.forEach((s) => observer.observe(s));
})();

// Motion is added only when the user has not asked for reduced motion,
// so the page stays fully visible without JavaScript.
(function () {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  document.documentElement.classList.add('motion');

  // One-shot reveal for section content.
  const targets = document.querySelectorAll('section .section-no, section h2, section .about > *, .cards > *, .other, .notes li, .principles li, .contact > *');
  targets.forEach((el, i) => { el.classList.add('reveal'); el.style.transitionDelay = (i % 4) * 60 + 'ms'; });
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { rootMargin: '0px 0px -8% 0px' });
  targets.forEach((el) => io.observe(el));

  // Count-up for the hero metrics: runs each time the metrics come back into view.
  const counts = Array.from(document.querySelectorAll('.count'));
  const metrics = document.querySelector('.metrics');
  let runId = 0;
  let firstRun = true;
  const runCounts = () => {
    const id = ++runId;
    const start = performance.now() + (firstRun ? 600 : 0);
    firstRun = false;
    const dur = 900;
    counts.forEach((el) => {
      const to = Number(el.dataset.to);
      el.textContent = '0';
      const tick = (now) => {
        if (id !== runId) return; // a newer run took over
        const t = Math.min(1, Math.max(0, (now - start) / dur));
        el.textContent = Math.round(to * (1 - Math.pow(1 - t, 3))).toLocaleString('ko-KR');
        if (t < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    });
  };
  if (metrics && counts.length) {
    new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) runCounts(); });
    }, { threshold: 0.6 }).observe(metrics);
  }

  // Animations inside a card play when each topic scrolls into view, once per opening.
  const topicIO = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting && e.target.closest('details.card').open) e.target.classList.add('play');
    });
  }, { threshold: 0.2 });
  document.querySelectorAll('details.card .topic').forEach((t) => topicIO.observe(t));

  // Smooth open/close for project cards.
  document.querySelectorAll('details.card').forEach((d) => {
    const summary = d.querySelector('summary');
    const body = d.querySelector('.detail');
    if (!summary || !body) return;
    summary.addEventListener('click', (ev) => {
      ev.preventDefault();
      if (d.dataset.busy) return;
      d.dataset.busy = '1';
      if (!d.open) {
        d.open = true;
        // Restart one-shot animations inside the card every time it opens.
        d.classList.remove('play');
        void d.offsetWidth;
        d.classList.add('play');
        const h = body.scrollHeight;
        body.style.overflow = 'hidden'; // only while animating, so the sticky close button can stick afterwards
        body.animate([{ height: '0px', opacity: 0 }, { height: h + 'px', opacity: 1 }], { duration: 350, easing: 'cubic-bezier(.2,.7,.2,1)' })
          .onfinish = () => { body.style.overflow = ''; delete d.dataset.busy; };
      } else {
        const h = body.scrollHeight;
        body.style.overflow = 'hidden';
        const a = body.animate([{ height: h + 'px', opacity: 1 }, { height: '0px', opacity: 0 }], { duration: 250, easing: 'ease-in' });
        a.onfinish = () => { body.style.overflow = ''; d.open = false; d.classList.remove('play'); d.querySelectorAll('.topic.play').forEach((t) => t.classList.remove('play')); delete d.dataset.busy; };
      }
    });
  });
})();

// Floating close button inside an open card: closes it and brings the card title back into view.
(function () {
  document.querySelectorAll('details.card .card-close').forEach((btn) => {
    btn.addEventListener('click', () => {
      const d = btn.closest('details.card');
      const navH = document.querySelector('.nav')?.offsetHeight || 0;
      const top = d.getBoundingClientRect().top + window.scrollY - navH - 12;
      const smooth = !window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      window.scrollTo({ top, behavior: smooth ? 'smooth' : 'auto' });
      d.querySelector('summary').click();
    });
  });
})();

// Popup for videos, slides, and design files. The iframe loads only when opened.
(function () {
  const modal = document.getElementById('modal');
  if (!modal) return;
  const frame = document.getElementById('modal-frame');
  const title = document.getElementById('modal-title');
  const openLink = document.getElementById('modal-open');
  const close = () => { modal.close(); };
  document.addEventListener('click', (e) => {
    const btn = e.target.closest('.doc');
    if (!btn) return;
    e.preventDefault();
    e.stopPropagation(); // the button sits inside a card summary; do not toggle the card
    title.textContent = btn.dataset.title;
    openLink.href = btn.dataset.src;
    frame.src = btn.dataset.embed;
    modal.showModal();
  }, true);
  modal.querySelector('.modal-close').addEventListener('click', close);
  modal.addEventListener('click', (e) => { if (e.target === modal) close(); });
  modal.addEventListener('close', () => { frame.src = 'about:blank'; }); // stop video playback
})();
