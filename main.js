const themeButton = document.querySelector('.theme-toggle');
function describeTheme() {
  const dark = document.documentElement.dataset.theme === 'dark';
  themeButton.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
  themeButton.setAttribute('title', dark ? 'Switch to light mode' : 'Switch to dark mode');
}
describeTheme();
themeButton.addEventListener('click', () => {
  const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
  document.documentElement.dataset.theme = next;
  try { localStorage.setItem('theme', next); } catch (_) {}
  describeTheme();
});
document.querySelector('.publication-filters').hidden = false;
const papers = [...document.querySelectorAll('.paper')];
document.querySelectorAll('[data-filter]').forEach(button => {
  button.addEventListener('click', () => {
    const filter = button.dataset.filter;
    document.querySelectorAll('[data-filter]').forEach(other => {
      other.classList.toggle('active', other === button);
      other.setAttribute('aria-pressed', String(other === button));
    });
    papers.forEach(paper => {
      paper.hidden = !(filter === 'all' || (filter === '2026' && paper.dataset.year === '2026') || (filter === 'earlier' && Number(paper.dataset.year) < 2026));
    });
    document.querySelector('#filter-status').textContent = `${papers.filter(p => !p.hidden).length} publications shown`;
  });
});
