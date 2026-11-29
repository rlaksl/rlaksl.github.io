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

  // Count-up for the hero metrics.
  document.querySelectorAll('.count').forEach((el) => {
    const to = Number(el.dataset.to);
    const start = performance.now() + 600;
    const dur = 900;
    el.textContent = '0';
    const tick = (now) => {
      const t = Math.min(1, Math.max(0, (now - start) / dur));
      const v = Math.round(to * (1 - Math.pow(1 - t, 3)));
      el.textContent = v.toLocaleString('ko-KR');
      if (t < 1) requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  });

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
        const h = body.scrollHeight;
        body.animate([{ height: '0px', opacity: 0 }, { height: h + 'px', opacity: 1 }], { duration: 350, easing: 'cubic-bezier(.2,.7,.2,1)' })
          .onfinish = () => { delete d.dataset.busy; };
      } else {
        const h = body.scrollHeight;
        const a = body.animate([{ height: h + 'px', opacity: 1 }, { height: '0px', opacity: 0 }], { duration: 250, easing: 'ease-in' });
        a.onfinish = () => { d.open = false; delete d.dataset.busy; };
      }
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
