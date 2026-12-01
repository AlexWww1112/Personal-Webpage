(() => {
  let language = 'zh';
  try { language = localStorage.getItem('portfolio-language') === 'en' ? 'en' : 'zh'; } catch {}
  const languageButton = document.querySelector('.lang');
  const setLanguage = () => {
    document.documentElement.lang = language === 'zh' ? 'zh-CN' : 'en';
    document.querySelectorAll('[data-zh][data-en]').forEach(el => { el.textContent = el.dataset[language]; });
    const email = language === 'en' ? 'qw2444@nyu.edu' : '1020050806@qq.com';
    document.querySelectorAll('[data-email]').forEach(link => {
      link.href = `mailto:${email}`;
      link.title = email;
      link.setAttribute('aria-label', language === 'en' ? `Email ${email}` : `发送邮件至 ${email}`);
      if (link.hasAttribute('data-email-text')) link.textContent = email;
    });
    languageButton.textContent = language === 'zh' ? 'EN' : '中文';
    languageButton.setAttribute('aria-label', language === 'zh' ? 'Switch to English' : '切换为中文');
  };
  languageButton.addEventListener('click', () => {
    language = language === 'zh' ? 'en' : 'zh';
    try { localStorage.setItem('portfolio-language', language); } catch {}
    setLanguage();
  });
  setLanguage();
})();
