(() => {
  let language = 'zh';
  try { language = localStorage.getItem('portfolio-language') === 'en' ? 'en' : 'zh'; } catch {}
  const languageButton = document.querySelector('.lang');
  let currentFilter = 'all';
  const updateCount = () => {
    const projects = [...document.querySelectorAll('[data-kind]')];
    if (!projects.length) return;
    const count = projects.filter(p => !p.hidden).length;
    document.getElementById('filter-count').textContent = language === 'zh' ? `${count} 个项目` : `${count} project${count === 1 ? '' : 's'}`;
    const other = document.querySelector('.other-work');
    if (other) other.hidden = !other.querySelector('.experiment:not([hidden])');
  };
  const setLanguage = () => {
    document.documentElement.lang = language === 'zh' ? 'zh-CN' : 'en';
    document.querySelectorAll('[data-zh][data-en]').forEach(el => { el.textContent = el.dataset[language]; });
    languageButton.textContent = language === 'zh' ? 'EN' : '中文';
    languageButton.setAttribute('aria-label', language === 'zh' ? 'Switch to English' : '切换为中文');
    updateCount();
  };
  languageButton.addEventListener('click', () => {
    language = language === 'zh' ? 'en' : 'zh';
    try { localStorage.setItem('portfolio-language', language); } catch {}
    setLanguage();
  });
  document.querySelectorAll('[data-filter]').forEach(button => button.addEventListener('click', () => {
    currentFilter = button.dataset.filter;
    document.querySelectorAll('[data-filter]').forEach(b => {
      const active = b === button;
      b.classList.toggle('active', active);
      b.setAttribute('aria-pressed', String(active));
    });
    document.querySelectorAll('[data-kind]').forEach(project => { project.hidden = currentFilter !== 'all' && project.dataset.kind !== currentFilter; });
    updateCount();
  }));
  setLanguage();
})();
