(() => {
  const toggle = document.getElementById('theme-toggle');
  const syncLabel = () => {
    const dark = document.documentElement.dataset.theme === 'dark';
    toggle.setAttribute('aria-label', dark ? 'Switch to light theme' : 'Switch to dark theme');
    document.querySelector('meta[name="theme-color"]').content = dark ? '#1c1c1d' : '#ffffff';
  };
  toggle.addEventListener('click', () => {
    const theme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    document.documentElement.dataset.theme = theme;
    try { localStorage.setItem('homepage-theme', theme); } catch (_) {}
    syncLabel();
  });
  syncLabel();

  const links = [...document.querySelectorAll('#navbar .nav-link[href^="#"]')];
  const updateNavigation = () => {
    const section = document.getElementById('publications');
    const bounds = section.getBoundingClientRect();
    const publicationsActive = bounds.top <= 100 && bounds.bottom > 100;
    links.forEach(link => {
      const active = publicationsActive ? link.hash === '#publications' : link.hash === '#about';
      link.parentElement.classList.toggle('active', active);
      if (active) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
  };
  window.addEventListener('scroll', updateNavigation, { passive: true });
  updateNavigation();
})();
