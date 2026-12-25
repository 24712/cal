/* AFT tool page layer.
   Keeps the tool frame in step with the page (theme and phone width) and renders
   the versions strip from manifest.json. The tool files themselves are never
   edited: everything here is added to the frame's own document at runtime. */
(function () {
  'use strict';
  var root = document.documentElement;
  var frame = document.getElementById('toolFrame');
  var wrap = document.getElementById('toolDownloads');

  var LABELS = {
    ar: { latest: 'تحميل آخر نسخة', item: 'الإصدار {n}', summary: 'الإصدارات السابقة ({n})', note: 'كل إصدار ملف HTML واحد يعمل بنفسه. الأحدث أولًا.' },
    en: { latest: 'Download the latest', item: 'Version {n}', summary: 'Earlier versions ({n})', note: 'Each version is one self-contained HTML file. Newest first.' }
  };
  function pack() { return LABELS[root.lang] || LABELS.ar; }
  function t(k, n) { return pack()[k].replace('{n}', n); }

  var ICON_DL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false"><path d="M12 3v12"/><path d="m7 11 5 5 5-5"/><path d="M4 20h16"/></svg>';

  /* ---------- the versions strip ---------- */
  var versions = [];
  function renderStrip() {
    if (!wrap || !versions.length) return;
    wrap.textContent = '';
    var latest = versions[0];
    var a = document.createElement('a');
    a.className = 'tool-dl-latest';
    a.href = latest.file;
    a.setAttribute('download', latest.file);
    a.innerHTML = ICON_DL + '<span>' + t('latest') + '</span> <small>' + t('item', latest.version) + '</small>';
    if (latest.tag) { var tg = document.createElement('small'); tg.className = 'tool-dl-tag'; tg.textContent = ' · ' + latest.tag; a.appendChild(tg); }
    wrap.appendChild(a);
    var earlier = versions.slice(1);
    if (!earlier.length) return;
    var details = document.createElement('details');
    details.className = 'tool-dl-more';
    var summary = document.createElement('summary');
    summary.textContent = t('summary', earlier.length);
    details.appendChild(summary);
    var panel = document.createElement('div');
    panel.className = 'tool-dl-panel';
    var note = document.createElement('p');
    note.className = 'tool-dl-note';
    note.textContent = t('note');
    panel.appendChild(note);
    var ol = document.createElement('ol');
    ol.className = 'tool-dl-list';
    earlier.forEach(function (v) {
      var li = document.createElement('li');
      var link = document.createElement('a');
      link.href = v.file;
      link.setAttribute('download', v.file);
      var name = document.createElement('span');
      name.textContent = t('item', v.version);
      link.appendChild(name);
      if (v.tag) { var s = document.createElement('span'); s.className = 'tool-dl-tag'; s.textContent = v.tag; link.appendChild(s); }
      li.appendChild(link);
      ol.appendChild(li);
    });
    panel.appendChild(ol);
    details.appendChild(panel);
    wrap.appendChild(details);
  }

  fetch('manifest.json', { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error('HTTP ' + r.status); return r.json(); })
    .then(function (list) {
      versions = (Array.isArray(list) ? list : [])
        .filter(function (v) { return v && v.file; })
        .sort(function (a, b) { return (b.version || 0) - (a.version || 0); });
      renderStrip();
    })
    .catch(function () { if (wrap) wrap.textContent = ''; });

  /* ---------- theme and width inside the tool frame ---------- */
  var DARK = "html{color-scheme:dark}\nbody{background:#08111f!important;color:#dbe6f5!important}\nh1{color:#e6eefb!important;border-bottom-color:#2b3b55!important}\nh2{background-color:#16243c!important;color:#dbe6f5!important;border-right-color:#60a5fa!important}\nh3,summary,.profile-grid{color:#9dc0f0!important}\nth,td{border-color:#2b3b55!important}\nth{background-color:#16243c!important;color:#dbe6f5!important}\n.notes-area{background-color:#0f172a!important;border-color:#2b3b55!important;color:#dbe6f5!important}\n.line{border-bottom-color:#4a5f80!important;color:#e6eefb!important}\n.line input{color:#e6eefb!important}\n.bmi-card{background:#0f172a!important;border-color:#2b3b55!important}";
  var FIT = "@media(max-width:700px){\n  html,body{overflow-x:hidden}\n  form{max-width:100%;padding:16px 12px 44px}\n  h1{font-size:20px}\n  .header-info>div{width:100%}\n  .header-info .line{width:100%!important;max-width:100%!important}\n  .header-info input{width:100%;max-width:100%;min-width:0}\n  .profile-grid .line{flex:1 1 100%;max-width:100%}\n  .line{max-width:100%}\n  .profile-grid>div{gap:6px 8px}\n  th,td{padding:7px}\n  table{font-size:9.5pt}\n  .notes-area{height:170px}\n  .bmi-card iframe{height:470px!important}\n}";

  function inject(doc) {
    var de = doc.documentElement;
    if (!doc.getElementById('aft-fit')) {
      var f = doc.createElement('style');
      f.id = 'aft-fit';
      f.textContent = FIT;
      (doc.head || de).appendChild(f);
    }
    var dark = root.getAttribute('data-theme') === 'dark';
    var st = doc.getElementById('aft-dark');
    if (dark && !st) {
      st = doc.createElement('style');
      st.id = 'aft-dark';
      st.textContent = DARK;
      (doc.head || de).appendChild(st);
    } else if (!dark && st) {
      st.parentNode.removeChild(st);
    }
    de.style.colorScheme = dark ? 'dark' : 'light';
  }

  function sync() {
    var doc = frame && frame.contentDocument;
    if (doc && doc.body) inject(doc);
  }

  if (frame) frame.addEventListener('load', sync);
  sync();
  if (window.MutationObserver) new MutationObserver(sync).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  window.addEventListener('storage', function (e) { if (e.key === 'aft-theme') sync(); });
})();
