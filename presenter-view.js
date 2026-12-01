/* Presenter controls and a slide-only Audience window, including offline file:// use. */
(() => {
  'use strict';
  const query = new URLSearchParams(location.search);
  if (query.has('print-pdf')) return;
  const deck = window.deck;
  const root = document.documentElement;
  const startButton = document.getElementById('start-presenter');
  const stopButton = document.getElementById('stop-presenter');
  const help = document.getElementById('presenter-help');
  const connection = document.getElementById('presenter-connection');
  const panel = document.getElementById('notes-panel');
  const baseTitle = document.title;
  const slides = [...document.querySelectorAll('section.deck-slide')];
  let role = query.get('view') === 'audience' ? 'audience' : query.get('view') === 'presenter' ? 'presenter' : 'normal';
  const suppliedSession = query.get('session') || '';
  const session = /^[a-f0-9-]{16,80}$/i.test(suppliedSession) ? suppliedSession : crypto.randomUUID();
  let audienceWindow = null;
  let connected = false;
  let ready = false;
  let revision = 0;
  let lastApplied = -1;
  let applyingState = false;
  let authoritativeKey = '';
  let pendingNavigation = '';
  let pendingState = null;
  let publishQueued = false;
  let previousNotesOpen = !panel.hidden;
  const owner = role === 'audience' ? window.opener : null;
  const marker = 'serverless-presenter-v1';

  const indices = () => {
    const current = deck.getIndices();
    return { h: current.h, v: current.v || 0, f: current.f ?? -1 };
  };
  const keyOf = state => `${state.h}:${state.v}:${state.f}`;
  function validState(state) {
    if (!state || !Number.isInteger(state.h) || state.h < 0 || state.h >= slides.length || state.v !== 0 || !Number.isInteger(state.f)) return false;
    const count = new Set([...slides[state.h].querySelectorAll('.fragment')].map(e => e.dataset.fragmentIndex)).size;
    return state.f >= -1 && state.f < count;
  }
  function send(target, kind, payload = {}) {
    if (!target || target.closed) return false;
    try {
      // file:// windows have opaque origins. Authenticate with the exact WindowProxy
      // and a random session token instead of relying on an origin string.
      target.postMessage({ marker, session, kind, ...payload }, '*');
      return true;
    } catch { return false; }
  }
  function setConnection(value, text) {
    connected = value;
    connection.dataset.connected = String(value);
    if (connection.textContent !== text) connection.textContent = text;
    if (role === 'presenter') startButton.textContent = value ? 'Audience window' : 'Open audience';
  }
  function setModeURL(mode) {
    const url = new URL(location.href);
    if (mode === 'presenter') {
      url.searchParams.set('view', 'presenter');
      url.searchParams.set('session', session);
    } else {
      url.searchParams.delete('view');
      url.searchParams.delete('session');
    }
    try { history.replaceState(null, '', url.href); } catch { /* Window sync also works without history support. */ }
  }
  function enterPresenter() {
    if (role === 'audience') return;
    if (role !== 'presenter') previousNotesOpen = !panel.hidden;
    role = 'presenter';
    root.classList.add('presenter-view');
    stopButton.hidden = false;
    help.hidden = false;
    startButton.setAttribute('aria-pressed', 'true');
    document.title = `Presenter — ${baseTitle}`;
    setModeURL('presenter');
    window.presentationUI.setNotes(true);
    queueMicrotask(followNote);
    setConnection(connected, connected ? 'Audience connected' : 'Audience not connected');
    deck.layout();
  }
  function snapshot() {
    return { ...indices(), motionEnabled: window.part3Source.getMotionEnabled() };
  }
  function publish(action) {
    if (!ready || role !== 'presenter' || !audienceWindow || audienceWindow.closed) return;
    send(audienceWindow, 'state', { state: snapshot(), revision: ++revision, action: action || '' });
  }
  function queuePublish() {
    if (publishQueued || role !== 'presenter') return;
    publishQueued = true;
    queueMicrotask(() => { publishQueued = false; publish(); });
  }
  function openAudience() {
    if (!ready || role === 'audience') return;
    enterPresenter();
    if (audienceWindow && !audienceWindow.closed) {
      audienceWindow.focus();
      publish();
      return;
    }
    const url = new URL(location.href);
    url.searchParams.set('view', 'audience');
    url.searchParams.set('session', session);
    url.searchParams.delete('print-pdf');
    url.searchParams.delete('autoprint');
    audienceWindow = window.open(url.href, `serverless-audience-${session}`, 'popup=yes,width=1280,height=800,resizable=yes,scrollbars=no');
    if (!audienceWindow) {
      setConnection(false, 'Audience window blocked');
      window.presentationUI.notify('Allow pop-ups, then click Open audience. Share only the Audience window.');
      return;
    }
    setConnection(false, 'Connecting audience…');
  }
  function stopPresenter() {
    if (role !== 'presenter') return;
    if (audienceWindow && !audienceWindow.closed) audienceWindow.close();
    audienceWindow = null;
    connected = false;
    role = 'normal';
    root.classList.remove('presenter-view');
    help.hidden = true;
    stopButton.hidden = true;
    startButton.innerHTML = 'Presenter View <kbd>P</kbd>';
    startButton.setAttribute('aria-pressed', 'false');
    document.title = baseTitle;
    setModeURL('normal');
    window.presentationUI.setNotes(previousNotesOpen);
    deck.layout();
  }
  function applyState(packet) {
    if (!Number.isInteger(packet.revision) || packet.revision <= lastApplied || !validState(packet.state)) return;
    if (!ready) { pendingState = packet; return; }
    const state = packet.state;
    applyingState = true;
    lastApplied = packet.revision;
    authoritativeKey = keyOf(state);
    pendingNavigation = '';
    try {
      if (keyOf(indices()) !== authoritativeKey) deck.slide(state.h, state.v, state.f);
      if (typeof state.motionEnabled === 'boolean') window.part3Source.setMotionEnabled(state.motionEnabled);
      if (packet.action === 'replay') window.part3Source.restart();
    } finally { applyingState = false; }
  }
  function requestHello() {
    if (role === 'audience' && ready) send(owner, 'hello', { revision: lastApplied, state: snapshot() });
  }
  function audienceChanged() {
    if (!ready || applyingState || lastApplied < 0) return;
    const state = indices();
    const key = keyOf(state);
    if (key !== authoritativeKey && key !== pendingNavigation) {
      pendingNavigation = key;
      send(owner, 'navigate', { state });
    }
  }
  function command(action) {
    if (!ready) return;
    if (action === 'next') deck.next();
    else if (action === 'next-slide' && deck.getIndices().h < slides.length - 1) deck.slide(deck.getIndices().h + 1, 0, -1);
    else if (action === 'previous') deck.prev();
    else if (action === 'first') deck.slide(0, 0, -1);
    else if (action === 'last') deck.slide(slides.length - 1, 0, 999);
    else if (window.part3Source.models.has(deck.getCurrentSlide())) {
      if (action === 'compare') window.part3Source.compare();
      else if (action === 'replay') window.part3Source.restart();
      else if (action === 'motion') window.part3Source.setMotionEnabled(!window.part3Source.getMotionEnabled());
    }
  }
  window.addEventListener('message', event => {
    const packet = event.data;
    if (!packet || packet.marker !== marker || packet.session !== session) return;
    if (role === 'audience') {
      if (!owner || event.source !== owner || packet.kind !== 'state') return;
      applyState(packet);
      return;
    }
    if (role !== 'presenter' || !event.source || event.source === window) return;
    // Recover the same audience after a Presenter reload, using its retained token.
    if (!audienceWindow && packet.kind === 'hello') {
      audienceWindow = event.source;
      if (Number.isInteger(packet.revision)) revision = Math.max(revision, packet.revision);
      if (ready && validState(packet.state)) {
        deck.slide(packet.state.h, packet.state.v, packet.state.f);
        if (typeof packet.state.motionEnabled === 'boolean') window.part3Source.setMotionEnabled(packet.state.motionEnabled);
      }
    }
    if (event.source !== audienceWindow) return;
    if (packet.kind === 'hello') {
      const fresh = !connected;
      const different = packet.revision !== revision;
      // Keep revisions monotonic across a Presenter reload: the Audience may
      // still hold packets from the previous document in this same session.
      if (Number.isSafeInteger(packet.revision) && packet.revision >= 0) revision = Math.max(revision, packet.revision);
      setConnection(true, 'Audience connected');
      if (fresh || different) publish();
    } else if (packet.kind === 'command' && typeof packet.action === 'string') {
      command(packet.action);
    } else if (packet.kind === 'navigate' && validState(packet.state)) {
      deck.slide(packet.state.h, packet.state.v, packet.state.f);
      queuePublish();
    }
  });
  function followNote() {
    if (role !== 'presenter' || panel.hidden) return;
    document.querySelector('#notes-content p.is-reading')?.scrollIntoView({ block: 'nearest', behavior: 'instant' });
  }
  function onDeckChange() {
    if (role === 'presenter') { queuePublish(); queueMicrotask(followNote); }
    else if (role === 'audience') audienceChanged();
  }
  for (const event of ['slidechanged', 'fragmentshown', 'fragmenthidden']) deck.on(event, onDeckChange);
  document.addEventListener('part3-replay', () => {
    if (role === 'presenter') publish('replay');
    else if (role === 'audience' && !applyingState) send(owner, 'command', { action: 'replay' });
  });
  document.addEventListener('part3-motion-change', () => {
    if (role === 'presenter') queuePublish();
  });
  document.addEventListener('keydown', event => {
    if (event.defaultPrevented || event.ctrlKey || event.metaKey || event.altKey || event.target.closest('input,textarea,select,[contenteditable="true"]')) return;
    const key = event.key.toLowerCase();
    if (role === 'audience') {
      const actions = { arrowright: 'next', arrowdown: 'next', pagedown: 'next', ' ': 'next', arrowleft: 'previous', arrowup: 'previous', pageup: 'previous', home: 'first', end: 'last', c: 'compare', r: 'replay', a: 'motion' };
      if (actions[key] || key === 'n' || key === 'p') {
        event.preventDefault();
        event.stopImmediatePropagation();
        if (actions[key]) send(owner, 'command', { action: actions[key] });
      }
    } else if (key === 'p' && !event.shiftKey) {
      event.preventDefault();
      openAudience();
    }
  }, true);
  startButton.addEventListener('click', openAudience);
  stopButton.addEventListener('click', stopPresenter);
  function init() {
    if (ready) return;
    ready = true;
    startButton.disabled = false;
    if (role === 'audience') {
      document.title = `Audience — ${baseTitle}`;
      panel.hidden = true;
      document.getElementById('workspace').classList.remove('notes-open');
      deck.layout();
      if (pendingState) { const packet = pendingState; pendingState = null; applyState(packet); }
      requestHello();
    } else if (role === 'presenter') {
      enterPresenter();
      publish();
    }
    root.dataset.presenterReady = 'true';
  }
  deck.on('ready', init);
  if (deck.isReady()) init();
  setInterval(() => {
    if (role === 'audience') requestHello();
    else if (role === 'presenter' && audienceWindow?.closed) {
      audienceWindow = null;
      setConnection(false, 'Audience closed — reopen to continue');
    }
  }, 1000);
  window.addEventListener('pageshow', () => { requestHello(); queuePublish(); });
  document.addEventListener('visibilitychange', () => {
    if (!document.hidden) { requestHello(); queuePublish(); }
  });
  window.presenterSession = {
    get role() { return role; },
    get audience() { return audienceWindow; },
    get connected() { return connected; },
    navigate(action) {
      if (!['next', 'previous', 'next-slide'].includes(action)) return;
      if (role === 'audience') send(owner, 'command', { action });
      else command(action);
    },
    open: openAudience, stop: stopPresenter, publish
  };
})();
