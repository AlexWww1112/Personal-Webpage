(() => {
  const gamesNav = document.querySelector('.games-nav');
  const gamesToggle = document.querySelector('.games-toggle');
  const gamesDropdown = document.querySelector('.games-dropdown');
  const setMenuOpen = (open) => {
    gamesToggle.setAttribute('aria-expanded', String(open));
    gamesDropdown.hidden = !open;
  };
  gamesToggle.addEventListener('click', () => {
    setMenuOpen(gamesToggle.getAttribute('aria-expanded') !== 'true');
  });
  gamesToggle.addEventListener('keydown', event => {
    if (event.key === 'ArrowDown') {
      event.preventDefault();
      setMenuOpen(true);
      gamesDropdown.querySelector('a').focus();
    }
  });
  gamesDropdown.addEventListener('click', event => {
    if (event.target.closest('a')) setMenuOpen(false);
  });
  document.addEventListener('click', event => {
    if (!gamesNav.contains(event.target)) setMenuOpen(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && gamesToggle.getAttribute('aria-expanded') === 'true') {
      setMenuOpen(false);
      gamesToggle.focus();
    }
  });
  gamesNav.addEventListener('focusout', event => {
    if (!gamesNav.contains(event.relatedTarget)) setMenuOpen(false);
  });
})();
