/* Ascentric — progressive enhancement, navigation and the existing Netlify form. */
(function () {
  'use strict';
  const nav = document.querySelector('.nav');
  const toggle = document.querySelector('.nav__toggle');
  const menu = document.querySelector('.nav__mobile');
  const main = document.querySelector('main');
  const footer = document.querySelector('footer');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');

  if (nav) {
    const updateNav = () => nav.classList.toggle('nav--scrolled', window.scrollY > 40);
    window.addEventListener('scroll', updateNav, { passive: true });
    updateNav();
  }

  if (toggle && menu) {
    function setMenu(open, restoreFocus) {
      menu.hidden = !open;
      menu.inert = !open;
      menu.classList.toggle('open', open);
      toggle.classList.toggle('open', open);
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      document.body.classList.toggle('menu-open', open);
      document.body.style.overflow = open ? 'hidden' : '';
      if (main) main.inert = open;
      if (footer) footer.inert = open;
      if (open) menu.querySelector('a').focus();
      else if (restoreFocus) toggle.focus();
    }
    toggle.addEventListener('click', () => setMenu(menu.hidden, true));
    menu.querySelectorAll('a').forEach(link => link.addEventListener('click', () => setMenu(false, false)));
    document.addEventListener('keydown', event => {
      if (menu.hidden) return;
      if (event.key === 'Escape') { event.preventDefault(); setMenu(false, true); }
      if (event.key === 'Tab') {
        const targets = [toggle, ...menu.querySelectorAll('a')];
        const index = targets.indexOf(document.activeElement);
        if (event.shiftKey && index <= 0) { event.preventDefault(); targets[targets.length - 1].focus(); }
        else if (!event.shiftKey && index === targets.length - 1) { event.preventDefault(); toggle.focus(); }
      }
    });
    window.matchMedia('(min-width: 1181px)').addEventListener('change', event => {
      if (event.matches && !menu.hidden) setMenu(false, false);
    });
  }

  const hero = document.querySelector('.hero__bg');
  if (hero) hero.classList.add('loaded');
  document.querySelectorAll('.reveal').forEach(element => element.classList.add('visible'));

  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', event => {
      const id = anchor.getAttribute('href').slice(1);
      const target = document.getElementById(id);
      if (!target) return;
      if (target.matches('details')) target.open = true;
      event.preventDefault();
      history.pushState(null, '', '#' + id);
      target.scrollIntoView({ behavior: reducedMotion.matches ? 'auto' : 'smooth', block: 'start' });
      if (!target.hasAttribute('tabindex')) target.setAttribute('tabindex', '-1');
      target.focus({ preventScroll: true });
    });
  });

  const current = (window.location.pathname.split('/').pop() || 'index.html').replace(/\.html$/, '');
  const group = current;
  document.querySelectorAll('.nav__links a, .nav__mobile a').forEach(link => {
    if ((link.getAttribute('href') || '').replace(/^\//, '').replace(/\.html$/, '') === group && !link.classList.contains('nav__cta') && !link.classList.contains('nav__mobile-cta')) {
      link.setAttribute('aria-current', 'page');
    }
  });

  // Manual, progressively enhanced carousel. All approved quotes remain readable without JS.
  document.querySelectorAll('.testimonial-carousel').forEach(carousel => {
    const slides = [...carousel.querySelectorAll('.testimonial-slide')];
    const controls = carousel.querySelector('.carousel-controls');
    if (slides.length < 2 || !controls) return;
    const status = carousel.querySelector('[data-carousel-status]');
    const desktop = window.matchMedia('(min-width: 1000px)');
    const desktopCount = Number(carousel.getAttribute('data-visible-desktop')) || 1;
    let currentSlide = 0;
    function showSlide(index) {
      const visibleCount = Math.min(slides.length, desktop.matches ? desktopCount : 1);
      // Keep visual and screen-reader reading order identical, including at the ends.
      const positions = slides.length - visibleCount + 1;
      currentSlide = (index + positions) % positions;
      slides.forEach((slide, i) => {
        slide.hidden = i < currentSlide || i >= currentSlide + visibleCount;
        slide.setAttribute('role', 'group');
        slide.setAttribute('aria-roledescription', 'slide');
        slide.setAttribute('aria-label', `${i + 1} of ${slides.length}`);
      });
      const visible = Array.from({ length: visibleCount }, (_, i) => currentSlide + i + 1);
      status.textContent = visibleCount === 1
        ? `${currentSlide + 1} / ${slides.length}`
        : `Showing ${visible.join(', ')} of ${slides.length}`;
    }
    desktop.addEventListener?.('change', () => showSlide(currentSlide));
    controls.hidden = false;
    carousel.querySelector('[data-carousel-prev]').addEventListener('click', () => showSlide(currentSlide - 1));
    carousel.querySelector('[data-carousel-next]').addEventListener('click', () => showSlide(currentSlide + 1));
    carousel.addEventListener('keydown', event => {
      if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
        event.preventDefault();
        showSlide(currentSlide + (event.key === 'ArrowRight' ? 1 : -1));
      }
    });
    showSlide(0);
  });
  function openLinkedDetails() {
    const target = document.getElementById(window.location.hash.slice(1));
    if (target && target.matches('details')) target.open = true;
  }
  openLinkedDetails();
  window.addEventListener('hashchange', openLinkedDetails);

  const form = document.getElementById('contact-form');
  if (!form) return;
  const status = document.getElementById('form-status');
  const button = form.querySelector('[type="submit"]');
  const select = document.getElementById('interest');
  const interestMap = {
    'strategy': 'Culture Consulting',
    'culture': 'Culture Consulting',
    'leadership-development': 'Team Development',
    'team-development': 'Team Development',
    'summit-session': 'Summit Session',
    'leadership': 'Executive Coaching',
    'coaching': 'Executive Coaching',
    'speaking': 'Speaking / Workshop / Offsite',
    'offsites': 'Speaking / Workshop / Offsite',
    'partnership': 'Partnership',
    'partnerships': 'Partnership',
    // Keep existing method links useful without making methods buyer-facing options.
    'class-iv': 'Team Development',
    'culture-cartography': 'Culture Consulting',
    'eq-i': 'Executive Coaching'
  };
  const requestedInterest = new URLSearchParams(window.location.search).get('interest');
  if (select && interestMap[requestedInterest]) select.value = interestMap[requestedInterest];
  const localPreview = ['localhost', '127.0.0.1', '[::1]'].includes(window.location.hostname) || window.location.protocol === 'file:';
  function announce(message, state) {
    if (!status) return;
    status.textContent = message;
    status.dataset.state = state;
  }
  if (localPreview) announce('Local preview: this form will not send a message.', 'preview');
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (localPreview) {
      announce('Preview only. Your message has not been sent. The existing contact connection is preserved for a future approved release.', 'preview');
      return;
    }
    const label = button.textContent;
    button.disabled = true;
    button.textContent = 'Sending…';
    announce('', 'pending');
    try {
      const response = await fetch('/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams(new FormData(form)).toString()
      });
      if (!response.ok) throw new Error('Submission failed');
      form.reset();
      announce('Thank you. Your message has been sent. Adam will be in touch.', 'success');
    } catch (error) {
      announce('Your message could not be sent. Please try again or email hello@ascentric.io. Your entries are still here.', 'error');
    } finally {
      button.disabled = false;
      button.textContent = label;
    }
  });
})();
