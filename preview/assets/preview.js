// Review-only behavior. No storage, analytics, or network submissions.
const menu = document.querySelector('.menu');
const nav = document.querySelector('#section-nav');
const mobile = matchMedia('(max-width: 840px)');
function closeMenu(restore = false) {
  menu.setAttribute('aria-expanded', 'false');
  nav.classList.remove('open');
  if (restore) menu.focus();
}
menu.addEventListener('click', () => {
  const open = nav.classList.toggle('open');
  menu.setAttribute('aria-expanded', String(open));
});
nav.addEventListener('click', (event) => {
  if (event.target.matches('a') && mobile.matches) closeMenu();
});
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && nav.classList.contains('open')) closeMenu(true);
});
mobile.addEventListener('change', () => closeMenu());
const form = document.querySelector('form');
const type = document.querySelector('#interest-type');
if (type) {
  for (const link of document.querySelectorAll('[data-interest]')) {
    link.addEventListener('click', () => { type.value = link.dataset.interest; });
  }
}
form.addEventListener('submit', (event) => {
  event.preventDefault();
  document.querySelector('#form-status').textContent = 'Preview checked. Nothing was sent or saved.';
});
form.querySelector('[type=submit]').disabled = false;
