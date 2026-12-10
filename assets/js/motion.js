/*
  Motion: calm and sparse. Everything uses transform and opacity, runs once, and is
  skipped for reduced motion. Card entrance itself is CSS (.reveal-on-scroll).
*/
document.addEventListener('DOMContentLoaded', () => {
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Cards that share a grid row enter one after another (max 3 columns)
  document.querySelectorAll('.strengths-grid, .projects-grid, .skills-grid, .bento-interests-grid').forEach((group) => {
    const cols = Math.min(getComputedStyle(group).gridTemplateColumns.split(' ').length || 1, 3);
    Array.from(group.children).forEach((child, i) => child.style.setProperty('--stagger', i % cols));
  });

  if (reduce) return;

  // Section headers: tag, title, subtitle enter in sequence
  const heads = document.querySelectorAll('.section-tag, .section-title, .section-subtitle');
  const headObserver = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add('revealed');
      headObserver.unobserve(entry.target);
    });
  }, { threshold: 0.2, rootMargin: '0px 0px -40px 0px' });

  heads.forEach((el) => {
    const order = el.classList.contains('section-tag') ? 0 : el.classList.contains('section-title') ? 1 : 2;
    el.style.setProperty('--h', order);
    el.classList.add('reveal-head');
    headObserver.observe(el);
  });

  // Hero stats count up once
  document.querySelectorAll('.stat-number').forEach((el) => {
    const match = el.textContent.trim().match(/^(\d+)(.*)$/);
    if (!match) return;
    const target = parseInt(match[1], 10);
    const suffix = match[2];
    const start = performance.now();
    const duration = 1200;
    const tick = (now) => {
      const t = Math.min((now - start) / duration, 1);
      const eased = 1 - Math.pow(1 - t, 3);
      el.textContent = Math.round(target * eased) + suffix;
      if (t < 1) requestAnimationFrame(tick);
    };
    el.textContent = '0' + suffix;
    setTimeout(() => requestAnimationFrame(tick), 500);
  });

  // Reading progress hairline
  const bar = document.createElement('div');
  bar.className = 'scroll-progress';
  bar.setAttribute('aria-hidden', 'true');
  document.body.appendChild(bar);
  let ticking = false;
  const update = () => {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    bar.style.transform = 'scaleX(' + (max > 0 ? Math.min(window.scrollY / max, 1) : 0) + ')';
    ticking = false;
  };
  window.addEventListener('scroll', () => {
    if (!ticking) { ticking = true; requestAnimationFrame(update); }
  }, { passive: true });
  update();
});
