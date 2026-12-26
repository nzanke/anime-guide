// ページ本体は最大10分ブラウザに残るので、開くたびに最新の版と照らし、古ければ1度だけ読み直す
(() => {
  const fresh = () => fetch('version.txt?' + Date.now(), {cache: 'no-store'}).then(r => r.ok ? r.text() : '').then(v => {
    v = v.trim();
    if (/^\d{14}$/.test(v) && v > document.documentElement.dataset.v && !location.search.includes(v)) location.replace(location.pathname + '?v=' + v + location.hash);
  }).catch(() => {});
  fresh(); addEventListener('pageshow', e => { if (e.persisted) fresh(); });
})();
