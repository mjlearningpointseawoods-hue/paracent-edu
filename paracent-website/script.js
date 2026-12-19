{
  /* ===== 0. Site settings =====
     The contact form sends enquiries through Netlify Forms (form name: "callback").
     PHONE / WHATSAPP: your real numbers (country code, digits only, e.g. '919876543210').
     They are only used as a back-up link if a form submission fails. */
  const PHONE = '919000000000';
  const WHATSAPP = '';

  const I = {
    grow: '<path d="M4 20h16"/><path d="M6 16l4-4 3 3 5-6"/><path d="M14 9h4v4"/>',
    admit: '<path d="M3 11l14-6v14L3 13z"/><path d="M7 13v5h3"/><path d="M19 9a3 3 0 010 6"/>',
    ops: '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M5 5l2 2M17 17l2 2M5 19l2-2M17 7l2-2"/>',
    people: '<circle cx="8" cy="9" r="3"/><circle cx="16" cy="9" r="3"/><path d="M2 20c1-4 4-5 6-5s5 1 6 5M10 20c1-4 4-5 6-5s5 1 6 5"/>',
    train: '<rect x="3" y="4" width="18" height="12" rx="1"/><path d="M8 20h8M12 16v4M7 9h6M7 12h4"/>',
    skills: '<path d="M14 6l4 4-8 8H6v-4z"/><path d="M12 8l4 4"/><path d="M4 20h16"/>',
    assess: '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 8h6M9 12h6M9 16h3"/><path d="M15 16l1 1 2-2"/>',
    quality: '<circle cx="11" cy="11" r="6"/><path d="M16 16l5 5"/><path d="M8.5 11l2 2 3.5-4"/>',
    events: '<path d="M4 21l5-14 8 8z"/><path d="M14 4l1 2M19 5l-2 1M20 10l-2-.5M12 3v2"/>'
  };

  const S = [
    ["ParaGrow", "Growth", "grow", "New revenue from idle space", "Empty classrooms earn after school hours.", ["Evening coaching, Grades 1–10", "Day care and extended hours", "Activity classes and camps", "Launch campaign to parents"]],
    ["ParaAdmit", "Growth", "admit", "Admissions & marketing", "More enquiries, more admissions.", ["Admission-season plan", "Social media and local campaigns", "Open houses and demo days", "Enquiry follow-up scripts"]],
    ["ParaOps", "Operations", "ops", "Daily operations", "Every day runs the same, smooth way.", ["SOPs and checklists", "Parent communication templates", "Payment collection and receipts", "Safety and compliance checks"]],
    ["ParaPeople", "Operations", "people", "Hiring & HR", "The right people, and they stay.", ["Hiring teachers and staff", "Induction and onboarding", "Staff handbook and roles", "Appraisal formats"]],
    ["ParaTrain", "Academics", "train", "Teacher training", "Teachers ready for this year's syllabus, on any board.", ["Syllabus training for SSC, CBSE, ICSE, IGCSE, IB and Cambridge", "Pre-vocational training, SSC board", "Vocational trainer programme", "NEP classroom practice", "Early-years and leadership training"]],
    ["ParaSkills", "Academics", "skills", "Vocational programmes", "Children learn real-life skills.", ["Saturday skills programme, age 9+", "Household repair and life skills", "Project kits and session guides", "Parent exhibitions"]],
    ["ParaAssess", "Academics", "assess", "Assessments & resources", "Ready papers in your brand, for your board.", ["Question papers with answer keys", "SSC, CBSE, ICSE, IGCSE, IB and Cambridge patterns", "Paper checking", "Progress cards", "Checklists and chapter tests"]],
    ["ParaQuality", "Academics", "quality", "Academic quality", "Know where teaching needs support.", ["Academic year planning", "Classroom observation", "Department-wise check-ins", "Action plan after each review"]],
    ["ParaEvents", "Events", "events", "Events & celebrations", "Big days without the stress.", ["Annual day and sports day", "Graduation and prize day", "Festivals and parent workshops", "Exhibitions"]]
  ];

  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const lab = s => s[0] + ' · ' + s[3];
  const reducedMotion = () => window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const restartAnim = (el, cls) => {
    if (!el || reducedMotion()) return;
    el.classList.remove(cls);
    void el.getBoundingClientRect();
    el.classList.add(cls);
  };

  document.getElementById('yr').textContent = new Date().getFullYear();

  /* ===== 1. Inject Dynamic Solutions & Footer Links ===== */
  document.getElementById('sg').innerHTML = S.map((s, i) =>
    `<article class="pc" data-reveal><div class="im"><span class="pill">${esc(s[1])}</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${I[s[2]]}</svg></div><div class="bd"><h3>${esc(s[0])}</h3><p>${esc(s[3])}</p><button class="lk" type="button" data-go="${i}" aria-label="View details: ${esc(s[0])}">View details <span class="arr" aria-hidden="true">→</span></button></div></article>`
  ).join('');

  document.getElementById('fs').innerHTML = S.map((s, i) =>
    `<a href="#solutions" data-go="${i}">${esc(s[0])}</a>`
  ).join('');

  const need = document.getElementById('need');
  need.insertAdjacentHTML('beforeend', S.map(s => `<option>${esc(lab(s))}</option>`).join('') + '<option>Something else</option>');

  /* ===== 2. Mobile menu ===== */
  const burger = document.getElementById('burger');
  const mm = document.getElementById('mm');
  const setMenu = openIt => {
    mm.classList.toggle('open', openIt);
    burger.setAttribute('aria-expanded', String(openIt));
    burger.setAttribute('aria-label', openIt ? 'Close menu' : 'Open menu');
  };
  burger.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  mm.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && mm.classList.contains('open')) { setMenu(false); burger.focus(); }
  });
  window.matchMedia('(min-width: 1041px)').addEventListener('change', e => { if (e.matches) setMenu(false); });

  /* ===== 3. Hero Choreographed Load & SVG Path Draw ===== */
  const heroPath = document.getElementById('hero-path');
  if (heroPath && !reducedMotion()) {
    const len = heroPath.getTotalLength();
    heroPath.style.strokeDasharray = String(len);
    heroPath.style.strokeDashoffset = String(len);
    heroPath.getBoundingClientRect();
    requestAnimationFrame(() => {
      requestAnimationFrame(() => {
        heroPath.style.transition = 'stroke-dashoffset var(--dur-slow) var(--ease-out) 180ms';
        heroPath.style.strokeDashoffset = '0';
        document.documentElement.classList.add('hero-ready');
      });
    });
  } else {
    document.documentElement.classList.add('hero-ready');
  }

  /* ===== 4. Reusable Scroll-Reveal Engine (runs AFTER #sg injection) ===== */
  document.querySelectorAll('[data-stagger]').forEach(group => {
    const items = group.querySelectorAll(':scope > [data-reveal]');
    items.forEach((el, idx) => el.style.setProperty('--i', String(idx)));
  });

  const revealTargets = Array.from(document.querySelectorAll('[data-reveal]'));
  const revealElement = (el, observer) => {
    if (el.classList.contains('is-visible')) return;
    el.classList.add('is-visible');
    if (observer) observer.unobserve(el);
    const rawIndex = parseInt(el.style.getPropertyValue('--i') || '0', 10);
    const staggerMs = el.parentElement && el.parentElement.hasAttribute('data-stagger')
      ? Math.min(Number.isNaN(rawIndex) ? 0 : rawIndex, 5) * 70
      : 0;
    setTimeout(() => el.classList.add('is-settled'), staggerMs + 580);
  };

  let revealObserver = null;
  if (!reducedMotion() && 'IntersectionObserver' in window) {
    revealObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) revealElement(entry.target, revealObserver);
      });
    }, { threshold: 0.14, rootMargin: '0px 0px -60px 0px' });

    revealTargets.forEach(el => revealObserver.observe(el));
  } else {
    revealTargets.forEach(el => {
      el.classList.add('is-visible', 'is-settled');
    });
  }

  const revealSafetySweep = () => {
    if (!revealObserver) return;
    const vh = window.innerHeight || document.documentElement.clientHeight;
    const atBottom = window.scrollY + vh >= document.documentElement.scrollHeight - 24;
    for (const el of revealTargets) {
      if (el.classList.contains('is-visible')) continue;
      const rect = el.getBoundingClientRect();
      if (atBottom || rect.bottom < vh || (rect.top < vh * 0.92 && rect.bottom > 0 && rect.height > vh * 0.8)) {
        revealElement(el, revealObserver);
      }
    }
  };

  /* ===== 5. Top-Layer Animated Dialog Modal ===== */
  const dlg = document.getElementById('dlg');
  const dhead = document.getElementById('dhead');
  const dg = document.getElementById('dg');
  let cur = 0;

  let supportsDisplayTransition;
  function canTransitionDisplay() {
    if (supportsDisplayTransition !== undefined) return supportsDisplayTransition;
    if (!window.CSS || !CSS.supports || !CSS.supports('transition-behavior', 'allow-discrete') || !document.body) {
      return false;
    }
    const probe = document.createElement('div');
    probe.style.cssText = 'transition: display 1s allow-discrete !important; display: block;';
    document.body.appendChild(probe);
    getComputedStyle(probe).display;
    probe.style.display = 'none';
    supportsDisplayTransition = getComputedStyle(probe).display === 'block';
    probe.remove();
    return supportsDisplayTransition;
  }
  function supportsTopLayerExit() {
    return !!(window.CSS && CSS.supports && CSS.supports('overlay', 'auto') && canTransitionDisplay());
  }

  async function closeDlg() {
    if (!dlg.open) return;
    if (!reducedMotion() && !supportsTopLayerExit()) {
      dlg.setAttribute('data-closing', '');
      const animations = dlg.getAnimations ? dlg.getAnimations({ subtree: true }) : [];
      if (animations.length > 0) {
        await Promise.race([
          Promise.allSettled(animations.map(a => a.finished)),
          new Promise(r => setTimeout(r, 400))
        ]);
      }
      if (!dlg.hasAttribute('data-closing')) return;
      dlg.removeAttribute('data-closing');
    }
    dlg.close();
  }

  function openSolution(i, dir = 0) {
    const next = (i + S.length) % S.length;
    const isOpen = dlg.open;
    cur = next;
    const s = S[cur];
    document.getElementById('dk').textContent = 'Objective · ' + s[1];
    document.getElementById('dh').textContent = s[0] + ' — ' + s[3];
    document.getElementById('do').textContent = s[4];
    dg.innerHTML = s[5].map(x => `<li>${esc(x)}</li>`).join('');
    document.getElementById('da').dataset.need = lab(s);

    if (isOpen && dir !== 0 && !reducedMotion()) {
      dlg.style.setProperty('--swap-dir', String(dir));
      restartAnim(dhead, 'is-swapping');
      restartAnim(dg, 'is-swapping');
    }

    if (!dlg.open) {
      dlg.removeAttribute('data-closing');
      try { dlg.showModal(); } catch (e) { dlg.setAttribute('open', ''); }
    }
  }

  function setNeed(v) {
    [...need.options].forEach(o => { if (o.text === v) need.value = o.value; });
  }

  function goToForm() {
    document.getElementById('contact').scrollIntoView({ behavior: reducedMotion() ? 'auto' : 'smooth', block: 'start' });
    document.getElementById('nm').focus({ preventScroll: true });
  }

  document.addEventListener('click', e => {
    const g = e.target.closest('[data-go]');
    if (g) { e.preventDefault(); openSolution(+g.dataset.go, 0); return; }
    const n = e.target.closest('[data-need]');
    if (!n) return;
    setNeed(n.dataset.need);
    if (dlg.open) {
      /* Closing the dialog returns focus to the card that opened it, which would
         scroll the page back up. Close first, then go to the form. */
      e.preventDefault();
      closeDlg().then(goToForm);
    }
  });

  document.getElementById('dx').addEventListener('click', closeDlg);
  document.getElementById('dp').addEventListener('click', () => openSolution(cur - 1, -1));
  document.getElementById('dnx').addEventListener('click', () => openSolution(cur + 1, 1));
  dlg.addEventListener('click', e => { if (e.target === dlg) closeDlg(); });
  dlg.addEventListener('cancel', e => { e.preventDefault(); closeDlg(); });
  dlg.addEventListener('keydown', e => {
    if (e.key === 'ArrowRight') openSolution(cur + 1, 1);
    if (e.key === 'ArrowLeft') openSolution(cur - 1, -1);
  });

  /* ===== 6. Scroll-Linked Sticky Journey Dial ===== */
  const jy = document.getElementById('jy');
  const st = document.getElementById('st');
  const stButtons = Array.from(st.querySelectorAll('button'));
  const arc = document.getElementById('arc');
  const dn = document.getElementById('dn');
  const dt = document.getElementById('dt');
  const bars = Array.from(document.getElementById('bars').children);
  let activeStage = 0;
  let manualLockUntil = 0;

  function setStage(i, animateTick = true) {
    const clamped = Math.min(4, Math.max(0, i));
    const changed = clamped !== activeStage;
    activeStage = clamped;

    stButtons.forEach((btn, j) => {
      if (j === clamped) btn.setAttribute('aria-current', 'step');
      else btn.removeAttribute('aria-current');
    });
    arc.style.strokeDashoffset = String(754 * (1 - (clamped + 1) / 5));
    bars.forEach((bar, j) => bar.classList.toggle('on', j <= clamped));

    dn.textContent = '0' + (clamped + 1);
    dt.textContent = stButtons[clamped].querySelector('b').textContent;

    if (changed && animateTick) {
      restartAnim(dn, 'is-dial-tick');
      restartAnim(dt, 'is-dial-tick');
    }
  }

  /* A click holds the chosen stage until the reader scrolls a real distance,
     instead of snapping back on the first tiny scroll. */
  let lockScrollY = 0;
  const lockStage = () => { manualLockUntil = performance.now() + 1200; lockScrollY = window.scrollY; };

  st.addEventListener('click', e => {
    const b = e.target.closest('button');
    if (!b) return;
    lockStage();
    setStage(+b.dataset.s, true);
  });

  st.addEventListener('keydown', e => {
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp') return;
    const focused = document.activeElement.closest('button');
    if (!focused || !st.contains(focused)) return;
    e.preventDefault();
    const next = e.key === 'ArrowDown'
      ? Math.min(stButtons.length - 1, +focused.dataset.s + 1)
      : Math.max(0, +focused.dataset.s - 1);
    lockStage();
    stButtons[next].focus();
    setStage(next, true);
  });

  /* ===== 7. Unified rAF-Throttled Scroll Loop ===== */
  const nav = document.querySelector('nav');
  const progressBar = document.getElementById('scroll-progress');
  let rafId = 0;

  function updateOnScroll() {
    rafId = 0;
    const y = window.scrollY;
    const vh = window.innerHeight || document.documentElement.clientHeight;
    const maxScroll = Math.max(1, document.documentElement.scrollHeight - vh);
    const ratio = Math.min(1, Math.max(0, y / maxScroll));

    if (progressBar) progressBar.style.transform = `scaleX(${ratio.toFixed(4)})`;
    if (nav) nav.classList.toggle('is-scrolled', y > 24);

    if (Math.abs(y - lockScrollY) >= vh * 0.25 && performance.now() >= manualLockUntil) lockScrollY = -1e9;
    const locked = performance.now() < manualLockUntil || lockScrollY !== -1e9;
    if (jy && !locked) {
      const rect = jy.getBoundingClientRect();
      if (rect.top < vh && rect.bottom > 0) {
        const start = vh * 0.72;
        const end = vh * 0.28;
        const span = Math.max(1, rect.height + (start - end));
        const progress = Math.min(1, Math.max(0, (start - rect.top) / span));
        const idx = Math.min(4, Math.max(0, Math.floor(progress * 5)));
        if (idx !== activeStage) setStage(idx, true);
      }
    }

    revealSafetySweep();
  }

  function scheduleScroll() {
    if (!rafId) rafId = requestAnimationFrame(updateOnScroll);
  }

  lockScrollY = -1e9; /* no lock until the reader picks a stage */
  window.addEventListener('scroll', scheduleScroll, { passive: true });
  window.addEventListener('resize', scheduleScroll, { passive: true });
  updateOnScroll();

  /* ===== 8. Contact Form ===== */
  const f = document.getElementById('f');
  const ok = document.getElementById('ok');
  const nmEl = document.getElementById('nm');
  const phEl = document.getElementById('ph');
  const sb = document.getElementById('sb');

  const validPhone = p => {
    const d = p.replace(/\D/g, '');
    return d.length === 10 || (d.length === 12 && d.startsWith('91')) || (d.length === 11 && d.startsWith('0'));
  };
  const say = (text, isErr) => { ok.textContent = text; ok.classList.toggle('err', !!isErr); };

  [nmEl, phEl].forEach(el => el.addEventListener('input', () => el.removeAttribute('aria-invalid')));

  f.addEventListener('submit', e => {
    e.preventDefault();
    const n = nmEl.value.trim();
    const p = phEl.value.trim();
    if (!n) nmEl.setAttribute('aria-invalid', 'true');
    const phoneOk = validPhone(p);
    if (!phoneOk) phEl.setAttribute('aria-invalid', 'true');

    if (!n || !p) {
      say('Please add your name and phone number.', true);
      (!n ? nmEl : phEl).focus();
      return;
    }
    if (!phoneOk) {
      say('Please check the phone number: it should be a 10-digit mobile number.', true);
      phEl.focus();
      return;
    }

    if (location.protocol === 'file:') {
      say('Thank you, ' + n + '. This is a preview on your computer, so nothing was sent. Once the site is on Netlify, this form sends you the enquiry.');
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
        say('Thank you, ' + n + '. We have your request and will call you within one working day.');
        f.reset();
      })
      .catch(() => sayFailed(n, p))
      .finally(() => { sb.disabled = false; });
  });

  function sayFailed(n, p) {
    say('Sorry, your request could not be sent. Please call us', true);
    const call = document.createElement('a');
    call.href = 'tel:+' + PHONE;
    call.textContent = ' +' + PHONE.replace(/^91(\d{5})(\d{5})$/, '91 $1 $2');
    ok.append(call);
    if (WHATSAPP) {
      const text = 'Call-back request: ' + n + ', ' + p + ' (' + need.value + ')';
      const wa = document.createElement('a');
      wa.href = 'https://wa.me/' + WHATSAPP + '?text=' + encodeURIComponent(text);
      wa.target = '_blank';
      wa.rel = 'noopener';
      wa.textContent = 'message us on WhatsApp';
      ok.append(' or ', wa);
    }
    ok.append('.');
  }

  document.documentElement.classList.add('js-ok');
}
