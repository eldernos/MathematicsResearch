(() => {
  'use strict';
  if (!window.readerRows) return;
  const root = document.getElementById('reader');
  const form = root.querySelector('form');
  const list = document.getElementById('reader-list');
  const more = document.getElementById('reader-more');
  const count = document.getElementById('reader-count');
  const normalize = s => s.normalize('NFKC').toLowerCase().replace(/π/g, ' pi ');
  const rows = window.readerRows.map(row => ({
    row, index: normalize(Object.values(row).join(' '))
  }));
  let matches;
  function element(tag, text) {
    const el = document.createElement(tag);
    el.textContent = text;
    return el;
  }
  function append(moveFocus) {
    const start = list.children.length;
    for (const {row} of matches.slice(start, start + 30)) {
      const item = element('li', '');
      const title = element('h2', '');
      const link = element('a', row.id + ' · ' + row.title);
      link.href = row.url;
      title.append(link);
      const meta = element('p', [row.status, row.period, row.subject].join(' · '));
      for (const id of row.benchmarks) {
        const benchmark = element('a', id);
        const section = id.startsWith('BC-') ? 'constants' : 'families';
        benchmark.href = '../' + section + '/' + id.toLowerCase() + '/index.html';
        meta.append(' · ', benchmark);
      }
      meta.className = 'small';
      item.append(meta, title, element('p', row.blurb));
      list.append(item);
    }
    more.hidden = list.children.length >= matches.length;
    count.textContent = matches.length
      ? 'Showing ' + list.children.length + ' of ' + matches.length + ' matching results'
      : 'No results. Try fewer words or clear the filters.';
    if (moveFocus) list.children[start].querySelector('h2 a').focus();
  }
  function refresh(write) {
    const params = new URLSearchParams(new FormData(form));
    const words = normalize(params.get('q')).split(/\s+/).filter(Boolean);
    const exact = rows.find(({row}) => row.id.toLowerCase() === params.get('q').trim().toLowerCase());
    matches = (exact ? [exact] : rows).filter(({row, index}) =>
      ['group', 'phase', 'evidence'].every(k => !params.get(k) || params.get(k) === row[k]) &&
      words.every(w => index.includes(w)));
    list.replaceChildren();
    append(false);
    if (write) {
      const state = new URLSearchParams([...params].filter(([, v]) => v)).toString();
      history.replaceState(null, '', location.href.split('#')[0] + (state ? '#' + state : ''));
    }
  }
  function restore() {
    const state = new URLSearchParams(location.hash.slice(1));
    for (const input of form.querySelectorAll('[name]')) {
      input.value = state.get(input.name) || '';
      if (input.selectedIndex === -1) input.selectedIndex = 0;
    }
    refresh(false);
  }
  form.addEventListener('input', () => refresh(true));
  form.addEventListener('submit', e => { e.preventDefault(); refresh(true); });
  form.addEventListener('reset', e => {
    e.preventDefault();
    form.querySelectorAll('[name]').forEach(el => el.value = '');
    refresh(true);
  });
  more.addEventListener('click', () => append(true));
  window.addEventListener('hashchange', restore);
  restore();
  root.hidden = false;
})();
