/* PARACENT Education: shared script (progressive enhancement only).
   All content is in the HTML; this file only adds behaviour. */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const body = document.body;
  const PHONE = body.dataset.phone || '';          // digits with country code, e.g. 919000000000
  const PHONE_SHOW = body.dataset.phoneShow || '';
  const WHATSAPP = body.dataset.whatsapp || '';

  /* ===== Year ===== */
  $$('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });

  /* ===== Mobile menu ===== */
  const burger = $('#burger');
  const mm = $('#mm');
  if (burger && mm) {
    const setMenu = open => {
      mm.classList.toggle('open', open);
      burger.setAttribute('aria-expanded', String(open));
      burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    };
    burger.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
    mm.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && mm.classList.contains('open')) { setMenu(false); burger.focus(); }
    });
    matchMedia('(min-width: 1121px)').addEventListener('change', e => { if (e.matches) setMenu(false); });
  }

  /* ===== Sticky mobile action bar =====
     Appears once the first call to action has scrolled away; hides while the form is on screen. */
  const bar = $('.mbar');
  const heroCta = $('[data-hero-cta]');
  const book = $('#book');
  if (bar && 'IntersectionObserver' in window) {
    body.classList.add('has-mbar');
    let pastHero = !heroCta, formInView = false;
    const sync = () => bar.classList.toggle('show', pastHero && !formInView);
    if (heroCta) new IntersectionObserver(([en]) => {
      pastHero = !en.isIntersecting && en.boundingClientRect.top < 0; sync();
    }).observe(heroCta);
    if (book) new IntersectionObserver(([en]) => { formInView = en.isIntersecting; sync(); }, { rootMargin: '0px 0px -30% 0px' }).observe(book);
    sync();
  } else if (bar) {
    body.classList.add('has-mbar');
    bar.classList.add('show');
  }

  /* ===== Pre-fill the form from any "Ask about…" link ===== */
  const need = $('#need');
  const setNeed = v => {
    if (!need || !v) return;
    const opt = $$('option', need).find(o => o.value === v || o.text === v);
    if (opt) {
      need.value = opt.value;
      const more = need.closest('details');
      if (more) more.open = true;
    }
  };
  document.addEventListener('click', e => {
    const a = e.target.closest('[data-need]');
    if (!a) return;
    setNeed(a.dataset.need);
    if (a.getAttribute('href') === '#book') {
      e.preventDefault();
      book.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      const nm = $('#nm');
      if (nm) setTimeout(() => nm.focus({ preventScroll: true }), 350);
      history.replaceState(null, '', '#book');
    }
  });
  const qNeed = new URLSearchParams(location.search).get('need');
  if (qNeed) setNeed(qNeed);

  /* ===== Booking form (Netlify Forms) ===== */
  const f = $('#bf');
  if (f) {
    const ok = $('#ok');
    const nm = $('#nm'), ph = $('#ph');
    const sb = $('#sb');
    const fieldErr = (input, msg) => {
      const out = $('#' + input.id + '-err');
      if (msg) { input.setAttribute('aria-invalid', 'true'); if (out) out.textContent = msg; }
      else { input.removeAttribute('aria-invalid'); if (out) out.textContent = ''; }
    };
    const validPhone = p => {
      const d = p.replace(/\D/g, '');
      return d.length === 10 || (d.length === 12 && d.startsWith('91')) || (d.length === 11 && d.startsWith('0'));
    };
    const say = (text, isErr) => {
      ok.textContent = text;
      ok.classList.toggle('err', !!isErr);
      ok.setAttribute('role', isErr ? 'alert' : 'status');
    };
    [nm, ph].forEach(el => el.addEventListener('input', () => fieldErr(el, '')));

    f.addEventListener('submit', e => {
      e.preventDefault();
      const n = nm.value.trim();
      const p = ph.value.trim();
      fieldErr(nm, n ? '' : 'Please add your name.');
      fieldErr(ph, !p ? 'Please add your phone number.' : validPhone(p) ? '' : 'Please check the number: it should be a 10-digit mobile number.');
      if (!n || !p || !validPhone(p)) {
        say('Please check the highlighted fields.', true);
        (!n ? nm : ph).focus();
        return;
      }

      if (location.protocol === 'file:') {
        say('Thank you, ' + n + '. This is a preview on your computer, so nothing was sent. On the live site this form sends the enquiry.');
        f.reset();
        return;
      }

      sb.disabled = true;
      say('Sending…');
      fetch('/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: new URLSearchParams(new FormData(f)).toString()
      })
        .then(res => {
          if (!res.ok) throw new Error('HTTP ' + res.status);
          try { sessionStorage.setItem('pc-name', n); } catch (_) {}
          location.href = f.getAttribute('action') || '/thank-you/';
        })
        .catch(() => {
          sb.disabled = false;
          say('Sorry, your request could not be sent. Please call us on ', true);
          const call = document.createElement('a');
          call.href = 'tel:+' + PHONE;
          call.textContent = PHONE_SHOW;
          ok.append(call);
          if (WHATSAPP) {
            const wa = document.createElement('a');
            wa.href = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent('Hello PARACENT, I would like to book a free visit. Name: ' + n + ', phone: ' + p + '.');
            wa.target = '_blank';
            wa.rel = 'noopener';
            wa.textContent = 'message us on WhatsApp';
            ok.append(' or ', wa);
          }
          ok.append('.');
        });
    });
  }

  /* ===== Thank-you page greeting ===== */
  const ty = $('[data-ty-name]');
  if (ty) {
    try {
      const n = sessionStorage.getItem('pc-name');
      if (n) ty.textContent = ', ' + n;
    } catch (_) {}
  }
})();
