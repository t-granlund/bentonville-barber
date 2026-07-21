(() => {
  const STORAGE_KEY = 'bentonville-theme';
  const html = document.documentElement;

  function getSavedTheme() {
    try {
      return localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function saveTheme(theme) {
    try {
      localStorage.setItem(STORAGE_KEY, theme);
    } catch (e) {
      // ignore
    }
  }

  function applyTheme(theme) {
    if (theme === 'dark') {
      html.setAttribute('data-theme', 'dark');
    } else if (theme === 'light') {
      html.removeAttribute('data-theme');
    } else {
      // respect system preference when no saved preference
      const prefersDark = window.matchMedia('(prefers-color-scheme: dark)').matches;
      if (prefersDark) {
        html.setAttribute('data-theme', 'dark');
      } else {
        html.removeAttribute('data-theme');
      }
    }
    updateToggleIcon();
  }

  function currentTheme() {
    if (html.getAttribute('data-theme') === 'dark') return 'dark';
    return 'light';
  }

  function updateToggleIcon() {
    const toggles = document.querySelectorAll('.js-theme-toggle');
    const iconName = currentTheme() === 'dark' ? 'light_mode' : 'dark_mode';
    toggles.forEach((btn) => {
      const icon = btn.querySelector('.material-symbols-outlined');
      if (icon) icon.textContent = iconName;
      btn.setAttribute('aria-label', currentTheme() === 'dark' ? 'Switch to light mode' : 'Switch to dark mode');
    });
  }

  function init() {
    const saved = getSavedTheme();
    applyTheme(saved);

    document.querySelectorAll('.js-theme-toggle').forEach((btn) => {
      btn.addEventListener('click', () => {
        const next = currentTheme() === 'dark' ? 'light' : 'dark';
        applyTheme(next);
        saveTheme(next);
      });
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
