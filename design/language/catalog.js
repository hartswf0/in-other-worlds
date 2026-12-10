// Keep the current collection and search in the URL so Back restores the list.
const records = [...document.querySelectorAll('main details')];
const tabs = [...document.querySelectorAll('[data-mode]')];
const search = document.querySelector('#q');
const count = document.querySelector('#count');

for (const mark of IOW_MARKS) {
  const glyph = document.querySelector('[data-glyph="' + mark.id + '"]');
  glyph.innerHTML = IOW.markSvg(mark, false);
}

function renderCatalog(scrollToRecord = false) {
  const url = new URL(location.href);
  const record = document.getElementById(url.hash.slice(1));
  const selected = records.includes(record) ? record : null;
  const requested = url.searchParams.get('collection') || 'all';
  let mode = tabs.some(tab => tab.dataset.mode === requested) ? requested : 'all';
  if (selected) mode = selected.classList.contains('instrument') ? 'scion' : 'all';
  search.value = selected ? '' : url.searchParams.get('q') || '';
  const query = search.value.trim().toLowerCase();
  let visible = 0;
  for (const item of records) {
    const types = item.classList;
    const inCollection = mode === 'all' ? types.contains('mark') :
      mode === 'scion' ? types.contains('instrument') :
      types.contains(mode) || (mode === 'defined' && types.contains('linked'));
    item.hidden = !inCollection || !item.dataset.index.toLowerCase().includes(query);
    if (!item.hidden) visible++;
  }
  for (const tab of tabs) tab.setAttribute('aria-pressed', String(tab.dataset.mode === mode));
  count.textContent = visible + (mode === 'scion' ? ' instruments' : ' marks');
  if (selected) {
    selected.open = true;
    if (scrollToRecord) selected.scrollIntoView();
  }
}

function setCollection(mode, query, replace) {
  const url = new URL(location.href);
  url.hash = '';
  url.searchParams.delete('collection');
  url.searchParams.delete('q');
  if (mode !== 'all') url.searchParams.set('collection', mode);
  if (query) url.searchParams.set('q', query);
  if (url.href !== location.href) history[replace ? 'replaceState' : 'pushState'](null, '', url);
  renderCatalog();
}
for (const tab of tabs) tab.onclick = () => {
  for (const item of records) item.open = false;
  setCollection(tab.dataset.mode, '', false);
};
search.oninput = () => setCollection(document.querySelector('[data-mode][aria-pressed="true"]').dataset.mode, search.value, true);
window.addEventListener('popstate', () => renderCatalog(true));
window.addEventListener('hashchange', () => renderCatalog(true));
renderCatalog(true);
