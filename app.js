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
  document.querySelectorAll('[data-market-demo]').forEach(demo => {
    const card = demo.querySelector('[data-market-card]');
    const output = demo.querySelector('[data-market-access]');
    const flipButton = demo.querySelector('[data-market-action="flip"]');
    const rotateButton = demo.querySelector('[data-market-action="rotate"]');
    let faceUp = true;
    let side = 'A';
    const render = () => {
      card.dataset.face = faceUp ? 'up' : 'down';
      card.style.transform = `rotate(${side === 'A' ? 0 : 180}deg)`;
      card.setAttribute('aria-label', `${faceUp ? 'Face-up point card, 3 points' : 'Face-down point card'}, facing Side ${side}`);
      flipButton.textContent = faceUp ? 'Turn face down' : 'Reveal card';
      rotateButton.disabled = !faceUp;
      ['A', 'B'].forEach(value => {
        const eligible = faceUp && side === value;
        demo.querySelector(`[data-market-side="${value}"]`).classList.toggle('is-eligible', eligible);
        demo.querySelector(`[data-market-status="${value}"]`).textContent = eligible ? 'Eligible to buy' : 'Cannot buy';
      });
      output.textContent = faceUp
        ? 'A face-up card faces your side when its text and artwork are upright as seen from your seat.'
        : 'A face-down card or a card facing the opposite side cannot be purchased.';
      output.dataset.sourceKey = faceUp ? 'market.orientation' : 'market.purchase';
      output.dataset.sourcePage = faceUp ? '6' : '7';
    };
    demo.addEventListener('click', event => {
      const button = event.target.closest('[data-market-action]');
      if (!button || !demo.contains(button)) return;
      if (button.dataset.marketAction === 'flip') faceUp = !faceUp;
      if (button.dataset.marketAction === 'rotate' && faceUp) side = side === 'A' ? 'B' : 'A';
      if (button.dataset.marketAction === 'reset') { faceUp = true; side = 'A'; }
      render();
    });
    render();
  });
})();
