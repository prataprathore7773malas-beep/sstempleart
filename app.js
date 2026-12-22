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
    matchMedia('(min-width: 1101px)').addEventListener('change', () => setOpen(false));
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
    const control = document.querySelector('#film-access');
    const motion = matchMedia('(prefers-reduced-motion: reduce)');
    const update = () => {
      movie.classList.toggle('playing', movie.readyState >= 2);
      if(control) {control.textContent = movie.paused ? 'Resume background motion' : 'Stop background motion';control.setAttribute('aria-pressed', String(!movie.paused));}
    };
    let attempted = new Set();
    const getSources = () => {
      const phone = matchMedia('(max-width: 760px)').matches;
      const mp4 = phone && movie.dataset.mobileSrc ? movie.dataset.mobileSrc : movie.dataset.src;
      const webm = phone && movie.dataset.mobileWebm ? movie.dataset.mobileWebm : movie.dataset.webm;
      // Chrome/Firefox distributions without proprietary codecs can still play VP9.
      const h264 = movie.canPlayType('video/mp4; codecs="avc1.64001f"');
      const vp9 = movie.canPlayType('video/webm; codecs="vp9"');
      return (h264 || !vp9 ? [mp4,webm] : [webm,mp4]).filter(Boolean);
    };
    const tryNextSource = () => {
      const source = getSources().find(s => !attempted.has(s));
      if(!source) return false;
      attempted.add(source);
      movie.src = source;
      movie.load();
      movie.play().catch(update);
      return true;
    };
    const play = () => {
      if (!movie.getAttribute('src')) tryNextSource();
      else movie.play().catch(update);
    };
    if(control){control.hidden = false;control.addEventListener('click', () => movie.paused ? play() : movie.pause());}
    movie.addEventListener('playing', update);
    movie.addEventListener('pause', update);
    movie.addEventListener('error', () => {
      movie.classList.remove('playing');
      if (!motion.matches && !navigator.connection?.saveData && tryNextSource()) return;
      if(control) control.hidden = true;
    });
    motion.addEventListener('change', () => { if (motion.matches) movie.pause(); });
    if (!motion.matches && !navigator.connection?.saveData) {
      if ('requestIdleCallback' in window) requestIdleCallback(play,{timeout:1200});
      else setTimeout(play,250);
    }
  }
})();
