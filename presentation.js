/* Shared Reveal.js controls. All slide content is assembled before presentation; no runtime fetch. */
(() => {
  'use strict';

  const workspace = document.getElementById('workspace');
  const panel = document.getElementById('notes-panel');
  const notesButton = document.getElementById('toggle-notes');
  const fullscreenButton = document.getElementById('toggle-fullscreen');
  const previousButton = document.getElementById('previous');
  const nextButton = document.getElementById('next');
  const printButton = document.getElementById('print-pdf');
  const notesContent = document.getElementById('notes-content');
  const status = document.getElementById('presentation-status');
  const slides = [...document.querySelectorAll('.deck-slide')];
  const printMode = new URLSearchParams(location.search).has('print-pdf');
  if (printMode) document.documentElement.classList.add('print-pdf');
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let toastTimeout;
  let notesSlide;
  let diagramFrame;
  let motionFrame;
  let currentStageKey;
  let particles = [];
  let idleElements = [];
  const stagePlans = new Map(slides.map(slide => [
    slide, JSON.parse(slide.querySelector('.animation-cues').textContent)
  ]));

  const deck = new Reveal(document.querySelector('.reveal'), {
    width: 1280,
    height: 720,
    margin: 0,
    minScale: 0.1,
    maxScale: 2,
    embedded: true,
    center: false,
    controls: false,
    progress: true,
    slideNumber: false,
    hash: true,
    hashOneBasedIndex: true,
    fragmentInURL: true,
    history: false,
    keyboard: false,
    touch: true,
    overview: false,
    help: false,
    view: 'slide',
    scrollActivationWidth: null,
    transition: reducedMotion.matches ? 'none' : 'fade',
    transitionSpeed: 'default', // Timing is controlled by the shared CSS variables.
    backgroundTransition: 'none',
    autoSlide: 0,
    showNotes: false,
    pdfSeparateFragments: false,
    pdfMaxPagesPerSlide: 1,
    pdfPageHeightOffset: 0,
    pdfWidth: 1280,
    pdfHeight: 720
  });
  // Exposed for inspection and native Reveal.js API navigation.
  window.deck = deck;

  function refreshDiagramRendering() {
    if (printMode) return;
    cancelAnimationFrame(diagramFrame);
    diagramFrame = requestAnimationFrame(() => {
      // Chromium can cache SVG glyph positions at the previous canvas scale.
      // Rebuild the current SVG layout in one frame after fullscreen/resize.
      const diagrams = [...deck.getCurrentSlide().querySelectorAll('svg')];
      for (const svg of diagrams) svg.style.display = 'none';
      for (const svg of diagrams) svg.getBoundingClientRect();
      for (const svg of diagrams) svg.style.removeProperty('display');
    });
  }

  function notify(message) {
    const toast = document.getElementById('toast');
    clearTimeout(toastTimeout);
    toast.textContent = message;
    toast.hidden = false;
    toastTimeout = setTimeout(() => { toast.hidden = true; }, 4500);
  }

  function isVisible(element) {
    return !element.closest('.fragment:not(.visible)');
  }

  function stopMotion() {
  cancelAnimationFrame(motionFrame);
  particles.forEach(({ dot }) => dot.remove());
  particles = [];
  idleElements.forEach(element => {
    [...element.classList].filter(name => name === 'hold-active' || name.startsWith('hold-kind-')).forEach(name => element.classList.remove(name));
    element.style.removeProperty('--hold-duration');
    element.style.removeProperty('--hold-delay');
  });
  idleElements = [];
}

  function startIdle(slide, plan) {
  for (const rule of plan.idle || []) {
    const targets = [...slide.querySelectorAll(rule.selector)].filter(isVisible);
    targets.forEach((element, index) => {
      element.classList.add('hold-active', `hold-kind-${rule.kind || 'outline'}`);
      element.style.setProperty('--hold-duration', `${rule.duration || 6500}ms`);
      element.style.setProperty('--hold-delay', `${-(rule.offset || 0) - index * (rule.stagger || 0)}ms`);
      idleElements.push(element);
    });
  }
}

  function playFlows(slide, plan) {
    stopMotion();
    const enabled = !printMode && !reducedMotion.matches && !document.hidden;
    document.documentElement.classList.toggle('motion-enabled', enabled);
    if (!enabled) return;
    startIdle(slide, plan);
    if (!plan.flows?.length) return;
    // Each array is a parallel set of paths; arrays run in order. The moving
    // markers explain direction, never measured latency, throughput or retries.
    plan.flows.forEach((parallel, sequence) => parallel.forEach(name => {
      for (const path of slide.querySelectorAll(`[data-flow="${CSS.escape(name)}"]`)) {
        if (!isVisible(path)) continue;
        const dot = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        dot.setAttribute('class', `motion-packet${(path.classList.contains('control-flow') || path.dataset.flowKind === 'control') ? ' control-packet' : ''}`);
        dot.setAttribute('r', '4.5');
        dot.setAttribute('aria-hidden', 'true');
        dot.setAttribute('opacity', '0');
        path.after(dot);
        particles.push({ path, dot, length: path.getTotalLength(), sequence });
      }
    }));
    if (!particles.length) return;
    const started = performance.now();
    const cycle = Math.max(5000, plan.flows.length * 1800 + 800);
    const frame = time => {
      const phase = ((time - started) % cycle) / cycle * plan.flows.length;
      for (const { path, dot, length, sequence } of particles) {
        const position = (phase - sequence - .08) / .76;
        if (position < 0 || position > 1) { dot.setAttribute('opacity', '0'); continue; }
        const point = path.getPointAtLength(length * (.02 + position * .94));
        dot.setAttribute('cx', point.x);
        dot.setAttribute('cy', point.y);
        dot.setAttribute('opacity', String(Math.min(1, position * 8, (1 - position) * 8)));
      }
      motionFrame = requestAnimationFrame(frame);
    };
    motionFrame = requestAnimationFrame(frame);
  }

  function applyStage(slide, plan) {
  document.querySelectorAll('.is-active,.is-muted,.is-emphasized').forEach(element =>
    element.classList.remove('is-active', 'is-muted', 'is-emphasized'));
  const targets = plan.focus ? [...slide.querySelectorAll(plan.focus)].filter(isVisible) : [];
  const units = [...slide.querySelectorAll('.diagram-unit,.figure-panel,.figure-column')];
  const active = units.filter(unit => targets.some(target => target === unit || target.contains(unit)));
  const dataFigure = ['chart', 'table'].includes(slide.dataset.visualKind);
  units.forEach(unit => {
    unit.classList.toggle('is-active', active.includes(unit));
    unit.classList.toggle('is-muted', !dataFigure && active.length > 0 && !active.includes(unit) && !active.some(other => unit.contains(other)));
  });
  if (plan.emphasis) {
    slide.querySelectorAll(plan.emphasis).forEach(element => {
      if (isVisible(element)) element.classList.add('is-emphasized');
    });
  }
  playFlows(slide, plan);
}

  function updateReadingCue(plan, next, step, count) {
    const cue = document.getElementById('reading-cue');
    const label = document.createElement('strong');
    label.textContent = `Nhịp ${step + 1} / ${count} · Đoạn ${plan.paragraphs.join(', ')}`;
    const current = document.createElement('p');
    current.textContent = plan.cue;
    cue.replaceChildren(label, current);
    if (next) {
      const upcoming = document.createElement('p');
      upcoming.className = 'next-cue';
      upcoming.textContent = `Bấm tiếp khi: ${next.cue.replace(/^Đến /, '')}`;
      cue.append(upcoming);
    }
    [...notesContent.querySelectorAll('p')].forEach((p, index) => {
      const reading = plan.paragraphs.includes(index + 1);
      p.classList.toggle('is-reading', reading);
      if (reading) p.setAttribute('aria-current', 'true');
      else p.removeAttribute('aria-current');
    });
  }

  function update() {
    const slide = deck.getCurrentSlide();
    if (!slide) return;
    const { h, f = -1 } = deck.getIndices();
    const title = slide.querySelector('h1').innerText.replace(/\s+/g, ' ').trim();
    const fragments = [...slide.querySelectorAll('.fragment')];
    const indices = [...new Set(fragments.map(fragment => fragment.dataset.fragmentIndex))];
    const visible = new Set(fragments.filter(fragment => fragment.classList.contains('visible')).map(fragment => fragment.dataset.fragmentIndex));
    document.getElementById('step-status').textContent = `Slide ${h + 1} / ${slides.length}` + (indices.length ? ` · Step ${visible.size} / ${indices.length}` : '');
    previousButton.disabled = h === 0 && !deck.availableFragments().prev;
    nextButton.disabled = h === slides.length - 1 && !deck.availableFragments().next;

    if (notesSlide !== slide) {
      notesSlide = slide;
      document.getElementById('notes-heading').textContent = title;
      const duration = Number(slide.dataset.duration);
      const timing = slide.dataset.cover === 'true' ? 'Mở đầu; trước phần nội dung' : `${Math.floor(duration / 60)}:${String(duration % 60).padStart(2, '0')}`;
      document.getElementById('notes-meta').textContent = `${String(h + 1).padStart(2, '0')} / ${slides.length} · ${timing}`;
      const notes = slide.querySelector('aside.notes');
      panel.lang = notes.lang || 'vi';
      notesContent.lang = panel.lang;
      notesContent.replaceChildren(...[...notes.children].map(child => child.cloneNode(true)));
      notesContent.scrollTop = 0;
      status.textContent = `Slide ${h + 1} of ${slides.length}: ${title}`;
    }
    const plans = stagePlans.get(slide);
    const step = Math.min(f + 1, plans.length - 1);
    const plan = plans[step];
    updateReadingCue(plan, plans[step + 1], step, plans.length);
    const key = `${h}:${f}`;
    if (key !== currentStageKey) {
      currentStageKey = key;
      slide.dataset.readingStage = String(f);
      applyStage(slide, plan);
    }
  }

  function toggleNotes(force) {
    if (printMode || document.documentElement.classList.contains('audience-view')) return;
    const open = document.documentElement.classList.contains('presenter-view') ? true : typeof force === 'boolean' ? force : panel.hidden;
    const focusWasInside = panel.contains(document.activeElement);
    panel.hidden = !open;
    workspace.classList.toggle('notes-open', open);
    notesButton.setAttribute('aria-expanded', String(open));
    deck.layout();
    if (!open && focusWasInside) notesButton.focus();
  }

  async function toggleFullscreen() {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else if (document.documentElement.requestFullscreen) await document.documentElement.requestFullscreen();
      else notify('Fullscreen is not available in this browser.');
    } catch {
      notify('Fullscreen could not start. Use the browser fullscreen command.');
    }
  }

  function printPDF() {
    if (printMode) {
      window.print();
      return;
    }
    const url = new URL(location.href);
    url.searchParams.delete('view');
    url.searchParams.delete('session');
    url.searchParams.set('print-pdf', '');
    url.searchParams.set('autoprint', '1');
    url.hash = '';
    const printWindow = window.open(url.href, '_blank');
    if (!printWindow) notify('Allow the print tab, or add ?print-pdf to the address before printing.');
  }

  function onKey(event) {
    if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 'p' && !printMode) {
      event.preventDefault();
      printPDF();
      return;
    }
    if (event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey || event.shiftKey || printMode) return;
    const target = event.target;
    if (target.closest('input, textarea, select, [contenteditable="true"]')) return;
    if (target.closest('button, a, [role="button"]') && [' ', 'Enter'].includes(event.key)) return;
    if (!document.documentElement.classList.contains('presenter-view') && panel.contains(target) && ['ArrowLeft', 'ArrowRight', 'PageUp', 'PageDown', 'Home', 'End', ' '].includes(event.key)) return;
    const actions = {
      ArrowRight: () => deck.next(),
      PageDown: () => deck.next(),
      ' ': () => deck.next(),
      ArrowLeft: () => deck.prev(),
      PageUp: () => deck.prev(),
      Home: () => deck.slide(0, 0, -1),
      End: () => deck.slide(slides.length - 1, 0, 999),
      n: () => toggleNotes(),
      N: () => toggleNotes(),
      f: () => toggleFullscreen(),
      F: () => toggleFullscreen()
    };
    if (actions[event.key]) {
      event.preventDefault();
      actions[event.key]();
    }
  }

  // Mouse navigation is confined to the slide canvas. Keep notes, links,
  // form controls, text selection and dragging available for their normal use.
  const slideCanvas = document.getElementById('presentation');
  let pointerStart = null;
  slideCanvas.addEventListener('pointerdown', event => {
    pointerStart = { x: event.clientX, y: event.clientY };
  });
  function mouseNavigation(event, action) {
    if (printMode || !deck.isReady() || event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey || event.shiftKey) return;
    if (event.pointerType && event.pointerType !== 'mouse') return;
    if (event.target.closest('a,button,input,textarea,select,[contenteditable="true"],[role="button"]')) return;
    if (pointerStart && Math.hypot(event.clientX-pointerStart.x,event.clientY-pointerStart.y)>6) return;
    if (action === 'next' && window.getSelection()?.toString()) return;
    event.preventDefault();
    if (window.presenterSession?.navigate) window.presenterSession.navigate(action);
    else if (action === 'next') deck.next();
    else if (action === 'next-slide' && deck.getIndices().h < slides.length - 1) deck.slide(deck.getIndices().h + 1, 0, -1);
    else if (action === 'previous') deck.prev();
  }
  slideCanvas.addEventListener('click', event => {
    if (event.button === 0) mouseNavigation(event, 'next');
  });
  slideCanvas.addEventListener('contextmenu', event => {
    if (event.button === 2) mouseNavigation(event, 'next-slide');
  });

  window.presentationUI = { setNotes: toggleNotes, notify };

  previousButton.addEventListener('click', () => deck.prev());
  nextButton.addEventListener('click', () => deck.next());
  notesButton.addEventListener('click', () => toggleNotes());
  document.getElementById('close-notes').addEventListener('click', () => toggleNotes(false));
  fullscreenButton.addEventListener('click', toggleFullscreen);
  printButton.addEventListener('click', printPDF);
  document.addEventListener('keydown', onKey);
  document.addEventListener('fullscreenchange', () => {
    const fullscreen = Boolean(document.fullscreenElement);
    fullscreenButton.setAttribute('aria-pressed', String(fullscreen));
    fullscreenButton.innerHTML = `${fullscreen ? 'Exit fullscreen' : 'Fullscreen'} <kbd>F</kbd>`;
    deck.layout();
  });
  const resumeStage = () => {
    const slide = deck.getCurrentSlide();
    if (slide) playFlows(slide, stagePlans.get(slide)[(deck.getIndices().f ?? -1) + 1]);
  };
  reducedMotion.addEventListener('change', event => {
    deck.configure({ transition: event.matches ? 'none' : 'fade' });
    resumeStage();
  });
  document.addEventListener('visibilitychange', resumeStage);
  window.addEventListener('pagehide', stopMotion);
  new ResizeObserver(() => { if (deck.isReady()) deck.layout(); }).observe(workspace);
  deck.on('slidechanged', update);
  deck.on('slidechanged', refreshDiagramRendering);
  deck.on('resize', refreshDiagramRendering);
  deck.on('fragmentshown', update);
  deck.on('fragmenthidden', update);

  deck.initialize().then(() => {
    update();
    refreshDiagramRendering();
    document.documentElement.dataset.presentationReady = 'true';
    if (printMode && new URLSearchParams(location.search).has('autoprint')) {
      let printRequested = false;
      const showPrintDialog = () => {
        if (printRequested) return;
        printRequested = true;
        document.fonts.ready.then(() => requestAnimationFrame(() => window.print()));
      };
      deck.on('pdf-ready', showPrintDialog);
      if (document.querySelector('.pdf-page')) showPrintDialog();
    }
  }).catch(error => {
    console.error(error);
    notify('The presentation could not start. Check that the vendor folder is next to index.html.');
  });
})();
