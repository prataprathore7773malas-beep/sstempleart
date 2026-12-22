(() => {
  const toggle = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#primary-nav');
  if (toggle && nav) {
    function setOpen(open) {
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
      nav.classList.toggle('is-open', open);
    }
    toggle.addEventListener('click', () => setOpen(toggle.getAttribute('aria-expanded') !== 'true'));
    nav.addEventListener('click', event => { if (event.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && nav.classList.contains('is-open')) {
        setOpen(false);
        toggle.focus();
      }
    });
    document.addEventListener('click', event => { if (!event.target.closest('.masthead')) setOpen(false); });
    matchMedia('(min-width: 761px)').addEventListener('change', () => setOpen(false));
  }

  const form = document.querySelector('#enquiry');
  if (form) {
    form.hidden = false;
    form.addEventListener('submit', event => {
      event.preventDefault();
      const data = new FormData(form);
      const lines = [
        'Hello SS Art Temple, my name is ' + data.get('name').trim() + '.',
        'Collection: ' + data.get('collection'),
        data.get('city').trim() && 'City: ' + data.get('city').trim(),
        data.get('message').trim()
      ];
      const target = new URL(form.action);
      target.searchParams.set('text', lines.filter(Boolean).join('\n'));
      window.location.assign(target.href);
    });
  }

  const movie = document.querySelector('.hero video');
  if (movie) {
    const control = document.querySelector('.film-toggle');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    const update = () => {
      movie.classList.toggle('playing', movie.readyState >= 2);
      control.textContent = movie.paused ? 'Resume background motion' : 'Stop background motion';
    };
    const play = () => {
      if (!movie.hasAttribute('src')) movie.src = movie.dataset.src;
      movie.play().catch(update);
    };
    control.hidden = false;
    control.addEventListener('click', () => movie.paused ? play() : movie.pause());
    movie.closest('.hero').addEventListener('click', event => {
      if (!event.target.closest('a,button') && !window.getSelection()?.toString()) {
        movie.paused ? play() : movie.pause();
      }
    });
    movie.addEventListener('playing', update);
    movie.addEventListener('pause', update);
    movie.addEventListener('error', () => {
      control.hidden = true;
      movie.classList.remove('playing');
    });
    motion.addEventListener('change', () => { if (motion.matches) movie.pause(); });
    if (!motion.matches && !navigator.connection?.saveData) play();
  }
})();
