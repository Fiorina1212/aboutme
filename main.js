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
const papers = [...document.querySelectorAll('.paper')];
const filterButtons = [...document.querySelectorAll('[data-filter]')];
function filterPublications(filter) {
  filterButtons.forEach(button => {
    const active = button.dataset.filter === filter;
    button.classList.toggle('active', active);
    button.setAttribute('aria-pressed', String(active));
  });
  papers.forEach(paper => {
    paper.hidden = !(filter === 'all' ||
      (filter === 'selected' && paper.dataset.selected === 'true'));
  });
  document.querySelector('#filter-status').textContent = `${papers.filter(p => !p.hidden).length} publications shown`;
}
filterButtons.forEach(button => {
  button.addEventListener('click', () => filterPublications(button.dataset.filter));
});
filterPublications('selected');
document.querySelector('.publication-filters').hidden = false;
// Reveal papers reached from News, including papers outside the Selected list.
function revealLinkedPaper(hash) {
  const target = papers.find(paper => `#${paper.id}` === hash);
  if (target?.hidden) filterPublications('all');
}
document.querySelectorAll('a[href^="#paper-"]').forEach(link => {
  link.addEventListener('click', () => revealLinkedPaper(link.getAttribute('href')));
});
revealLinkedPaper(location.hash);
window.addEventListener('hashchange', () => revealLinkedPaper(location.hash));
