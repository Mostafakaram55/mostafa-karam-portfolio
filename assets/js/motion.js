/*
  Motion helper: cards that share a grid row enter one after another (50ms apart, max 3).
  The entrance itself is CSS (.reveal-on-scroll), nothing here runs on scroll or pointer move.
*/
document.addEventListener('DOMContentLoaded', () => {
  const groups = document.querySelectorAll('.strengths-grid, .projects-grid, .skills-grid, .bento-interests-grid');
  groups.forEach((group) => {
    const cols = Math.min(getComputedStyle(group).gridTemplateColumns.split(' ').length || 1, 3);
    Array.from(group.children).forEach((child, i) => {
      child.style.setProperty('--stagger', i % cols);
    });
  });
});
