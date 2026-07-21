(() => {
  'use strict';

  const toggle = document.querySelector('.js-nav-toggle');
  const menu = document.querySelector('.js-nav-menu');

  if (toggle && menu) {
    toggle.addEventListener('click', () => {
      const isOpen = menu.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(isOpen));
    });

    menu.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        menu.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      });
    });
  }

  const currentPage = window.location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.m3-nav__link').forEach((link) => {
    const href = link.getAttribute('href');
    if (href === currentPage || (currentPage === '' && href === 'index.html')) {
      link.setAttribute('aria-current', 'page');
    }
  });

  const yearEl = document.querySelector('.js-year');
  if (yearEl) {
    yearEl.textContent = String(new Date().getFullYear());
  }

  // Respect reduced motion on background video
  const heroVideo = document.querySelector('.js-hero-video');
  if (heroVideo) {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      heroVideo.pause();
      heroVideo.setAttribute('aria-hidden', 'true');
    }
  }

  // App bar scroll shadow
  const appBar = document.querySelector('.m3-app-bar');
  if (appBar) {
    const updateShadow = () => {
      appBar.classList.toggle('m3-app-bar--scrolled', window.scrollY > 0);
    };
    updateShadow();
    window.addEventListener('scroll', updateShadow, { passive: true });
  }
})();
